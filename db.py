import json, sqlite3, time
from pathlib import Path

DB = Path(__file__).resolve().parent / "raah.db"

def _c():
    c = sqlite3.connect(DB)
    c.execute("create table if not exists snap(ts real,name text,profile text,top text)")
    return c

def save(profile, top):
    with _c() as c:
        c.execute("insert into snap values(?,?,?,?)", (time.time(), profile.get("name", ""), json.dumps(profile), json.dumps(top)))

def history(name):
    with _c() as c:
        return c.execute("select ts,top from snap where name=? order by ts desc limit 10", (name,)).fetchall()
