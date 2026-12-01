"""Keyword-based resume grader against target roles."""
import re
from data.knowledge import BY_ID
ALIAS={"Machine Learning":["machine learning","ml"],"CI/CD":["ci/cd","github actions","jenkins"],"HTML/CSS":["html","css"],
 "Node.js":["node.js","nodejs","node"],"Data Structures":["data structures","dsa","algorithms"],"Cloud Basics":["aws","azure","gcp","cloud"],
 "Data Visualization":["data visualization","tableau","power bi","matplotlib","plotly"],"Cybersecurity Basics":["cybersecurity","security"],
 "NLP":["nlp","natural language"],"Embedded C":["embedded c","embedded"],"APIs":["api","apis","rest"],"Product Thinking":["product"]}
SECTIONS={"Education":["education","b.tech","m.tech","degree"],"Skills":["skills","technologies"],"Projects":["project"],"Experience":["experience","intern"]}
VERBS=["built","developed","designed","implemented","deployed","led","improved","analysed","analyzed","automated","created"]
def _has(text,term): return re.search(r"(?<![a-z0-9])"+re.escape(term)+r"(?![a-z0-9])",text) is not None
def grade(text,targets):
    t=text.lower(); kws=sorted({s for r in targets for s in BY_ID[r]["skills"]})
    found=[k for k in kws if any(_has(t,a) for a in ALIAS.get(k,[k.lower()]))]
    miss=[k for k in kws if k not in found]
    secs={s:any(w in t for w in ws) for s,ws in SECTIONS.items()}
    metrics=len(re.findall(r"\d+%|\d+\+|\b\d{2,}\b",t)); verbs=sum(v in t for v in VERBS)
    sc=60*(len(found)/len(kws) if kws else 0)+20*sum(secs.values())/len(secs)+10*min(1,metrics/3)+10*min(1,verbs/4)
    tips=[]
    if miss: tips.append("Add evidence (a project line, not just a keyword) for: "+", ".join(miss[:6]))
    tips+=[f"Add a {s} section." for s,ok in secs.items() if not ok]
    if metrics<3: tips.append("Add numbers to your results (users, % improvement, dataset size).")
    if verbs<4: tips.append("Start bullet points with action verbs such as built, deployed, automated.")
    return dict(score=round(sc),found=found,missing=miss,sections=secs,tips=tips)
