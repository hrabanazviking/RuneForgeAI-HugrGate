"""SC1 quiet-window arbiter battery (2026-12-21). Same corpus/shapes as
probe_baseline.py; per-call loadavg recorded; idle-spaced singles, paced
and back-to-back series separated. Run ONLY inside SC1's claimed window."""
import json, statistics, sys, time, urllib.request
from pathlib import Path
sys.path.insert(0, '/home/volmarr/hugrgate-resident')
sys.path.insert(0, '/home/volmarr/hugrgate-resident/benchmarks')
from hugrgate.backends.llm import LLMBackend
from hugrgate.spec import DecisionSpec
from hg_t2_cases import CASES, SPEC
FLM='http://127.0.0.1:52625/v1/chat/completions'; RES='http://127.0.0.1:8387/judge'
MODEL='gemma4-it:e2b'; ALLOWED=['routine','attention','escalate']
spec=DecisionSpec.from_dict(dict(SPEC))
OUT=Path('/home/volmarr/hg-speed-baseline/results_quiet.json')
LOG=Path('/home/volmarr/hg-speed-baseline/raw_quiet.jsonl')
def load1():
    return float(Path('/proc/loadavg').read_text().split()[0])
def prompt_for(s): return LLMBackend._prompt(s, spec, ALLOWED)
hard=[c for c in CASES if c['kind']=='hard']
TYPICAL=[{'text':c['text']} for c in hard[:6]]
W=('sensor drift on line three; conveyor speed nominal; '
   'operator notes a faint burning smell near cabinet B; '
   'last maintenance nine days ago; humidity rising slowly; '
   'two minor faults cleared this shift; spare parts on site; ')
MID=[{'text':(W*3)[:760]+f' variant {i}','site':f'plant-{i}','shift':'night','open_alerts':str(i),'uptime_h':str(100+i)} for i in range(6)]
MAX=[{'text':(W*12)[:1900]+f' tail variant {i} with unique detail'} for i in range(6)]
CORPUS={'typical':TYPICAL,'mid':MID,'max':MAX}
def flm_call(prompt, stream=False):
    body={'model':MODEL,'messages':[{'role':'user','content':prompt}],'temperature':0.0,'max_tokens':32,'logprobs':True,'top_logprobs':5}
    rec={'stream':stream,'load1':load1()}
    if stream:
        body['stream']=True; body.pop('logprobs'); body.pop('top_logprobs')
        req=urllib.request.Request(FLM,data=json.dumps(body).encode(),headers={'Content-Type':'application/json'})
        t0=time.perf_counter(); ttft=None
        with urllib.request.urlopen(req,timeout=120) as r:
            for line in r:
                if line.strip().startswith(b'data:') and b'[DONE]' not in line and ttft is None:
                    ttft=(time.perf_counter()-t0)*1000
        rec['ttft_ms']=round(ttft,2) if ttft else None
        rec['total_ms']=round((time.perf_counter()-t0)*1000,2); return rec
    req=urllib.request.Request(FLM,data=json.dumps(body).encode(),headers={'Content-Type':'application/json'})
    t0=time.perf_counter()
    with urllib.request.urlopen(req,timeout=120) as r: resp=json.loads(r.read())
    rec['total_ms']=round((time.perf_counter()-t0)*1000,2)
    u=resp.get('usage') or {}
    rec['prompt_tokens']=u.get('prompt_tokens'); rec['completion_tokens']=u.get('completion_tokens')
    rec['cached_tokens']=(u.get('prompt_tokens_details') or {}).get('cached_tokens')
    rec['prefill_ttft_s']=u.get('prefill_duration_ttft'); rec['decode_s']=u.get('decoding_duration')
    rec['prefill_tps']=u.get('prefill_speed_tps')
    pc=u.get('flm_prefix_cache') or {}
    rec['cache_lookup']=pc.get('lookup'); rec['cache_miss_reason']=pc.get('miss_reason')
    rec['cache_slots_used']=(pc.get('saved') or [{}])
    ch=(resp.get('choices') or [{}])[0]
    rec['answer']=((ch.get('message') or {}).get('content') or '').strip()
    return rec
def judge_call(state):
    body={'state':state,'spec':SPEC,'backend':'model-assisted'}
    req=urllib.request.Request(RES,data=json.dumps(body).encode(),headers={'Content-Type':'application/json'})
    t0=time.perf_counter()
    with urllib.request.urlopen(req,timeout=120) as r: resp=json.loads(r.read())
    return {'total_ms':round((time.perf_counter()-t0)*1000,2),'load1':load1(),'value':resp.get('value'),'route':(resp.get('metadata') or {}).get('route')}
def stats(vals):
    v=sorted(vals); return {'n':len(v),'median_ms':round(statistics.median(v),1),'p95_ms':round(v[min(len(v)-1,int(0.95*len(v)))],1),'min_ms':round(v[0],1),'max_ms':round(v[-1],1),'mean_ms':round(statistics.mean(v),1)}
def run(name, fn, items, logf, gap_s=0.0):
    recs=[]; blk={'block':name,'load_start':load1(),'t_start':time.strftime('%H:%M:%S')}
    print('BLOCK', json.dumps(blk), flush=True)
    for i,it in enumerate(items):
        try: r=fn(it)
        except Exception as e: r={'error':f'{type(e).__name__}: {e}'}
        r['series']=name; r['i']=i; recs.append(r); logf.write(json.dumps(r)+'\n'); logf.flush()
        print(name,i,r.get('total_ms'),r.get('load1'),r.get('cache_lookup'),flush=True)
        if gap_s: time.sleep(gap_s)
    blk['load_end']=load1(); blk['t_end']=time.strftime('%H:%M:%S')
    ok=[r for r in recs if 'total_ms' in r]
    return {'block':blk,'stats':stats([r['total_ms'] for r in ok]) if ok else None,'recs':recs}
def main():
    res={'started':time.strftime('%Y-%m-%dT%H:%M:%S%z'),'model':MODEL,'window':'SC1 claimed quiet window'}
    with LOG.open('w') as logf:
        print('initial idle 60s, load', load1(), flush=True); time.sleep(60)
        res['q0_idle_singles']=run('q0_idle_singles',flm_call,[prompt_for(TYPICAL[0])]*3,logf,gap_s=20.0)
        for shape in ('typical','mid','max'):
            time.sleep(20)
            res[f'q_{shape}']=run(f'q_{shape}',flm_call,[prompt_for(CORPUS[shape][i%6]) for i in range(30)],logf)
        time.sleep(20)
        res['q_identical']=run('q_identical',flm_call,[prompt_for(TYPICAL[0])]*30,logf)
        time.sleep(20)
        res['q_paced2s']=run('q_paced2s',flm_call,[prompt_for(CORPUS['typical'][i%6]) for i in range(15)],logf,gap_s=2.0)
        time.sleep(20)
        res['q_stream_typical']=run('q_stream_typical',lambda p: flm_call(p,stream=True),[prompt_for(CORPUS['typical'][i%6]) for i in range(10)],logf)
        res['q_e2e']=run('q_e2e',judge_call,TYPICAL*2,logf)
    res['finished']=time.strftime('%Y-%m-%dT%H:%M:%S%z')
    OUT.write_text(json.dumps(res,indent=1)); print('DONE',OUT,flush=True)
if __name__=='__main__': main()
