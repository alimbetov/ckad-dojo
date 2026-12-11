"""Disposable unified private Compose qualification."""
import argparse
import base64
import json
import os
from pathlib import Path
import re
import urllib.error
import urllib.parse
import urllib.request

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):return None

OPENER=urllib.request.build_opener(NoRedirect())
BASE="http://127.0.0.1:8080"
STATE=Path(".smoke-attempts.json")
def request(path,data=None,auth=True,password=None):
    headers={}
    if auth:
        credentials="dojo:"+(password if password is not None else os.environ["DOJO_SMOKE_PASSWORD"])
        headers["Authorization"]="Basic "+base64.b64encode(credentials.encode()).decode()
    req=urllib.request.Request(BASE+path,headers=headers,data=urllib.parse.urlencode(data,doseq=True).encode() if data is not None else None)
    try:res=OPENER.open(req,timeout=60)
    except urllib.error.HTTPError as exc:res=exc
    with res:return res.status,res.headers,res.read().decode()

def field(body,name):
    return re.search(r'name="'+re.escape(name)+r'" value="([^"]+)"',body).group(1)
def get(path):
    status,_,body=request(path);assert status==200,(path,status);return body
def start(path,data,prefix):
    status,headers,_=request(path,data);assert status==303,(path,status)
    result=headers["Location"];assert result.startswith(prefix);return result

def main():
    p=argparse.ArgumentParser();p.add_argument("phase",choices=("start","resume"));args=p.parse_args()
    for path in ("/","/dashboard","/spring","/spring/exam","/analytics"):
        assert request(path,auth=False)[0]==401
    assert request("/spring/exam",password="invalid")[0]==401
    dashboard=get("/dashboard")
    assert 'data-track="java"' in dashboard and 'data-track="spring"' in dashboard
    assert "Combined answered:" in dashboard
    assert "NO-GO" in get("/analytics")
    if args.phase=="start":
        java=field(get("/"),"csrf")
        spring=field(get("/spring"),"csrf")
        assert java!=spring
        assert request("/spring/exam/start",{"csrf":java})[0]==403
        assert request("/start",{"csrf":spring,"form":1})[0]==403
        assert request("/spring/exam/start",{"csrf":spring},auth=False)[0]==401
        j=start("/start",{"csrf":java,"form":1},"/attempt/")
        s=start("/spring/start",{"csrf":spring,"size":10,"module":"S01"},"/spring/attempt/")
        t=start("/spring/exam/start",{"csrf":spring},"/spring/exam/attempt/")
        body=get(t)
        assert "Spring — Question 1/60" in body and "Explanation (English)" not in body
        start(t,{"csrf":spring,"revision":field(body,"revision"),"index":0,"choice":"A","flag":1,"next":1},"/spring/exam/attempt/")
        assert "Spring — Question 2/60" in get(t)
        STATE.write_text(json.dumps([j,s,t]))
    else:
        j,s,t=json.loads(STATE.read_text())
        assert "Question 1/50" in get(j)
        assert "10 ·" in get(s) or "1/10" in get(s)
        assert "Spring — Question 2/60" in get(t)
        assert request(t,auth=False)[0]==401
        assert "Spring Timed Exam History" in get("/analytics")
    print("UNIFIED PRIVATE COMPOSE "+args.phase.upper()+" PASS")

if __name__=="__main__":main()
