"""Opt-in motivation persistence qualification on disposable Compose only."""
import json
import subprocess
import sys
from pathlib import Path
from smoke import request,get,field,start

STATE=Path(".motivation-smoke.json")
def db_snapshot():
    code="""import sqlite3,json
db=sqlite3.connect('file:/data/live/attempts.sqlite3?mode=ro',uri=True)
tables=('motivation_xp','motivation_achievement_grant','motivation_campaign','motivation_campaign_event')
print(json.dumps({t:db.execute('SELECT * FROM '+t+' ORDER BY rowid').fetchall() for t in tables}))
"""
    return json.loads(subprocess.check_output(["docker","compose","exec","-T","app","python","-c",code],text=True))
def displayed(attempt):
    code="""import sqlite3,json,sys
db=sqlite3.connect('file:/data/live/attempts.sqlite3?mode=ro',uri=True)
qs=json.loads(db.execute('SELECT questions FROM attempt WHERE id=?',(sys.argv[1],)).fetchone()[0])
print(json.dumps([[label for label,key in q.get('display_to_canonical',{k:k for k in q['options']}).items() if key in q['correct']] for q in qs]))
"""
    return json.loads(subprocess.check_output(["docker","compose","exec","-T","app","python","-c",code,attempt],text=True))
def main():
    phase=sys.argv[1]
    assert phase in ("start","resume")
    assert request("/motivation",auth=False)[0]==401
    get("/dashboard")
    body=get("/motivation")
    assert "Career Rank" in body and "Achievement Gallery" in body and "Activity Heatmap" in body
    if phase=="start":
        token=field(get("/"),"csrf")
        assert request("/motivation/campaign",{"csrf":"invalid","action":"CREATE_PRESET","preset":42,"minutes":60})[0]==403
        start("/motivation/campaign",{"csrf":token,"action":"CREATE_PRESET","preset":42,"minutes":60},"/motivation")
        path=start("/adaptive",{"csrf":token,"size":10},"/attempt/")
        keys=displayed(path.rsplit("/",1)[1])
        assert len(keys)==10
        for i,choice in enumerate(keys):
            body=get(path+"?q="+str(i))
            assert "Explanation (English)</h3>" not in body
            data=dict(csrf=token,revision=field(body,"revision"),index=i,choice=choice,confidence="SURE")
            if i==len(keys)-1:data["review"]=1
            else:data["next"]=i+1
            start(path,data,"/attempt/")
        body=get(path+"?review=1")
        start(path,dict(csrf=token,revision=field(body,"revision"),submit_review=1,confirm=1),"/attempt/")
        assert "Result — 10/10" in get(path)
        body=get("/motivation")
        assert 'data-achievement="DAY_1" data-state="CURRENT"' in body
        snap=db_snapshot()
        assert snap["motivation_xp"] and snap["motivation_achievement_grant"] and snap["motivation_campaign_event"]
        STATE.write_text(json.dumps(snap))
    else:
        assert 'data-achievement="DAY_1" data-state="CURRENT"' in body and "ACTIVE" in body
        assert db_snapshot()==json.loads(STATE.read_text()),"Motivation data changed on restart/restore"
    print("MOTIVATION COMPOSE "+phase.upper()+" PASS")

if __name__=="__main__":main()
