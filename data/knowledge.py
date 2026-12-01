"""Career knowledge graph: skills (hours, prerequisites), careers, adjacency, companies, demo alumni."""
SKILLS = {  # skill: (hours to learn from scratch, [prerequisites])
 "Python":(40,[]),"SQL":(30,[]),"Statistics":(40,[]),"Excel":(15,[]),"Pandas":(25,["Python"]),
 "Machine Learning":(70,["Python","Statistics","Pandas"]),"Deep Learning":(70,["Machine Learning"]),
 "NLP":(50,["Machine Learning"]),"Prompt Engineering":(15,[]),"Data Visualization":(20,["Pandas"]),
 "JavaScript":(45,[]),"HTML/CSS":(25,[]),"React":(50,["JavaScript","HTML/CSS"]),"Node.js":(40,["JavaScript"]),
 "Git":(10,[]),"Data Structures":(60,[]),"Java":(50,[]),"APIs":(20,[]),"Databases":(30,["SQL"]),
 "Linux":(25,[]),"Networking":(30,[]),"Cybersecurity Basics":(40,["Networking","Linux"]),
 "Penetration Testing":(50,["Cybersecurity Basics"]),"Cloud Basics":(30,["Linux"]),"Docker":(20,["Linux"]),
 "CI/CD":(20,["Git","Docker"]),"Kubernetes":(35,["Docker"]),"Terraform":(25,["Cloud Basics"]),
 "Figma":(25,[]),"UX Research":(30,[]),"Product Thinking":(25,[]),"Agile":(10,[]),"Analytics":(25,["Excel"]),
 "Testing":(30,[]),"Selenium":(25,["Testing"]),"Embedded C":(60,[]),"Microcontrollers":(40,["Embedded C"]),
 "SEO":(25,[]),"System Design":(50,["Data Structures","APIs"]),
}
INTERESTS = ["Building products","Problem solving","Design & creativity","Data & insights","Security & defense",
 "Infrastructure & systems","AI & research","Business & strategy","Hardware & devices","Communication & people"]
SOFT = ["Communication","Teamwork","Creativity","Leadership","Problem solving","Curiosity"]
CLUSTERS = {
 "Software":["Problem solving","Teamwork"],"Data & AI":["Curiosity","Problem solving"],
 "Security":["Curiosity","Problem solving"],"Cloud & DevOps":["Teamwork","Problem solving"],
 "Product & Design":["Creativity","Communication"],"Quality & Support":["Communication","Teamwork"],
 "Embedded":["Problem solving","Curiosity"],"Growth & Content":["Communication","Creativity"]}
_I=INTERESTS
def _c(i,n,cl,sk,it,dem,cg,env,adj,pr): return dict(id=i,name=n,cluster=cl,skills=sk,interests=[_I[x] for x in it],demand=dem,min_cgpa=cg,env=env,adj=adj,projects=pr)
CAREERS=[
 _c("sdev","Software Developer","Software",["Data Structures","Java","Git","APIs","Databases","Testing"],[0,1],.9,6.5,"Hybrid",["bdev","fdev","qa","emb","devrel"],["Campus lost-and-found app with QR tags","Open-source bug-fix streak: 5 merged PRs"]),
 _c("fdev","Frontend Developer","Software",["HTML/CSS","JavaScript","React","Git","Figma"],[0,2],.85,6,"Hybrid",["fs","ux","sdev"],["3D portfolio site with Three.js","Accessible rebuild of a government portal"]),
 _c("bdev","Backend Developer","Software",["Python","APIs","Databases","SQL","Git","Docker"],[0,1],.85,6.5,"Hybrid",["sdev","fs","deng","devops"],["Rate-limited API for a canteen pre-order system","URL shortener with click analytics"]),
 _c("fs","Full-Stack Developer","Software",["JavaScript","React","Node.js","Databases","Git","APIs"],[0],.85,6,"Hybrid",["fdev","bdev"],["Fest event-booking platform","Real-time study-room finder"]),
 _c("da","Data Analyst","Data & AI",["SQL","Excel","Statistics","Data Visualization","Python"],[3,7],.85,6,"Hybrid",["ds","ba","pm","mkt"],["Analyse your own semester habits vs marks","Local air-quality dashboard"]),
 _c("ds","Data Scientist","Data & AI",["Python","Statistics","Machine Learning","Pandas","SQL"],[3,6],.8,7,"Hybrid",["da","mle","deng"],["Anonymised campus-placement trend model","Competition write-up with honest error analysis"]),
 _c("mle","ML Engineer","Data & AI",["Python","Machine Learning","Deep Learning","Docker","APIs"],[6,0],.8,7,"Hybrid",["ds","genai","bdev"],["Plant-disease classifier served as an API","Model drift monitoring mini-dashboard"]),
 _c("genai","GenAI Engineer","Data & AI",["Python","NLP","Prompt Engineering","APIs"],[6,0],.85,6.5,"Flexible",["mle","bdev"],["Department syllabus Q&A bot","Resume-to-role matcher"]),
 _c("deng","Data Engineer","Data & AI",["Python","SQL","Databases","Cloud Basics","Docker"],[5,3],.85,6.5,"Hybrid",["ds","bdev","cloud"],["Public-API-to-dashboard pipeline","Data-quality checker with alerts"]),
 _c("sec","Cybersecurity Analyst","Security",["Networking","Linux","Cybersecurity Basics","Python"],[4,1],.8,6.5,"Office",["pen","cloud","sup"],["Home-lab log monitor (mini SIEM)","Phishing-awareness quiz for juniors"]),
 _c("pen","Penetration Tester","Security",["Penetration Testing","Linux","Networking","Cybersecurity Basics"],[4,1],.7,6.5,"Flexible",["sec"],["CTF write-up series","Vulnerable app lab, then secure it"]),
 _c("cloud","Cloud Engineer","Cloud & DevOps",["Cloud Basics","Linux","Docker","Terraform","Networking"],[5],.85,6,"Hybrid",["devops","sec","bdev","deng"],["Static site hosted with infrastructure-as-code","Cloud cost-alert bot"]),
 _c("devops","DevOps Engineer","Cloud & DevOps",["Linux","Docker","CI/CD","Kubernetes","Git","Cloud Basics"],[5,0],.85,6,"Hybrid",["cloud","bdev","qa"],["Zero-downtime deploy of your own app","Pipeline that blocks slow tests"]),
 _c("ux","UI/UX Designer","Product & Design",["Figma","UX Research","HTML/CSS","Product Thinking"],[2,9],.7,5.5,"Flexible",["fdev","pm","devrel"],["Redesign a college portal flow","Usability test with five classmates"]),
 _c("pm","Product Manager / Analyst","Product & Design",["Product Thinking","SQL","Analytics","Agile","Excel"],[7,9],.75,6.5,"Office",["ba","ux","da"],["Feature teardown of a delivery app","Roadmap for your hostel mess"]),
 _c("ba","Business Analyst","Product & Design",["Excel","SQL","Agile","Analytics","Product Thinking"],[7,3],.8,6,"Office",["pm","da"],["Process map of admissions","KPI dashboard for a student club"]),
 _c("qa","QA Automation Engineer","Quality & Support",["Testing","Selenium","Python","Git","CI/CD"],[1,0],.75,5.5,"Hybrid",["sdev","devops"],["Bug-bounty on a friend's app","Automated checks for a ticketing site"]),
 _c("sup","Solutions / Support Engineer","Quality & Support",["Linux","Networking","APIs","SQL"],[9,1],.75,5.5,"Hybrid",["sec","cloud","bdev","devrel"],["Troubleshooting playbook","API sandbox with friendly docs"]),
 _c("emb","Embedded Engineer","Embedded",["Embedded C","Microcontrollers","Linux"],[8,1],.7,6.5,"Office",["sdev"],["Smart attendance node","Low-power sensor logger"]),
 _c("mkt","Digital Marketing Analyst","Growth & Content",["SEO","Analytics","Excel","Data Visualization"],[7,2],.7,5.5,"Flexible",["da","ba"],["Grow a niche blog with SEO","A/B test a club poster"]),
 _c("devrel","Technical Writer / DevRel","Growth & Content",["APIs","Git","HTML/CSS","Python"],[9,0],.65,5.5,"Flexible",["sdev","ux","sup"],["Docs for an open-source tool","Short tutorial video series"]),
]
BY_ID={c["id"]:c for c in CAREERS}
for c in CAREERS:
    for a in c["adj"]:
        if c["id"] not in BY_ID[a]["adj"]: BY_ID[a]["adj"].append(c["id"])
COMPANY_TYPES=[
 ("Service companies","Large hiring volume, mass campus drives, strong training programmes.","Usually: CGPA cut-off, aptitude test, technical + HR round. Drives run early in the placement season."),
 ("Product companies","Fewer hires, deeper problem-solving, higher bar on fundamentals.","Usually: online coding test, 2-4 technical rounds, a design discussion for experienced roles."),
 ("Startups","Wide responsibility, fast learning, portfolio matters more than marks.","Usually: portfolio or project review, a take-home task, a conversation with a founder."),
 ("Global capability centres (GCCs)","MNC teams based in India doing core engineering work.","Usually: coding test, technical rounds, managerial round. Strong interest in cloud, data and security."),
 ("Government / PSU tech","Stability, structured growth, exam-based entry.","Usually: national or organisation-specific exams, document verification, interview."),
 ("Research / higher studies","Deep specialisation; labs, MS or PhD routes.","Usually: entrance exams, statement of purpose, research or project evidence, recommendations."),
]
ALUMNI=[  # DEMO placeholders: replace with opt-in profiles from your college database
 ("Alumnus A","Backend Developer","Product company","Software","Happy to review resumes"),
 ("Alumna B","Data Analyst","GCC","Data & AI","Can explain analyst interview rounds"),
 ("Alumnus C","Cloud Engineer","Service company","Cloud & DevOps","Open to a 20-minute career chat"),
 ("Alumna D","UX Designer","Startup","Product & Design","Portfolio feedback"),
 ("Founder E (mentor)","Startup founder","Startup","Software","Opt-in mentor for project ideas and intros"),
 ("Investor F (mentor)","Angel investor","Startup","Product & Design","Opt-in: pitch and startup guidance"),
]
MYTHS=[("Everyone gets a job through one perfect skill.","Employers hire for a mix of fundamentals, projects and communication. A small, visible set of strong skills beats a long list."),
 ("If I am behind my friends, it is too late.","A focused 3-6 month plan changes a profile a lot. Comparing timelines hides how different everyone's starting point is."),
 ("Marks alone decide shortlisting.","Marks open some doors; projects, clarity and resume keywords open many more."),
 ("One rejection means I am not good enough.","Rejections are often about fit, timing or competition. Treat each one as data about what to practise next.")]
