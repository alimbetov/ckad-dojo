"""Disposable personal deployment smoke: auth, CSRF, bilingual view and persistence."""
import argparse
import base64
import os
import re
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

BASE="http://127.0.0.1:8080"
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):return None
opener=urllib.request.build_opener(NoRedirect())
def request(path="/",data=None,auth=True,password=None):
    headers={}
    if auth:
        value="ocp:"+(password if password is not None else os.environ["OCP_SMOKE_PASSWORD"])
        headers["Authorization"]="Basic "+base64.b64encode(value.encode()).decode()
    r=urllib.request.Request(BASE+path,data=urllib.parse.urlencode(data).encode() if data is not None else None,headers=headers)
    try:response=opener.open(r,timeout=30)
    except urllib.error.HTTPError as exc:response=exc
    with response:return response.status,response.headers,response.read().decode()
def main():
    p=argparse.ArgumentParser();p.add_argument("phase",choices=("start","resume"));args=p.parse_args()
    assert request(auth=False)[0]==401
    assert request(password="invalid-password")[0]==401
    status,_,body=request();assert status==200 and "Full bank marathon" in body
    if args.phase=="start":
        assert request("/start",{"form":6},auth=False)[0]==401
        assert request("/start",{"form":6,"csrf":"invalid"})[0]==403
        csrf=re.search(r'name="csrf" value="([^"]+)"',body).group(1)
        status,headers,_=request("/start",{"form":6,"csrf":csrf})
        assert status==303
        path=headers["Location"]
        assert path.startswith("/attempt/")
        status,_,question=request(path)
        assert status==200 and 'id="learning-language"' in question and "Ошибка компиляции" in question
        assert "Explanation (English)" not in question
        Path(".smoke-attempt").write_text(path)
    else:
        path=Path(".smoke-attempt").read_text()
        status,_,question=request(path)
        assert status==200 and 'id="learning-language"' in question
        assert "Question 1/50" in question
        assert request(path,auth=False)[0]==401
    print("PERSONAL WEB "+args.phase.upper()+" PASS")
if __name__=="__main__":main()
