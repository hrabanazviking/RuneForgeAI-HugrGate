"""SC1 HugrGate judge-latency baseline probe harness (2026-12-21).
Real resident, real FLM serve. Prompts built with the repo's own
LLMBackend._prompt + frozen hg_t2 SPEC. Exact FlmEngine request shape:
POST /v1/chat/completions {model, messages:[user], temperature:0,
max_tokens:32, logprobs:true, top_logprobs:5}. Synthesized states only.
"""
import json, statistics, sys, time, urllib.request
from pathlib import Path
sys.path.insert(0, '/home/volmarr/hugrgate-resident')
sys.path.insert(0, '/home/volmarr/hugrgate-resident/benchmarks')
from hugrgate.backends.llm import LLMBackend
from hugrgate.spec import DecisionSpec
from hg_t2_cases import CASES, SPEC

FLM = 'http://127.0.0.1:52625/v1/chat/completions'
RES = 'http://127.0.0.1:8387/judge'
MODEL = 'gemma4-it:e2b'
ALLOWED = ['routine', 'attention', 'escalate']
spec = DecisionSpec.from_dict(dict(SPEC))
OUT = Path('/home/volmarr/hg-speed-baseline/results.json')
LOG = Path('/home/volmarr/hg-speed-baseline/raw_calls.jsonl')

def prompt_for(state):
    return LLMBackend._prompt(state, spec, ALLOWED)

hard = [c for c in CASES if c['kind'] == 'hard']
# --- corpus: synthesized states, three sizes ---
TYPICAL = [{'text': c['text']} for c in hard[:6]]
MID_WORDS = ('sensor drift on line three; conveyor speed nominal; '
             'operator notes a faint burning smell near cabinet B; '
             'last maintenance nine days ago; humidity rising slowly; '
             'two minor faults cleared this shift; spare parts on site; ')
MID = []
for i in range(6):
    MID.append({'text': (MID_WORDS * 3)[:760] + f' variant {i}',
                'site': f'plant-{i}', 'shift': 'night',
                'open_alerts': str(i), 'uptime_h': str(100 + i)})
MAX = []
for i in range(6):
    filler = (MID_WORDS * 12)[:1900]
    MAX.append({'text': filler + f' tail variant {i} with unique detail'})
CORPUS = {'typical': TYPICAL, 'mid': MID, 'max': MAX}

def flm_call(prompt, stream=False):
    body = {'model': MODEL, 'messages': [{'role': 'user', 'content': prompt}],
            'temperature': 0.0, 'max_tokens': 32,
            'logprobs': True, 'top_logprobs': 5}
    rec = {'stream': stream}
    if stream:
        body['stream'] = True; body.pop('logprobs'); body.pop('top_logprobs')
        req = urllib.request.Request(FLM, data=json.dumps(body).encode(),
                                     headers={'Content-Type': 'application/json'})
        t0 = time.perf_counter(); ttft = None
        with urllib.request.urlopen(req, timeout=120) as r:
            for line in r:
                if line.strip().startswith(b'data:') and b'[DONE]' not in line:
                    if ttft is None:
                        ttft = (time.perf_counter() - t0) * 1000
        rec['ttft_ms'] = round(ttft, 2) if ttft else None
        rec['total_ms'] = round((time.perf_counter() - t0) * 1000, 2)
        return rec
    req = urllib.request.Request(FLM, data=json.dumps(body).encode(),
                                 headers={'Content-Type': 'application/json'})
    t0 = time.perf_counter()
    with urllib.request.urlopen(req, timeout=120) as r:
        resp = json.loads(r.read())
    rec['total_ms'] = round((time.perf_counter() - t0) * 1000, 2)
    u = resp.get('usage') or {}
    rec['prompt_tokens'] = u.get('prompt_tokens')
    rec['completion_tokens'] = u.get('completion_tokens')
    rec['cached_tokens'] = (u.get('prompt_tokens_details') or {}).get('cached_tokens')
    rec['prefill_ttft_s'] = u.get('prefill_duration_ttft')
    rec['decode_s'] = u.get('decoding_duration')
    rec['prefill_tps'] = u.get('prefill_speed_tps')
    pc = u.get('flm_prefix_cache') or {}
    rec['cache_lookup'] = pc.get('lookup'); rec['cache_miss_reason'] = pc.get('miss_reason')
    ch = (resp.get('choices') or [{}])[0]
    rec['answer'] = ((ch.get('message') or {}).get('content') or '').strip()
    return rec

def judge_call(state):
    body = {'state': state, 'spec': SPEC, 'backend': 'model-assisted'}
    req = urllib.request.Request(RES, data=json.dumps(body).encode(),
                                 headers={'Content-Type': 'application/json'})
    t0 = time.perf_counter()
    with urllib.request.urlopen(req, timeout=120) as r:
        resp = json.loads(r.read())
    return {'total_ms': round((time.perf_counter() - t0) * 1000, 2),
            'value': resp.get('value'), 'backend': resp.get('backend'),
            'route': (resp.get('metadata') or {}).get('route')}

def stats(vals):
    v = sorted(vals)
    p95 = v[min(len(v) - 1, int(0.95 * len(v)))]
    return {'n': len(v), 'median_ms': round(statistics.median(v), 1),
            'p95_ms': round(p95, 1), 'min_ms': round(v[0], 1),
            'max_ms': round(v[-1], 1), 'mean_ms': round(statistics.mean(v), 1)}

def run_series(name, fn, items, logf):
    recs = []
    for i, it in enumerate(items):
        try:
            r = fn(it); r['series'] = name; r['i'] = i
        except Exception as e:
            r = {'series': name, 'i': i, 'error': f'{type(e).__name__}: {e}'}
        recs.append(r); logf.write(json.dumps(r) + '\n'); logf.flush()
        print(name, i, r.get('total_ms'), r.get('prompt_tokens'), r.get('cache_lookup'), flush=True)
    ok = [r for r in recs if 'total_ms' in r]
    return {'stats': stats([r['total_ms'] for r in ok]) if ok else None, 'recs': recs}

def main():
    started = time.strftime('%Y-%m-%dT%H:%M:%S%z')
    results = {'started': started, 'model': MODEL, 'corpus_prompt_chars': {},
               'corpus_prompt_tokens_measured': {}}
    for k, states in CORPUS.items():
        results['corpus_prompt_chars'][k] = len(prompt_for(states[0]))
    with LOG.open('w') as logf:
        # warm series: rotating unique-ish prompts, 30 each
        for shape in ('typical', 'mid', 'max'):
            items = [prompt_for(CORPUS[shape][i % 6]) for i in range(30)]
            results[f'flm_{shape}'] = run_series(f'flm_{shape}', flm_call, items, logf)
            ok = [r for r in results[f'flm_{shape}']['recs'] if 'prompt_tokens' in r]
            if ok: results['corpus_prompt_tokens_measured'][shape] = ok[0]['prompt_tokens']
        # identical-prompt series: prefix-cache test, 30x same typical prompt
        p0 = prompt_for(TYPICAL[0])
        results['flm_identical'] = run_series('flm_identical', flm_call, [p0] * 30, logf)
        # streaming TTFT: typical x15, max x15
        for shape in ('typical', 'max'):
            items = [prompt_for(CORPUS[shape][i % 6]) for i in range(15)]
            results[f'stream_{shape}'] = run_series(f'stream_{shape}',
                lambda p: flm_call(p, stream=True), items, logf)
        # end-to-end resident /judge, hard cases force model route, 10x typical
        results['e2e_judge_typical'] = run_series('e2e_judge_typical', judge_call,
                                                  TYPICAL * 2, logf)
        # cold-after-idle: 45 s idle, then 10 typical (first = after-idle)
        print('idle 45s...', flush=True); time.sleep(45)
        items = [prompt_for(CORPUS['typical'][i % 6]) for i in range(10)]
        results['flm_after_idle'] = run_series('flm_after_idle', flm_call, items, logf)
    results['finished'] = time.strftime('%Y-%m-%dT%H:%M:%S%z')
    OUT.write_text(json.dumps(results, indent=1))
    print('DONE', OUT)

if __name__ == '__main__':
    main()
