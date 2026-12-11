# Created and owned by Shoukhin.
"""Offline scrub record freshness and outcome audit."""
import argparse,json
def uint(x):
    if type(x) is not int or not 0<=x<=2**63-1:raise ValueError("invalid timestamp or count")
    return x
def ident(x):
    if not isinstance(x,str) or not x.strip() or len(x)>128:raise ValueError("invalid pool ID")
    return x
def audit(d):
    if not isinstance(d,dict):raise ValueError("object required")
    now=uint(d.get("as_of"));pools=d.get("pools");scrubs=d.get("scrubs")
    if not isinstance(pools,list) or not 1<=len(pools)<=10000 or not isinstance(scrubs,list) or len(scrubs)>100000:raise ValueError("invalid inventory")
    limits={};latest={};keys=set()
    for p in pools:
        if not isinstance(p,dict):raise ValueError("invalid pool")
        i=ident(p.get("id"))
        if i in limits:raise ValueError("duplicate pool")
        limits[i]=uint(p.get("max_age_seconds"))
    for s in scrubs:
        if not isinstance(s,dict):raise ValueError("invalid scrub")
        i=ident(s.get("pool"));a=uint(s.get("started_at"));b=uint(s.get("completed_at"));o=s.get("outcome");n=uint(s.get("errors"))
        if i not in limits or a>b or b>now or o not in ("success","failed","cancelled") or (i,b) in keys:raise ValueError("invalid or ambiguous scrub")
        keys.add((i,b))
        if i not in latest or b>latest[i]["completed_at"]:latest[i]={"started_at":a,"completed_at":b,"outcome":o,"errors":n}
    rows=[]
    for i,limit in sorted(limits.items()):
        record=latest.get(i);age=now-record["completed_at"] if record else None
        issues=[]
        if record is None:issues.append("missing")
        else:
            if record["outcome"]!="success":issues.append("unsuccessful")
            if record["errors"]:issues.append("reported_errors")
            if age>limit:issues.append("stale")
        rows.append({"id":i,"max_age_seconds":limit,"latest":record,"age_seconds":age,
                     "issues":issues,"passed":not issues})
    return {"as_of":now,"pools":rows,"passed":all(r["passed"] for r in rows)}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:r=audit(json.load(f))
        print(json.dumps(r,indent=2));return 0 if r["passed"] else 1
    except (OSError,ValueError):p.error("invalid scrub inventory")
if __name__=="__main__":raise SystemExit(main())
