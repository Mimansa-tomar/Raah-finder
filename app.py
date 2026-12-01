"""RAAH FINDER: career path recommender with a 3D path-finding roadmap. Run: streamlit run app.py"""
import numpy as np, pandas as pd, plotly.graph_objects as go, streamlit as st
import streamlit.components.v1 as components
from data.knowledge import SKILLS, CAREERS, BY_ID, CLUSTERS, INTERESTS, SOFT, COMPANY_TYPES, ALUMNI, MYTHS
from engine import recommend as E, resume as R
from components.route3d import route_html
import db

st.set_page_config(page_title="RAAH FINDER", page_icon="🧭", layout="wide", initial_sidebar_state="expanded")
st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,600;0,9..144,700;0,9..144,800;1,9..144,600;1,9..144,700&family=Syne:wght@600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');
/* Reference editorial luxury + playful tech studios: Fraunces (hero & display), Syne (catchy nav & kickers), Plus Jakarta Sans (UI & body) */
.stApp{font-family:'Plus Jakarta Sans',sans-serif;background-color:#0B0E14;background-image:radial-gradient(900px 420px at 85% -10%,rgba(242,163,58,.08),transparent 60%),radial-gradient(700px 380px at 10% 0%,rgba(60,200,232,.07),transparent 60%),linear-gradient(rgba(242,163,58,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(242,163,58,.05) 1px,transparent 1px);background-size:auto,auto,64px 64px,64px 64px}
.stApp p,.stApp li,.stApp label,.stApp input,.stApp textarea,.stApp [data-testid="stCaptionContainer"]{font-family:'Plus Jakarta Sans',sans-serif}
h1,h2{font-family:'Fraunces',serif!important;font-weight:800!important;letter-spacing:-.02em;line-height:1.08}
h1 span{color:#F2A33A;font-style:italic;font-weight:700}
h3,h4{font-family:'Syne',sans-serif!important;font-weight:700!important;letter-spacing:.02em}
.kick{font-family:'Syne',sans-serif;color:#3CC8E8;letter-spacing:3.5px;font-size:.78rem;font-weight:700;text-transform:uppercase}
.card{background:rgba(20,26,36,.85);border:1px solid #2A3342;border-top:3px solid #F2A33A;border-radius:14px;padding:16px 18px;margin-bottom:10px}
.card.c{border-top-color:#3CC8E8}.pill{display:inline-block;background:#1b2433;border:1px solid #2A3342;border-radius:999px;padding:3px 11px;font-family:'Syne',sans-serif;font-size:.72rem;font-weight:600;color:#3CC8E8;margin:0 6px 4px 0}
.soft{color:#A9B3C4}.big{font-family:'Fraunces',serif;font-size:2.55rem;color:#F2A33A;font-weight:800;line-height:1.05}
div.stButton>button{font-family:'Syne',sans-serif;font-weight:600;letter-spacing:.02em;border-radius:999px;border:1px solid #F2A33A;background:transparent;color:#F2A33A;transition:all .2s ease}
div.stButton>button:hover{background:#F2A33A;color:#0B0E14;transform:translateY(-1px)}

/* Continuous circular website top bar */
.nav-shell{background:linear-gradient(135deg,rgba(20,26,36,.92),rgba(13,17,25,.95));border:1px solid #2A3342;border-radius:18px;padding:12px 16px 6px;margin-bottom:14px;box-shadow:0 10px 30px rgba(0,0,0,.35)}
.nav-head{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;margin-bottom:8px}
.brand{font-family:'Syne',sans-serif;font-weight:800;font-size:1.15rem;letter-spacing:.08em;color:#E8EAF0}.brand span{color:#F2A33A;font-family:'Fraunces',serif;font-style:italic}
.loop-pill{font-family:'Syne',sans-serif;font-size:.72rem;letter-spacing:.12em;text-transform:uppercase;color:#3CC8E8;background:rgba(60,200,232,.09);border:1px solid rgba(60,200,232,.3);padding:4px 12px;border-radius:999px}
.st-key-top_nav{position:relative;padding:6px 0 4px}
.st-key-top_nav::before{content:"";position:absolute;left:16px;right:16px;top:50%;height:1px;background:linear-gradient(90deg,rgba(60,200,232,.2),rgba(242,163,58,.45),rgba(60,200,232,.2));z-index:0;pointer-events:none}
.st-key-top_nav div.stButton{position:relative;z-index:1}
.st-key-top_nav div.stButton>button{font-family:'Syne',sans-serif!important;font-size:.77rem!important;padding:6px 13px!important;min-height:0!important;border-radius:999px!important;white-space:nowrap!important}
.st-key-top_nav div.stButton>button[data-testid*="secondary"],.st-key-top_nav div.stButton>button[data-testid*="tertiary"]{background:#0E131D!important;border:1px solid #2A3342!important;color:#C7D0DF!important}
.st-key-top_nav div.stButton>button[data-testid*="secondary"]:hover,.st-key-top_nav div.stButton>button[data-testid*="tertiary"]:hover{border-color:#3CC8E8!important;color:#3CC8E8!important;background:#141C2B!important}
.st-key-top_nav div.stButton>button[data-testid*="primary"]{background:linear-gradient(135deg,#F2A33A,#ffbe5c)!important;border:1px solid #F2A33A!important;color:#0B0E14!important;font-weight:700!important;box-shadow:0 0 18px rgba(242,163,58,.35)}

/* Continuous circular footer */
.loop-foot{margin-top:26px;padding-top:14px;border-top:1px dashed #2A3342}
.st-key-loop_nav div.stButton>button[data-testid*="primary"]{background:#F2A33A!important;color:#0B0E14!important;border-color:#F2A33A!important;font-weight:700!important}
.st-key-loop_nav div.stButton>button[data-testid*="secondary"]{border-color:#2A3342!important;color:#A9B3C4!important}
.st-key-loop_nav div.stButton>button[data-testid*="secondary"]:hover{border-color:#3CC8E8!important;color:#3CC8E8!important;background:rgba(60,200,232,.08)!important}

/* Slim side profile bar + clickable profile icon */
[data-testid="stSidebar"]{background:rgba(14,19,29,.97);border-right:1px solid #232C3B}
.st-key-side_profile_icon div.stButton>button{width:100%!important;border-radius:16px!important;padding:12px 14px!important;background:linear-gradient(135deg,rgba(242,163,58,.14),rgba(60,200,232,.10))!important;border:1px solid rgba(242,163,58,.55)!important;color:#E8EAF0!important;font-family:'Syne',sans-serif!important;text-align:left!important;box-shadow:0 6px 20px rgba(0,0,0,.25)}
.st-key-side_profile_icon div.stButton>button:hover{background:linear-gradient(135deg,rgba(242,163,58,.28),rgba(60,200,232,.18))!important;border-color:#F2A33A!important;color:#fff!important}
.side-mini{background:rgba(20,26,36,.72);border:1px solid #2A3342;border-radius:12px;padding:10px 12px;margin:8px 0 12px;font-size:.86rem}
.live-sync{display:inline-flex;align-items:center;gap:8px;background:rgba(60,200,232,.08);border:1px solid rgba(60,200,232,.3);border-radius:999px;padding:4px 14px;font-family:'Syne',sans-serif;font-size:.76rem;color:#3CC8E8;margin-bottom:8px}
</style>""", unsafe_allow_html=True)

PHASES = [
    ("Home", "01 · Front 3D"),
    ("My Profile", "02 · Profile"),
    ("Directions", "03 · Directions"),
    ("Roadmap", "04 · Roadmap"),
    ("Projects & Heads-up", "05 · Projects"),
    ("Resume Grader", "06 · Resume"),
    ("Companies & Network", "07 · Network"),
    ("Feeling Overwhelmed?", "08 · Wellbeing ↺"),
]
PHASE_NAMES = [p[0] for p in PHASES]

S = st.session_state
S.setdefault("profile", None)
S.setdefault("pin", [])
S.setdefault("no", [])
S.setdefault("wins", [])
S.setdefault("page", "Home")
S.setdefault("visited", ["Home"])
S.setdefault("resume_score", None)
S.setdefault("fav_companies", "")
S.setdefault("intros", [])
S.setdefault("loop_done", False)
P = S.profile

def goto(target):
    S.page = target
    if target not in S.visited:
        S.visited.append(target)
    st.rerun()

def kick(t):
    st.markdown(f"<div class='kick'>{t}</div>", unsafe_allow_html=True)

def need_profile():
    if not P:
        st.info("Let's start with a few things about you in **My Profile** first.")
        if st.button("Start 02 · My Profile →", key="need_prof_btn"):
            goto("My Profile")
        st.stop()

def build_home_nodes():
    if not P:
        return [
            dict(label="You are here", sub="Today"),
            dict(label="Skills", sub="what you have"),
            dict(label="Directions", sub="many doors"),
            dict(label="Projects", sub="proof of work"),
            dict(label="Resume", sub="keyword-ready"),
            dict(label="Network", sub="alumni & mentors"),
            dict(label="Offer-ready", sub="your goal"),
        ]
    recs = E.recommend(P, exclude=S.no)
    targets = S.pin or [r["id"] for r in recs[:3]]
    top_role = BY_ID[targets[0]]["name"]
    top_score = next((r["score"] for r in recs if r["id"] == targets[0]), recs[0]["score"])
    rm = E.roadmap(P, targets, P["anxiety"])
    proj_hint = BY_ID[targets[0]]["projects"][0]
    proj_sub = proj_hint[:26] + ("…" if len(proj_hint) > 26 else "")
    res_sub = f"Score {S.resume_score}/100" if S.resume_score is not None else "Ready to grade"
    net_sub = (S.fav_companies[:24] + ("…" if len(S.fav_companies) > 24 else "")) if S.fav_companies else (f"{len(S.intros)} intro(s) drafted" if S.intros else "Alumni & mentors")
    return [
        dict(label=f"{P['name']} · {P['branch']}", sub=f"CGPA {P['cgpa']:.1f} · {P['months_left']}m left"),
        dict(label=f"{len(P['skills'])} Skills", sub=", ".join(P["skills"][:3]) or f"{P['hours_per_week']}h/wk"),
        dict(label="Pinned Goal" if S.pin else "Top Match", sub=f"{top_role} ({top_score}%)"),
        dict(label=f"{rm['skill_months']}m Roadmap", sub=f"{rm['total_hours']}h gap · {rm['weekly']}h/wk"),
        dict(label="Projects", sub=proj_sub),
        dict(label="Resume", sub=res_sub),
        dict(label="Network", sub=net_sub),
        dict(label="Offer-ready", sub=f"{top_role} · {len(S.wins)} wins"),
    ]

@st.dialog("Status of Your Goals", width="medium", icon="🎯")
def show_goal_status():
    if not P:
        st.markdown("### You haven't set your profile yet")
        st.caption("Complete **My Profile** to unlock personalized goal tracking, skill readiness, and your live 3D route.")
        st.progress(len(S.visited) / len(PHASES), text=f"Journey explored: {len(S.visited)}/{len(PHASES)} phases")
        c1, c2 = st.columns(2)
        if c1.button("Set Up My Profile →", type="primary", use_container_width=True):
            goto("My Profile")
        if c2.button("View Front 3D Chart", use_container_width=True):
            goto("Home")
        return

    recs = E.recommend(P, exclude=S.no)
    targets = S.pin or [r["id"] for r in recs[:3]]
    top_r = next((r for r in recs if r["id"] == targets[0]), recs[0])
    rm = E.roadmap(P, targets, P["anxiety"])
    need_all = E.closure(BY_ID[targets[0]]["skills"])
    have_all = E.closure(P["skills"])
    covered = len(need_all & have_all)
    total_req = max(1, len(need_all))

    st.markdown(f"### {P['name']} · {P['branch']} (Sem {P['sem']})")
    st.caption(f"Primary Target: **{top_r['name']}** ({top_r['score']}% match) · {'✅ On track for your timeline' if not rm['overflow'] else '⏳ Stretch timeline — boost weekly hrs or narrow targets'}")

    m1, m2, m3 = st.columns(3)
    m1.metric("Months Left", f"{P['months_left']} mo")
    m2.metric("Plan Needs", f"{rm['skill_months']} mo")
    m3.metric("Skill Gap", f"{rm['total_hours']} hrs")

    st.progress(covered / total_req, text=f"Core skills for {top_r['name']}: {covered}/{total_req} covered")

    checks = [
        ("Profile & Timeline", True, f"{P['hours_per_week']}h/wk · Stress {P['anxiety']}/10"),
        ("Target Directions", len(S.pin) > 0, f"{len(S.pin)} pinned" if S.pin else f"Using top {len(targets)} matches"),
        ("Month-by-Month Roadmap", "Roadmap" in S.visited, f"{rm['skill_months']} months · {rm['weekly']}h/wk"),
        ("Projects Planned", "Projects & Heads-up" in S.visited, f"{len(targets)} role build(s)"),
        ("Resume Readiness", S.resume_score is not None, f"{S.resume_score}/100" if S.resume_score is not None else "Not graded yet"),
        ("Companies & Network", bool(S.fav_companies or S.intros), f"{len(S.intros)} intro(s) drafted" + (f" · {S.fav_companies}" if S.fav_companies else "")),
        ("Small Wins Logged", len(S.wins) > 0, f"{len(S.wins)} win(s) this week"),
        ("Circular Journey", S.loop_done or len(S.visited) == len(PHASES), f"{len(S.visited)}/{len(PHASES)} phases visited"),
    ]
    for title, ok, detail in checks:
        st.markdown(f"{'✅' if ok else '○'} **{title}** — <span class='soft'>{detail}</span>", unsafe_allow_html=True)

    b1, b2 = st.columns(2)
    if b1.button("↺ Open Updated 3D Chart", type="primary", use_container_width=True):
        goto("Home")
    if b2.button("Edit My Profile", use_container_width=True):
        goto("My Profile")

# Side Profile Bar (keeps profile bar on the side with clickable Profile Icon for Goal Status)
with st.sidebar:
    st.markdown("<div class='brand' style='margin-bottom:10px'>🧭 RAAH <span>Finder</span></div>", unsafe_allow_html=True)
    avatar = P["name"][0].upper() if P else "👤"
    label_name = P["name"] if P else "Explorer"
    with st.container(key="side_profile_icon"):
        if st.button(f"◉  {avatar} · {label_name}\n\nGoal Status & Progress ↗", key="profile_icon_btn", help="Click to view the status of your goals"):
            show_goal_status()

    if P:
        recs_side = E.recommend(P, exclude=S.no)
        t_side = S.pin or [r["id"] for r in recs_side[:1]]
        goal_name = BY_ID[t_side[0]]["name"]
        st.markdown(
            f"<div class='side-mini'><b>{P['months_left']} months</b> on the clock<br>"
            f"<span class='soft'>Target:</span> <span style='color:#F2A33A'>{goal_name}</span><br>"
            f"<span class='soft'>Journey:</span> {len(S.visited)}/{len(PHASES)} phases · {len(S.wins)} wins</div>",
            unsafe_allow_html=True,
        )
        st.progress(len(S.visited) / len(PHASES))
    else:
        st.caption("Click the profile icon above anytime to inspect your goal status.")

    st.divider()
    who = st.radio("I am a", ["Student", "Professor"], horizontal=True)
    if who == "Professor":
        st.caption("Demo mode: use streamlit-authenticator for real logins.")

# Top Continuous Website Navigation Bar (for Student mode)
if who == "Student":
    cur_idx = PHASE_NAMES.index(S.page) if S.page in PHASE_NAMES else 0
    st.markdown(
        f"<div class='nav-shell'><div class='nav-head'>"
        f"<div class='brand'>🧭 RAAH <span>Finder</span></div>"
        f"<div class='loop-pill'>Continuous Route · {len(S.visited)}/{len(PHASES)} Explored · ↺ Circles Back to 3D Chart</div>"
        f"</div>",
        unsafe_allow_html=True,
    )
    with st.container(key="top_nav", horizontal=True, wrap=True, vertical_alignment="center", gap="small"):
        for pname, short_lbl in PHASES:
            is_cur = (S.page == pname)
            prefix = "✓ " if (pname in S.visited and not is_cur) else ""
            if st.button(f"{prefix}{short_lbl}", key=f"nav_{pname}", type="primary" if is_cur else "secondary"):
                goto(pname)
    st.markdown("</div>", unsafe_allow_html=True)

page = S.page if who == "Student" else "Cohort Dashboard"

if page == "Home":
    kick("CAREER PATH RECOMMENDER FOR COLLEGE STUDENTS")
    st.markdown("# Find your <span>RAAH</span>, not just a job title", unsafe_allow_html=True)
    st.markdown("<p class='soft'>Tech has far more doors than the five everyone talks about. Tell us who you are and how much time you have; we'll map directions, the skills in the way, and a route you can change anytime.</p>", unsafe_allow_html=True)
    if P:
        badge = "Circular journey complete — live 3D route updated with all your data" if S.loop_done else f"Live 3D Route synced for {P['name']} · {len(S.visited)}/{len(PHASES)} phases explored"
        st.markdown(f"<div class='live-sync'>● {badge}</div>", unsafe_allow_html=True)
    components.html(route_html(build_home_nodes(), 560), height=570)
    a, b, c = st.columns(3)
    for col, t, d in [
        (a, "Time-first", "Every suggestion respects the months you really have."),
        (b, "Direction, not a script", "Branching routes; switch paths without losing progress."),
        (c, "Human pace", "Anxious? The plan gets gentler and celebrates small wins."),
    ]:
        col.markdown(f"<div class='card'><b>{t}</b><br><span class='soft'>{d}</span></div>", unsafe_allow_html=True)

elif page == "My Profile":
    kick("STEP 1"); st.markdown("# Tell us about you")
    d = P or {}
    branches = ["CSE", "IT", "ECE", "EEE", "Mechanical", "Other"]
    envs = ["Hybrid", "Office", "Flexible"]
    with st.form("f"):
        a, b = st.columns(2)
        name = a.text_input("What should we call you?", d.get("name", ""))
        branch = b.selectbox("Branch", branches, index=branches.index(d.get("branch", "CSE")) if d.get("branch") in branches else 0)
        c1, c2, c3 = st.columns(3)
        sem = c1.slider("Current semester", 1, 8, d.get("sem", 6))
        cgpa = c2.number_input("CGPA", 0.0, 10.0, d.get("cgpa", 7.0), .1)
        months = c3.slider("Months until you start applying", 2, 30, d.get("months_left", (8 - sem) * 6 + 3))
        hpw = st.slider("Hours per week you can honestly give", 2, 30, d.get("hours_per_week", 8))
        skills = st.multiselect("Skills you already have", sorted(SKILLS), d.get("skills", []))
        c4, c5 = st.columns(2)
        soft = c4.multiselect("Soft skills", SOFT, d.get("soft", []))
        inter = c5.multiselect("What pulls you in?", INTERESTS, d.get("interests", []))
        env = st.selectbox("Preferred work style", envs, index=envs.index(d.get("env", "Hybrid")) if d.get("env") in envs else 0)
        anx = st.slider("How heavy does the job hunt feel right now? (1 light, 10 heavy)", 1, 10, d.get("anxiety", 5))
        if st.form_submit_button("Show me my directions →"):
            if not name:
                st.warning("A name helps us keep this human 🙂")
            else:
                S.profile = dict(name=name, branch=branch, sem=sem, cgpa=cgpa, months_left=months, hours_per_week=hpw, skills=skills, soft=soft, interests=inter, env=env, anxiety=anx)
                db.save(S.profile, [r["name"] for r in E.recommend(S.profile)[:5]])
                st.success("Saved! Continue to **Directions** below or in the journey bar above.")

elif page == "Directions":
    need_profile(); kick("STEP 2"); st.markdown(f"# {P['name']}, here are your directions")
    st.caption("Pin what excites you, dismiss what doesn't, and the ranking adapts.")
    recs = E.recommend(P, exclude=S.no)
    cl = pd.DataFrame(recs[:10]).groupby("cluster")["score"].max().sort_values(ascending=False)
    st.markdown("".join(f"<span class='pill'>{k} · {v}</span>" for k, v in cl.items()), unsafe_allow_html=True)
    cols = st.columns(3)
    for i, r in enumerate(recs[:6]):
        with cols[i % 3]:
            st.markdown(f"<div class='card'><span class='pill'>{r['cluster']}</span><h3 style='margin:4px 0'>{r['name']}</h3><div class='big'>{r['score']}</div><span class='soft'>match score</span></div>", unsafe_allow_html=True)
            st.progress(r["score"] / 100)
            for w in r["why"]: st.caption("• " + w)
            if r["missing"]: st.caption("Missing: " + ", ".join(r["missing"]))
            st.caption("✅ Fits your timeline" if r["feasible"] else "⏳ Stretch for your timeline: still possible with more weekly hours")
            b1, b2 = st.columns(2)
            if b1.button("📌 Pin", key="p" + r["id"]) and r["id"] not in S.pin:
                S.pin.append(r["id"]); st.rerun()
            if b2.button("Not for me", key="n" + r["id"]):
                S.no.append(r["id"]); S.pin = [x for x in S.pin if x != r["id"]]; st.rerun()
    if S.pin: st.success("Pinned: " + ", ".join(BY_ID[x]["name"] for x in S.pin) + "  →  continue to your **Roadmap**")

elif page == "Roadmap":
    need_profile(); kick("STEP 3"); st.markdown("# Your route, month by month")
    recs = E.recommend(P, exclude=S.no); targets = S.pin or [r["id"] for r in recs[:3]]
    st.caption("Targets: " + ", ".join(BY_ID[t]["name"] for t in targets) + ("" if S.pin else "  (top 3; pin roles to choose your own)"))
    rm = E.roadmap(P, targets, P["anxiety"])
    a, b, c = st.columns(3); a.metric("Months you have", rm["months_left"]); b.metric("Months this plan needs", rm["skill_months"]); c.metric("Suggested hours / week", rm["weekly"])
    if rm["overflow"]: st.warning("This is tight. Options: raise weekly hours, narrow to fewer roles, or start with the shared skills below. Directions can change; progress on shared skills carries over.")
    elif P["anxiety"] >= 7: st.info("You said this feels heavy, so the plan runs at a gentler pace. Small, finished steps count.")
    nodes = [dict(label="You are here", sub=", ".join(P["skills"][:3]) or "Day 1")]
    for m in rm["milestones"][:6]: nodes.append(dict(label=f"Month {m['month']}", sub=", ".join(m["skills"][:3])))
    nodes += [dict(label="Resume + mock interviews", sub="polish"), dict(label="Offer-ready", sub=BY_ID[targets[0]]["name"])]
    components.html(route_html(nodes, 540), height=550)
    if rm["shared"]: st.markdown("**Shared skills** (learn first, they help several roles): " + ", ".join(rm["shared"]))
    best = recs[0]["id"]
    for t in targets:
        if t != best:
            path, cost = E.role_path(best, t); st.markdown(f"**Bridge route** to {BY_ID[t]['name']}: " + " → ".join(BY_ID[x]["name"] for x in path) + f"  (≈ {cost} hours of new skills)")
    with st.expander("Month-by-month detail"):
        for m in rm["milestones"]: st.write(f"Month {m['month']} · {m['hours']} h · " + ", ".join(m["skills"]))

elif page == "Projects & Heads-up":
    need_profile(); kick("STEP 4"); st.markdown("# Projects that prove it, and early warnings")
    recs = E.recommend(P, exclude=S.no); targets = S.pin or [r["id"] for r in recs[:3]]
    cols = st.columns(len(targets))
    for col, t in zip(cols, targets):
        c = BY_ID[t]; col.markdown(f"<div class='card c'><b>{c['name']}</b></div>", unsafe_allow_html=True)
        col.markdown(f"**Starter:** {c['projects'][0]}"); col.markdown(f"**Stretch:** {c['projects'][1]}")
    st.markdown("### Heads-up")
    for h in E.headsup(P["months_left"]): st.markdown("• " + h)

elif page == "Resume Grader":
    need_profile(); kick("RESUME"); st.markdown("# How does your resume read to a recruiter?")
    recs = E.recommend(P, exclude=S.no); targets = S.pin or [r["id"] for r in recs[:2]]
    extra = st.selectbox("Also grade for a role you want to grow into", ["(none)"] + [c["name"] for c in CAREERS])
    if extra != "(none)": targets = list(dict.fromkeys(targets + [c["id"] for c in CAREERS if c["name"] == extra]))
    up = st.file_uploader("Upload PDF (optional)", type="pdf"); text = ""
    if up:
        try:
            import pdfplumber
            with pdfplumber.open(up) as pdf: text = "\n".join((p.extract_text() or "") for p in pdf.pages)
        except Exception as e:
            st.error(f"Couldn't read that PDF ({e}). Paste the text instead.")
    text = st.text_area("…or paste your resume text", text, height=220)
    if text.strip():
        g = R.grade(text, targets)
        S.resume_score = g["score"]
        st.markdown(f"<div class='big'>{g['score']}/100</div>", unsafe_allow_html=True); st.progress(g["score"] / 100)
        a, b = st.columns(2); a.success("Found: " + (", ".join(g["found"]) or "none yet")); b.warning("Missing: " + (", ".join(g["missing"]) or "nothing"))
        for t in g["tips"]: st.markdown("• " + t)

elif page == "Companies & Network":
    need_profile(); kick("COMPANIES"); st.markdown("# Where could you fit, and who can help?")
    st.markdown("### Know your preferred companies?")
    fav = st.text_input("Type them, separated by commas (leave empty if you're not sure)", value=S.fav_companies)
    S.fav_companies = fav.strip()
    if S.fav_companies: st.success("Noted: " + S.fav_companies + ". Tip: read each company's careers page for the exact role skills and compare them with your roadmap.")
    else: st.info("No worries. Here is how the main kinds of employers hire.")
    for n, d, p in COMPANY_TYPES:
        with st.expander(n): st.write(d); st.caption(p + " (General patterns; always check the specific company.)")
    st.markdown("### Alumni & mentor window"); st.caption("DEMO profiles. In production these are opt-in members of your college network.")
    f = st.selectbox("Direction", ["All"] + list(CLUSTERS))
    for nm, role, ct, cl, note in ALUMNI:
        if f in ("All", cl):
            st.markdown(f"<div class='card c'><b>{nm}</b> · {role} · {ct}<br><span class='soft'>{note}</span></div>", unsafe_allow_html=True)
            if st.button("Draft an intro message", key=nm):
                if nm not in S.intros: S.intros.append(nm)
                st.code(f"Hi {nm.split()[0]}, I'm {P['name']}, a {P['branch']} student exploring {cl}. I admire your path into {role}. Could I ask you 2-3 questions about how you started, in a 15-minute chat at your convenience? Thank you for considering it.")

elif page == "Feeling Overwhelmed?":
    need_profile(); kick("WELLBEING"); st.markdown("# You're not behind. You're at the start of a route.")
    a = P["anxiety"]
    st.info("It makes sense for this to feel heavy. Let's shrink it: pick one thing for this week." if a >= 7 else "You sound steady. Keep the pace and keep the wins visible.")
    st.markdown("### Small wins this week")
    w = st.text_input("Add one thing you finished")
    if w and (not S.wins or S.wins[-1] != w): S.wins.append(w)
    for x in S.wins[-5:]: st.markdown("✅ " + x)
    st.markdown("### Myth vs reality")
    for m, r in MYTHS:
        with st.expander(m): st.write(r)
    st.caption("This is a guidance tool, not counselling. If stress feels unmanageable, please talk to your college counsellor or someone you trust.")

else:
    kick("PROFESSOR VIEW (DEMO DATA)"); st.markdown("# Cohort dashboard")
    rng = np.random.default_rng(7); sk = list(SKILLS); rows = []
    for i in range(60):
        p = dict(skills=list(rng.choice(sk, rng.integers(2, 8), replace=False)), interests=list(rng.choice(INTERESTS, 2, replace=False)), soft=list(rng.choice(SOFT, 2, replace=False)),
                 cgpa=float(rng.uniform(5.5, 9.2)), months_left=int(rng.integers(3, 12)), hours_per_week=int(rng.integers(3, 15)), env="Hybrid")
        r = E.recommend(p)[0]; rows.append(dict(id=f"S{i+1:03d}", top=r["name"], cluster=r["cluster"], feasible=r["feasible"], skills=p["skills"], anxiety=int(rng.integers(1, 11)), gap=r["hours_needed"] - r["hours_avail"]))
    df = pd.DataFrame(rows); dem = {}
    for c in CAREERS:
        for s in E.closure(c["skills"]): dem[s] = dem.get(s, 0) + c["demand"]
    lack = {s: dem[s] * (1 - sum(s in r["skills"] for r in rows) / 60) for s in dem}; top = sorted(lack.items(), key=lambda x: -x[1])[:12]
    a, b, c = st.columns(3); a.metric("Students (demo)", 60); b.metric("Timeline at risk", int((~df.feasible).sum())); c.metric("Feeling overwhelmed (8+)", int((df.anxiety >= 8).sum()))
    fig = go.Figure(go.Bar(x=[v for _, v in top], y=[k for k, _ in top], orientation="h", marker_color="#F2A33A")); fig.update_layout(title="Curriculum vs market: highest-demand skills the cohort lacks", template="plotly_dark", height=420, yaxis=dict(autorange="reversed"), paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, use_container_width=True)
    d2 = df.groupby("cluster").size().sort_values(); f2 = go.Figure(go.Bar(x=d2.values, y=d2.index, orientation="h", marker_color="#3CC8E8")); f2.update_layout(title="Where students are heading", template="plotly_dark", height=340, paper_bgcolor="rgba(0,0,0,0)"); st.plotly_chart(f2, use_container_width=True)
    st.markdown("### Students who may need a mentoring conversation (anonymised IDs)")
    st.dataframe(df[(~df.feasible) | (df.anxiety >= 8)][["id", "top", "gap", "anxiety"]].rename(columns={"top": "Likely direction", "gap": "Hours short", "anxiety": "Stress (1-10)"}), use_container_width=True)
    st.caption("Suggested workshops: " + ", ".join(k for k, _ in top[:4]) + ". Real deployments should use opt-in, anonymised data.")

# Circular continuous website footer (loops from Phase 8 back to Phase 1 Front 3D Chart with updated data)
if who == "Student":
    idx = PHASE_NAMES.index(page)
    prev_name, prev_short = PHASES[(idx - 1) % len(PHASES)]
    next_name, next_short = PHASES[(idx + 1) % len(PHASES)]
    is_last = (idx == len(PHASES) - 1)
    st.markdown("<div class='loop-foot'></div>", unsafe_allow_html=True)
    with st.container(key="loop_nav", horizontal=True, wrap=True, horizontal_alignment="distribute", vertical_alignment="center"):
        if st.button(f"← {prev_short}", key="foot_prev", type="secondary"):
            goto(prev_name)
        st.caption(f"Phase {idx + 1} of {len(PHASES)} · Continuous Journey")
        next_label = "↺ Complete Circle · Front 3D Chart (Updated) →" if is_last else f"Next: {next_short} →"
        if st.button(next_label, key="foot_next", type="primary"):
            if is_last:
                S.loop_done = True
            goto(next_name)
