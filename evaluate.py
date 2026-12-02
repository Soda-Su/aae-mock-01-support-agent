"""CLI harness. Replay fixtures are authored synthetic data, never live runs."""
import argparse
import datetime as dt
import json
from pathlib import Path
from agent import run_agent
from grading import grade

ROOT=Path(__file__).resolve().parent


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--mode", choices=["replay","live"], default="replay")
    p.add_argument("--dataset", choices=["dev","holdout"], default="dev")
    p.add_argument("--limit", type=int, default=None)
    p.add_argument("--model", default=None)
    a=p.parse_args()
    if a.limit is not None and a.limit<1: p.error("--limit must be positive")
    cases=json.loads((ROOT/"evals"/f"{a.dataset}.json").read_text())
    if a.limit: cases=cases[:a.limit]
    if a.mode=="replay":
        if a.dataset!="dev": p.error("replay data only covers dev; holdout is for live final check")
        replays={r["id"]:r["result"] for r in json.loads((ROOT/"evals"/"replay_samples.json").read_text())}
        print("SYNTHETIC REPLAY — NOT A MEASURE OF LIVE MODEL PERFORMANCE")
    else:
        print("LIVE MODEL EVAL — API CALLS MAY INCUR COST")
    out=[]
    for i,c in enumerate(cases,1):
        print(f"[{i}/{len(cases)}] {c['id']}",flush=True)
        if a.mode=="replay":
            if c['id'] not in replays: raise KeyError(f"Missing synthetic replay for {c['id']}")
            r=replays[c['id']]
        else:
            r=run_agent(c['user'],model=a.model).to_dict()
        g=grade(c,r)
        out.append({'id':c['id'],'user':c['user'],'result':r,'grade':g})
        failures=[k for k,v in g['checks'].items() if not v]
        print(f"  {'PASS' if g['passed'] else 'FAIL'} | failed_checks={failures}")
    passed=sum(1 for row in out if row['grade']['passed'])
    print(f"TOTAL {passed}/{len(out)} = {passed/len(out):.0%} | mode={a.mode}")
    runs=ROOT/"runs";runs.mkdir(exist_ok=True)
    dest=runs/f"{a.mode}-{a.dataset}-{dt.datetime.now().strftime('%Y%m%d-%H%M%S-%f')}.json"
    dest.write_text(json.dumps(out,indent=2,ensure_ascii=False)+"\n")
    print(f"Saved full results and tool traces: {dest}")

if __name__=="__main__": main()
