# RAAH FINDER 🧭
Career Path Recommender for College Students: time-first, direction-based, with a 3D path-finding roadmap.

**Live App:** [RAAH FINDER · Streamlit](https://raah-finder-brvkamapqjwhullalbnibx.streamlit.app/)

## Run
```
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
The 3D scene loads Three.js from cdnjs, so the browser needs internet.

## Open in Antigravity
Open this folder as a workspace, read `AGENTS.md`, then ask the agent to run the app and extend it (see the "next" list there).

## Features
Profile & timeline · 8 career clusters, 21 roles · adaptive Pin / Not-for-me ranking · skill-gap and Dijkstra role bridge · month-by-month roadmap in 3D · projects and heads-ups · resume keyword grader · companies and alumni window (demo data) · wellbeing panel · professor dashboard (demo data).

## Notes
Scoring weights: tech 30 · interest 20 · time 15 · academic 10 · demand 10 · soft 10 · work 5. Cosine similarity is implemented in NumPy; swap in scikit-learn if preferred.
Demand values and company patterns are curated estimates; update them in `data/knowledge.py`.
