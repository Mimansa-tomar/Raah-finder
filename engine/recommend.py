"""Recommendation, skill-gap, role-bridge (Dijkstra) and timeline planner."""
import heapq, numpy as np
from data.knowledge import SKILLS, CAREERS, BY_ID, CLUSTERS
W=dict(tech=.30,interest=.20,time=.15,academic=.10,demand=.10,soft=.10,work=.05)
VOCAB=sorted(SKILLS)

def closure(skills):
    out,stack=set(),list(skills)
    while stack:
        s=stack.pop()
        if s in SKILLS and s not in out: out.add(s); stack+=SKILLS[s][1]
    return out
def depth(s): return 0 if not SKILLS[s][1] else 1+max(depth(p) for p in SKILLS[s][1])
def hours(skills): return sum(SKILLS[s][0] for s in skills)
def _vec(sk): return np.array([1.0 if v in sk else 0.0 for v in VOCAB])
def cosine(a,b):
    d=np.linalg.norm(a)*np.linalg.norm(b); return float(a@b/d) if d else 0.0

def score(p,c):
    own=closure(p["skills"]); need=closure(c["skills"]); miss=need-own; got=need&own
    tech=.6*(len(got)/len(need))+.4*cosine(_vec(own),_vec(need))
    inter=min(1,len(set(p["interests"])&set(c["interests"]))/min(2,len(c["interests"])))
    soft_need=CLUSTERS[c["cluster"]]; soft=len(set(p["soft"])&set(soft_need))/len(soft_need)
    acad=min(1,p["cgpa"]/c["min_cgpa"])
    work=1 if p["env"] in ("Flexible",c["env"]) or c["env"]=="Flexible" else .5
    avail=p["months_left"]*4.3*p["hours_per_week"]; h=hours(miss)
    time=1 if h==0 else min(1,avail/h)
    parts=dict(tech=tech,interest=inter,time=time,academic=acad,demand=c["demand"],soft=soft,work=work)
    total=sum(W[k]*parts[k] for k in W)
    why=[]
    if got: why.append("You already have "+", ".join(sorted(got)[:4]))
    common=sorted(set(p["interests"])&set(c["interests"]))
    if common: why.append("It fits your interest in "+", ".join(common))
    why.append(f"About {h} hours to bridge; you have roughly {int(avail)} hours before your deadline" if h else "You already cover the core skills")
    return dict(id=c["id"],name=c["name"],cluster=c["cluster"],score=round(100*total),parts=parts,matched=sorted(got),
                missing=sorted(miss,key=lambda s:(depth(s),SKILLS[s][0])),hours_needed=h,hours_avail=int(avail),feasible=h<=avail,why=why)

def recommend(p,exclude=()):
    return sorted([score(p,c) for c in CAREERS if c["id"] not in exclude],key=lambda x:-x["score"])

def role_path(a,b):
    """Dijkstra over the career graph; edge cost = hours to learn B's skills not covered by A."""
    def w(u,v): return max(5,hours(closure(BY_ID[v]["skills"])-closure(BY_ID[u]["skills"])))
    dist={a:0};prev={};pq=[(0,a)]
    while pq:
        d,u=heapq.heappop(pq)
        if u==b: break
        if d>dist.get(u,1e9): continue
        for v in BY_ID[u]["adj"]:
            nd=d+w(u,v)
            if nd<dist.get(v,1e9): dist[v]=nd;prev[v]=u;heapq.heappush(pq,(nd,v))
    if b not in dist: return [a,b],w(a,b)
    path=[b]
    while path[-1]!=a: path.append(prev[path[-1]])
    return path[::-1],dist[b]

def roadmap(p,targets,anxiety=5):
    own=closure(p["skills"]); need={}
    for t in targets:
        for s in closure(BY_ID[t]["skills"])-own: need[s]=need.get(s,0)+1
    order=sorted(need,key=lambda s:(depth(s),-need[s],SKILLS[s][0]))
    cap=p["hours_per_week"]*4.3*(0.8 if anxiety>=7 else 1.0)
    months={};m,room=1,cap
    for s in order:
        rem=SKILLS[s][0]
        while rem>0:
            take=min(rem,room); months.setdefault(m,{}); months[m][s]=months[m].get(s,0)+take
            rem-=take;room-=take
            if room<=1e-6: m+=1;room=cap
    ms=[dict(month=k,skills=list(v),hours=round(sum(v.values()))) for k,v in sorted(months.items())]
    used=max(months) if months else 0
    return dict(milestones=ms,skill_months=used,months_left=p["months_left"],overflow=used>p["months_left"],
                shared=sorted([s for s,c in need.items() if c>1]),total_hours=hours(need),weekly=round(cap/4.3,1))

def headsup(months_left):
    h=["Placement season is close: lock your resume and two portfolio projects first." if months_left<=6 else "You have runway: build fundamentals first, then projects, then apply."]
    return h+["Open-source programmes and hackathons often open applications months ahead; check their calendars now.",
        "Certifications are worth it only when a target role lists them; confirm before you pay.",
        "Plan a mock interview at the end of every milestone block, not only at the end."]
