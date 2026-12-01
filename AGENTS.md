# RAAH FINDER: project brief for coding agents (Google Antigravity)
Purpose: career path recommender for tech college students (DAVV IIPS M.Tech IT project). Guidance tool, not counselling, no job guarantees.
Run: `pip install -r requirements.txt && streamlit run app.py`
Structure: `app.py` (UI, pages) · `engine/recommend.py` (scoring, skill gap, Dijkstra role bridge, timeline) · `engine/resume.py` · `data/knowledge.py` (career graph) · `components/route3d.py` (Three.js route scene) · `db.py` (SQLite history).
Design: dark map look (#0B0E14), amber route (#F2A33A), cyan nodes (#3CC8E8), Space Grotesk + Inter. 3D grid, glowing path that draws itself, beams, floating labels. Keep copy warm and human.
Weights: tech 30, interest 20, time 15, academic 10, demand 10, soft 10, work 5.
Roadmap ideas to implement next: login with streamlit-authenticator, real alumni opt-in table in SQLite, market-demand CSV refresh, PDF report export, scikit-learn cosine/TF-IDF for resume matching, tests in `tests/`.
Rules: keep Python 3.10+, no personal data collection, alumni and professor data must be opt-in and anonymised.
