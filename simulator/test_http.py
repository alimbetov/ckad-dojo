"""HTTP integration tests: real loopback requests and persistent attempt flow."""
import http.client
import queue
import re
import tempfile
import threading
import unittest
from pathlib import Path
from urllib.parse import urlencode
from app import make_server
from bank import load_bank,practice_forms,full_bank_forms
from engine import Store
from contextlib import contextmanager

@contextmanager
def StoreReader(path):
    store=Store(path,lambda:1000)
    try:yield store
    finally:store.close()

class HttpTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.items,_=load_bank();cls.forms=practice_forms(cls.items)
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.now=1000
        self.start_server()
    def start_server(self):
        ready=queue.Queue()
        def run():
            s=Store(Path(self.tmp.name)/"db.sqlite",lambda:self.now)
            server=make_server(s,self.forms,0,self.items,motivation_enabled=getattr(self,'motivation_enabled',False))
            ready.put(server)
            try:server.serve_forever(poll_interval=.05)
            finally:server.server_close();s.close()
        self.thread=threading.Thread(target=run,daemon=True);self.thread.start()
        self.server=ready.get(timeout=10);self.port=self.server.server_port
    def stop_server(self):
        self.server.shutdown();self.thread.join(timeout=5)
        self.assertFalse(self.thread.is_alive())
    def tearDown(self):
        self.stop_server();self.tmp.cleanup()
    def request(self,method,path,data=None,host=None):
        conn=http.client.HTTPConnection("127.0.0.1",self.port,timeout=10)
        headers={}
        if host:headers["Host"]=host
        if data is not None:
            data=urlencode(data,doseq=True);headers["Content-Type"]="application/x-www-form-urlencoded"
        try:
            conn.request(method,path,body=data,headers=headers);r=conn.getresponse()
            return r.status,dict(r.getheaders()),r.read().decode("utf-8")
        finally:conn.close()
    def token(self):
        status,h,body=self.request("GET","/")
        self.assertEqual(status,200);self.assertIn("Adaptive 10 questions",body)
        return re.search(r'name="csrf" value="([^"]+)"',body)[1]
    @staticmethod
    def revision(body):
        return int(re.search(r'name="revision" value="(\d+)"',body)[1])
    def displayed(self,path,index,keys):
        from answer_permutation import display_choices,FIELD
        with StoreReader(Path(self.tmp.name)/'db.sqlite') as read:
            q=read.get(path.split('?')[0].rsplit('/',1)[-1])['questions'][index]
        self.assertIn(FIELD,q)
        return display_choices(q,keys)
    def test_motivation_error_revenge_http(self):
        self.assertEqual(self.request("GET","/motivation/errors")[0],404)
        self.stop_server();self.motivation_enabled=True;self.start_server()
        status,headers,body=self.request("GET","/motivation/errors")
        self.assertEqual(status,200);self.assertIn("Error Revenge",body)
        self.assertIn("Comparable Personal Records",body)
        self.assertEqual(headers["Cache-Control"],"no-store")
        token=self.token();path="/motivation/errors/start"
        self.assertEqual(self.request("POST",path,{"csrf":"invalid","size":10})[0],403)
        self.assertEqual(self.request("POST",path,{"csrf":token,"size":10},host="bad.invalid")[0],403)
        self.assertEqual(self.request("POST",path,{"csrf":token,"size":10})[0],400)
        self.now+=1
        status,h,_=self.request("POST","/adaptive",{"csrf":token,"size":10})
        self.assertEqual(status,303);attempt=h["Location"]
        with StoreReader(Path(self.tmp.name)/"db.sqlite") as read:
            q=read.get(attempt.rsplit("/",1)[-1])["questions"][0]
        wrong=next(k for k in q["options"] if k not in q["correct"])
        body=self.request("GET",attempt)[2]
        self.assertEqual(self.request("POST",attempt,{"csrf":token,"revision":self.revision(body),"index":0,
            "choice":self.displayed(attempt,0,[wrong]),"confidence":"SURE","review":1})[0],303)
        body=self.request("GET",attempt+"?review=1")[2];self.now+=1
        self.assertEqual(self.request("POST",attempt,{"csrf":token,"revision":self.revision(body),"submit_review":1,"confirm":1})[0],303)
        self.assertIn('data-error-item="'+q["id"]+'"',self.request("GET","/motivation/errors")[2])
        self.assertEqual(self.request("POST",path,{"csrf":token,"size":10})[0],400)
        self.now+=86401
        status,h,_=self.request("POST",path,{"csrf":token,"size":10})
        self.assertEqual(status,303);remediation=h["Location"]
        with StoreReader(Path(self.tmp.name)/"db.sqlite") as read:
            snapshot=read.get(remediation.rsplit("/",1)[-1])
            self.assertEqual([x["id"] for x in snapshot["questions"]],[q["id"]])
            self.assertEqual(snapshot["generation"]["purpose"],"ERROR_REVENGE")
        self.assertEqual(self.request("POST",path,{"csrf":token,"size":10})[1]["Location"],remediation)
    def test_motivation_boss_http(self):
        self.assertEqual(self.request("GET","/motivation/boss")[0],404)
        self.stop_server();self.motivation_enabled=True;self.start_server()
        token=self.token();path="/motivation/boss/start"
        data=dict(csrf=token,boss="GENERICS",size=10)
        self.assertEqual(self.request("POST",path,{**data,"csrf":"invalid"})[0],403)
        self.assertEqual(self.request("POST",path,data,host="bad.invalid")[0],403)
        self.assertEqual(self.request("POST",path,{**data,"boss":"BAD"})[0],400)
        status,headers,_=self.request("POST",path,data)
        self.assertEqual(status,303);attempt=headers["Location"]
        self.assertEqual(self.request("POST",path,data)[1]["Location"],attempt)
        body=self.request("GET",attempt)[2]
        self.assertNotIn("Explanation (English)</h3>",body)
        self.assertNotIn("Victory / Победа",body)
        self.assertIn("Resume existing practice",self.request("GET","/motivation/boss")[2])
        self.stop_server();self.start_server();token=self.token()
        self.assertEqual(self.request("POST",path,{**data,"csrf":token})[1]["Location"],attempt)
    def test_motivation_galaxy_drilldown_http(self):
        status,_,body=self.request("GET","/galaxy")
        self.assertEqual(status,200);self.assertNotIn("data-galaxy-ring=",body)
        self.stop_server();self.motivation_enabled=True;self.start_server()
        status,headers,body=self.request("GET","/galaxy?module=J05")
        self.assertEqual(status,200);self.assertEqual(headers["Cache-Control"],"no-store")
        self.assertEqual(body.count("data-galaxy-ring="),12)
        self.assertIn("data-galaxy-topic=",body)
        self.assertIn("/zones?module=J05",body)
        self.assertEqual(self.request("GET","/galaxy?module=INVALID")[0],400)
        self.assertEqual(self.request("GET","/galaxy?module=J01&module=J05")[0],400)
        self.assertEqual(self.request("GET","/galaxy",host="bad.invalid")[0],403)
    def test_motivation_achievement_gallery_http(self):
        self.stop_server();self.motivation_enabled=True;self.start_server()
        status,headers,body=self.request("GET","/motivation")
        self.assertEqual(status,200);self.assertIn("Java Explorer",body)
        self.assertEqual(body.count("data-achievement="),17)
        self.assertEqual(headers["Cache-Control"],"no-store")
        token=self.token()
        self.assertEqual(self.request("POST","/motivation/achievement",{"csrf":token,"code":"DAY_30"})[0],400)
        self.assertEqual(self.request("GET","/motivation",host="bad.invalid")[0],403)
    def test_motivation_campaign_http_lifecycle(self):
        self.stop_server();self.motivation_enabled=True;self.start_server()
        token=self.token();path="/motivation/campaign"
        data={"csrf":token,"action":"CREATE_PRESET","preset":42,"minutes":60}
        self.assertEqual(self.request("POST",path,{**data,"csrf":"invalid"})[0],403)
        self.assertEqual(self.request("POST",path,data,host="bad.invalid")[0],403)
        self.assertEqual(self.request("POST",path,data)[0],303)
        self.assertEqual(self.request("POST",path,data)[0],400)
        body=self.request("GET","/motivation")[2]
        self.assertIn("Certification Campaign",body);self.assertIn("42 календарных дней",body)
        pause={"csrf":token,"action":"PAUSE","cid":1,"version":1}
        self.assertEqual(self.request("POST",path,pause)[0],303)
        self.assertEqual(self.request("POST",path,pause)[0],400)
        self.stop_server();self.start_server();token=self.token()
        self.assertIn("PAUSED",self.request("GET","/motivation")[2])
        self.assertEqual(self.request("POST",path,{"csrf":token,"action":"RESUME","cid":1,"version":2})[0],303)
        self.assertIn("ACTIVE",self.request("GET","/motivation")[2])
    def test_motivation_rest_http_security_and_persistence(self):
        from datetime import timedelta
        from zoneinfo import ZoneInfo
        from motivation_missions import local_date,midnight
        zone=ZoneInfo("Asia/Almaty")
        self.assertEqual(self.request("GET","/motivation")[0],404)
        self.stop_server();self.motivation_enabled=True;self.start_server()
        token=self.token()
        day=local_date(self.now,zone);future=(day+timedelta(days=1)).isoformat()
        status,_,body=self.request("GET","/motivation")
        self.assertEqual(status,200);self.assertIn("Training Streak",body)
        self.assertIn("Activity Heatmap",body)
        self.assertEqual(self.request("POST","/motivation/rest",{"csrf":"invalid","day":future,"action":"plan"})[0],403)
        self.assertEqual(self.request("POST","/motivation/rest",{"csrf":token,"day":day.isoformat(),"action":"plan"})[0],400)
        self.assertEqual(self.request("POST","/motivation/rest",{"csrf":token,"day":future,"action":"plan"},host="bad.invalid")[0],403)
        self.assertEqual(self.request("POST","/motivation/rest",{"csrf":token,"day":future,"action":"plan"})[0],303)
        self.assertIn(future+" · Cancel",self.request("GET","/motivation")[2])
        self.stop_server();self.start_server();token=self.token()
        self.assertIn(future+" · Cancel",self.request("GET","/motivation")[2])
        self.now=midnight(day+timedelta(days=1),zone)+60
        self.assertIn("Запланированный отдых",self.request("GET","/motivation")[2])
        self.assertEqual(self.request("POST","/motivation/rest",{"csrf":token,"day":future,"action":"cancel"})[0],400)
    def test_motivation_navigation_discoverability(self):
        body=self.request("GET","/")[2]
        self.assertIn('id="motivation-disabled"',body)
        self.assertNotIn('id="motivation-command-center"',body)
        self.stop_server();self.motivation_enabled=True;self.start_server()
        for path in ("/","/dashboard"):
            body=self.request("GET",path)[2]
            self.assertIn('id="motivation-command-center"',body)
            self.assertIn('id="motivation-global-header"',body)
            self.assertIn("Knowledge XP",body)
            self.assertIn('data-visual-version="r12"',body)
            self.assertIn('data-tile="BOSS"',body)
            self.assertIn('data-kpi="XP"',body)
            self.assertIn("Вопросов отвечено",body)
            self.assertIn("Предварительный план",body)
            self.assertIn('href="/motivation/boss"',body)
            self.assertIn('href="/motivation/errors"',body)
            self.assertNotIn('id="motivation-result"',body)
        self.assertEqual(self.request("GET","/health")[0],200)
        with StoreReader(Path(self.tmp.name)/"db.sqlite") as read:
            self.assertEqual(read.db.execute("SELECT COUNT(*) FROM motivation_mission_day").fetchone()[0],0)
        body=self.request("GET","/study")[2]
        self.assertIn('id="motivation-command-center"',body)
        with StoreReader(Path(self.tmp.name)/"db.sqlite") as read:
            self.assertEqual(read.db.execute("SELECT COUNT(*) FROM motivation_mission_day").fetchone()[0],1)
        self.assertIn("Java Explorer",body)
        body=self.request("GET","/motivation")[2]
        self.assertIn('id="daily-missions"',body)
        self.assertEqual(body.count('class="mot-medal"'),17)
        self.assertEqual(len(set(re.findall(r'data-emblem="([^"]+)"',body))),17)
        arena=self.request("GET","/motivation/boss")[2]
        self.assertEqual(len(set(re.findall(r'data-emblem="([^"]+)"',arena))),4)
        for path in ("/galaxy","/motivation/errors","/learning"):
            self.assertIn('id="motivation-global-header"',self.request("GET",path)[2])
    def test_motivation_opt_in_and_finalized_progress(self):
        self.assertEqual(self.request("GET","/motivation")[0],404)
        self.stop_server();self.motivation_enabled=True;self.start_server()
        status,headers,body=self.request("GET","/motivation")
        self.assertEqual(status,200);self.assertIn("Daily Missions",body);self.assertIn("Weekly Goals",body)
        self.assertIn("0/10",body);self.assertEqual(headers["Cache-Control"],"no-store")
        self.assertEqual(self.request("GET","/motivation",host="bad.invalid")[0],403)
        token=self.token()
        self.assertEqual(self.request("POST","/motivation",{"csrf":token,"xp":999999})[0],400)
        self.now+=1
        status,headers,_=self.request("POST","/adaptive",{"csrf":token,"size":10})
        self.assertEqual(status,303);path=headers["Location"]
        with StoreReader(Path(self.tmp.name)/"db.sqlite") as read:
            q=read.get(path.rsplit("/",1)[-1])["questions"][0]
        _,_,body=self.request("GET",path)
        self.assertNotIn("Daily Missions",body)
        self.assertNotIn('id="motivation-command-center"',body)
        self.assertNotIn('id="motivation-result"',body)
        self.assertNotIn('id="motivation-global-header"',body)
        self.assertNotIn('href="/motivation"',body)
        self.assertNotIn("Explanation (English)</h3>",body)
        status,_,_=self.request("POST",path,{"csrf":token,"revision":self.revision(body),"index":0,
            "choice":self.displayed(path,0,q["correct"]),"confidence":"SURE","review":1})
        self.assertEqual(status,303)
        self.assertIn("0/10",self.request("GET","/motivation")[2])
        _,_,body=self.request("GET",path+"?review=1")
        self.now+=1
        self.assertEqual(self.request("POST",path,{"csrf":token,"revision":self.revision(body),"submit_review":1,"confirm":1})[0],303)
        result=self.request("GET",path)[2]
        self.assertIn("Result — 1/10",result)
        self.assertIn('id="motivation-result"',result)
        self.assertIn("XP за эту попытку",result)
        with StoreReader(Path(self.tmp.name)/"db.sqlite") as read:
            balance=read.db.execute("SELECT COALESCE(SUM(points),0) FROM motivation_xp").fetchone()[0]
        self.assertGreater(balance,0)
        with StoreReader(Path(self.tmp.name)/"db.sqlite") as read:
            positive,net=read.db.execute(
                "SELECT COALESCE(SUM(CASE WHEN points>0 THEN points ELSE 0 END),0), COALESCE(SUM(points),0) FROM motivation_xp WHERE attempt=?",
                (path.rsplit("/",1)[-1],)).fetchone()
        self.assertIn(f'data-reward-positive="{positive}" data-reward-net="{net}"',result)
        self.assertIn(f'<small>XP за эту попытку</small><strong>+{positive}</strong>',result)
        self.assertIn(f'<strong data-header-xp>{balance}</strong>',result)
        self.assertIn('id="motivation-result"',self.request("GET",path)[2])
        with StoreReader(Path(self.tmp.name)/"db.sqlite") as read:
            self.assertEqual(read.db.execute("SELECT COALESCE(SUM(points),0) FROM motivation_xp").fetchone()[0],balance)
        _,_,body=self.request("GET","/motivation")
        self.assertIn("1/10",body)
        self.assertNotIn("999999",body)
        self.stop_server();self.start_server()
        self.assertIn("1/10",self.request("GET","/motivation")[2])
    def test_adaptive_http_flow(self):
        token=self.token()
        status,h,_=self.request("POST","/adaptive",{"csrf":token,"size":10})
        self.assertEqual(status,303);path=h["Location"]
        status,h,body=self.request("GET",path)
        self.assertEqual(status,200);self.assertIn("Question 1/10",body)
        self.assertNotIn("Explanation (English)</h3>",body)
        self.assertEqual(h["Cache-Control"],"no-store")
        status,h,_=self.request("POST",path,{"csrf":token,"revision":self.revision(body),"index":0,"flag":1,"next":1})
        self.assertEqual(status,303);self.assertTrue(h["Location"].endswith("?q=1"))
        status,h,body=self.request("GET",h["Location"])
        self.assertIn("Question 2/10",body)
        status,h,_=self.request("POST",path,{"csrf":token,"revision":self.revision(body),"index":1,"review":1})
        self.assertEqual(status,303);self.assertTrue(h["Location"].endswith("?review=1"))
        status,h,body=self.request("GET",h["Location"])
        self.assertIn("Review before submission",body);self.assertNotIn("Explanation (English)</h3>",body)
        self.assertEqual(self.request("POST",path,{"csrf":token,"revision":self.revision(body),"submit_review":1})[0],400)
        status,h,_=self.request("POST",path,{"csrf":token,"revision":self.revision(body),"submit_review":1,"confirm":1})
        self.assertEqual(status,303)
        status,h,body=self.request("GET",path)
        self.assertIn("Result — 0/10",body);self.assertIn("Explanation (English)",body)
        qid=re.search(r'name="qid" value="([^"]+)"',body)[1]
        status,_,_=self.request("POST","/classify",{"csrf":token,"attempt":path.split("/")[-1],"qid":qid,"category":"LANGUAGE"})
        self.assertEqual(status,303)
        status,_,body=self.request("GET","/learning")
        self.assertIn("LANGUAGE: 1",body);self.assertIn("Topic accuracy",body)
    def test_full_exam_journey(self):
        token=self.token()
        forms=full_bank_forms(self.items)
        fi=next(i for i,f in enumerate(forms) if any(len(q["correct"])>1 for q in f))
        form=forms[fi];start={"csrf":token,"form":fi+6}
        status,h,_=self.request("POST","/start",start)
        self.assertEqual(status,303);path=h["Location"]
        self.assertEqual(self.request("POST","/start",start)[1]["Location"],path)
        multi=next(i for i,q in enumerate(form) if len(q["correct"])>1)
        status,h,body=self.request("GET",path+"?q="+str(multi))
        self.assertEqual(status,200);rev=self.revision(body)
        self.assertIn("Question "+str(multi+1)+"/50",body)
        self.assertNotIn("Correct:",body)
        partial={"csrf":token,"revision":rev,"index":multi,"choice":self.displayed(path,multi,form[multi]["correct"][:-1]),"flag":1,"confidence":"UNSURE","review":1}
        status,h,_=self.request("POST",path,partial)
        self.assertEqual(status,303)
        self.assertEqual(self.request("POST",path,partial)[0],409)
        review_url=h["Location"]
        status,_,body=self.request("GET",review_url+"&filter=partial")
        self.assertEqual(status,200);self.assertEqual(body.count('data-state="partial"'),1)
        self.assertNotIn("Correct:",body);self.assertNotIn("Explanation (English)</h3>",body)
        old_rev=self.revision(body)
        status,h,_=self.request("POST",path,{"csrf":token,"revision":old_rev,"review_goto":multi})
        self.assertEqual(status,303)
        self.assertEqual(self.request("POST",path,{"csrf":token,"revision":old_rev,"submit_review":1,"confirm":1})[0],409)
        self.stop_server();self.start_server();token=self.token()
        status,_,body=self.request("GET",path)
        self.assertEqual(status,200);self.assertIn("Question "+str(multi+1)+"/50",body)
        self.assertIn('name="flag" value="1" checked',body)
        self.assertEqual(self.request("GET",path+"?review=1&filter=invalid")[0],400)
        wrong={multi,*[i for i in range(50) if i!=multi][:4]}
        for i,q in enumerate(form):
            status,_,body=self.request("GET",path+"?q="+str(i))
            self.assertEqual(status,200);self.assertIn("Question "+str(i+1)+"/50",body)
            self.assertNotIn("Explanation (English)</h3>",body)
            payload={"csrf":token,"revision":self.revision(body),"index":i,"choice":self.displayed(path,i,q["correct"]) if i not in wrong else [],"confidence":"SURE"}
            if i==49:payload["review"]=1
            else:payload["next"]=i+1
            status,h,_=self.request("POST",path,payload)
            self.assertEqual(status,303)
        status,_,body=self.request("GET",h["Location"])
        self.assertIn("Complete: 45/50",body);self.assertIn("Unanswered: 5",body)
        rev=self.revision(body)
        self.assertEqual(self.request("POST",path,{"csrf":token,"revision":rev,"submit_review":1})[0],400)
        self.assertEqual(self.request("POST",path,{"csrf":token,"revision":rev,"submit_review":1,"confirm":1})[0],303)
        status,_,body=self.request("GET",path)
        self.assertEqual(status,200);self.assertIn("Result — 45/50 (90%)",body)
        self.assertIn("Explanation (English)",body);self.assertIn("Пояснение (Русский)",body)
        self.assertIn("NOT eligible",body)
        self.assertEqual(self.request("POST",path,{"csrf":token,"revision":rev,"index":0,"clear":1})[0],303)
        self.assertIn("Result — 45/50 (90%)",self.request("GET",path)[2])
        home=self.request("GET","/")[2]
        self.assertIn("Answered: 45/1000",home);self.assertIn("Correct at least once: 45/1000",home)
    def test_timeout_http_and_expired_write(self):
        token=self.token()
        _,h,_=self.request("POST","/start",{"csrf":token,"form":6});path=h["Location"]
        _,_,body=self.request("GET",path);rev=self.revision(body)
        self.now+=7200
        self.assertEqual(self.request("POST",path,{"csrf":token,"revision":rev,"index":0,"choice":["A"]})[0],303)
        status,_,body=self.request("GET",path)
        self.assertEqual(status,200);self.assertIn("Result — 0/50",body);self.assertIn("TIME_EXPIRED",body)
    def test_generated_http_and_signed_timing(self):
        token=self.token()
        self.assertEqual(self.request("POST","/generate",{"csrf":token,"mode":"module","size":10})[0],400)
        data={"csrf":token,"mode":"module","size":10,"modules":["J05"]}
        status,h,_=self.request("POST","/generate",data)
        self.assertEqual(status,303);path=h["Location"]
        self.assertEqual(self.request("POST","/generate",data)[1]["Location"],path)
        status,_,body=self.request("GET",path)
        self.assertIn("Module Exam",body);self.assertIn("J05",body)
        stamp=re.search(r'name="view_stamp" value="([^"]+)"',body)[1]
        rev=self.revision(body);self.now+=12
        payload={"csrf":token,"revision":rev,"index":0,"view_stamp":stamp,"review":1}
        self.assertEqual(self.request("POST",path,{**payload,"view_stamp":stamp+"x"})[0],400)
        status,h,_=self.request("POST",path,payload)
        self.assertEqual(status,303)
        _,_,body=self.request("GET",h["Location"])
        self.assertNotIn("Explanation (English)</h3>",body)
        self.assertEqual(self.request("POST",path,{"csrf":token,"revision":self.revision(body),"submit_review":1,"confirm":1})[0],303)
        _,_,body=self.request("GET",path)
        self.assertIn("Observed question time: 12.0s across 1/10",body)
        self.assertNotIn("68% reference",body)
        self.assertIn("Observed time by module",self.request("GET","/learning")[2])
    def test_canonical_permutation_generated_and_adaptive(self):
        token=self.token()
        for url,data in (("/start",{"form":1}),("/generate",{"mode":"module","size":10,"modules":["J05"]}),("/adaptive",{"size":10})):
            status,h,_=self.request("POST",url,{"csrf":token,**data})
            self.assertEqual(status,303);path=h["Location"]
            with StoreReader(Path(self.tmp.name)/"db.sqlite") as read:
                a=read.get(path.rsplit("/",1)[-1])
                self.assertTrue(all("display_to_canonical" in q for q in a["questions"]))
            q=a["questions"][0]
            _,_,body=self.request("GET",path)
            self.assertNotIn("Attempt letters",body)
            self.assertNotIn("display_to_canonical",body)
            shown=self.displayed(path,0,q["correct"])
            self.assertEqual(self.request("POST",path,{"csrf":token,"revision":self.revision(body),"index":0,"choice":shown,"confidence":"SURE","review":1})[0],303)
            _,_,body=self.request("GET",path+"?review=1")
            self.assertEqual(self.request("POST",path,{"csrf":token,"revision":self.revision(body),"submit_review":1,"confirm":1})[0],303)
            _,_,body=self.request("GET",path)
            self.assertIn("Result — 1/"+str(len(a["questions"])),body)
            self.assertIn("Attempt letters",body)
            with StoreReader(Path(self.tmp.name)/"db.sqlite") as read:
                self.assertEqual(set(read.get(a["id"])["answers"]["0"]),set(q["correct"]))
    def test_mastery_dashboard_http(self):
        token=self.token()
        status,_,body=self.request("GET","/mastery")
        self.assertEqual(status,200);self.assertIn("Attempted: 0/1000",body)
        self.assertIn("1000 questions · Page 1/20",body)
        self.assertEqual(self.request("GET","/mastery?module=J99")[0],400)
        self.assertEqual(self.request("GET","/mastery?state=MASTERED")[0],200)
        status,h,_=self.request("POST","/generate",{"csrf":token,"mode":"module","size":10,"modules":["J05"]})
        self.assertEqual(status,303);path=h["Location"]
        _,_,body=self.request("GET",path)
        self.assertEqual(self.request("POST",path,{"csrf":token,"revision":self.revision(body),"index":0,"review":1})[0],303)
        self.assertIn("Attempted: 0/1000",self.request("GET","/mastery")[2])
        _,_,body=self.request("GET",path+"?review=1")
        self.assertEqual(self.request("POST",path,{"csrf":token,"revision":self.revision(body),"submit_review":1,"confirm":1})[0],303)
        status,_,body=self.request("GET","/mastery?module=J05&state=ATTEMPTED")
        self.assertEqual(status,200);self.assertIn("Attempted: 10/1000",body)
        self.assertIn("10 questions · Page 1/1",body)
        self.assertIn("Unanswered: 10",body);self.assertNotIn("Explanation (English)</h3>",body)
    def test_paired_practice_http(self):
        from knowledge import load_pairs
        pair=load_pairs(self.items)["TRANSFER-J05-004"]
        token=self.token();data={"csrf":token,"pair":pair["id"]}
        status,_,body=self.request("GET","/knowledge")
        self.assertEqual(status,200);self.assertIn("749 published variants",body)
        self.assertIn("Study source",body);self.assertNotIn(pair["variant"]["ru"],body)
        self.assertEqual(self.request("POST","/transfer",data)[0],400)
        status,h,_=self.request("POST","/pair-source",data)
        self.assertEqual(status,303);source=h["Location"]
        self.assertEqual(self.request("POST","/pair-source",data)[1]["Location"],source)
        _,_,body=self.request("GET",source)
        self.assertEqual(self.request("POST",source,{"csrf":token,"revision":self.revision(body),"index":0,"choice":self.displayed(source,0,pair["source"]["correct"]),"confidence":"SURE","review":1})[0],303)
        _,_,body=self.request("GET",source+"?review=1")
        self.assertEqual(self.request("POST",source,{"csrf":token,"revision":self.revision(body),"submit_review":1,"confirm":1})[0],303)
        self.now+=1
        status,h,_=self.request("POST","/transfer",data)
        self.assertEqual(status,303);path=h["Location"]
        self.assertEqual(self.request("POST","/transfer",data)[1]["Location"],path)
        _,_,body=self.request("GET",path)
        self.assertIn("Paired Practice",body);self.assertNotIn("Explanation (English)</h3>",body)
        from answer_permutation import display_choices
        with StoreReader(Path(self.tmp.name)/"db.sqlite") as read:
            q=read.get(path.rsplit("/",1)[-1])["questions"][0]
        self.assertIn("display_to_canonical",q)
        shown=display_choices(q,q["correct"])
        self.assertEqual(self.request("POST",path,{"csrf":token,"revision":self.revision(body),"index":0,"choice":shown,"confidence":"SURE","review":1})[0],303)
        _,_,body=self.request("GET",path+"?review=1")
        self.assertEqual(self.request("POST",path,{"csrf":token,"revision":self.revision(body),"submit_review":1,"confirm":1})[0],303)
        _,_,body=self.request("GET",path)
        self.assertIn("Result — 1/1",body);self.assertIn("Published paired practice only",body)
        self.assertNotIn("68% reference",body)
        self.assertIn("First confident pair",self.request("GET","/knowledge")[2])
        self.assertIn("Attempted: 1/1000",self.request("GET","/mastery")[2])
    def test_daily_study_http(self):
        token=self.token()
        status,_,body=self.request("GET","/study")
        self.assertEqual(status,200);self.assertIn("Knowledge retention analytics",body)
        self.assertIn("Session budget: 30 min",body);self.assertIn("P4",body)
        self.assertIn("1000",body);self.assertNotIn("Explanation (English)</h3>",body)
        self.assertEqual(self.request("GET","/study?size=99")[0],400)
        status,h,_=self.request("POST","/adaptive",{"csrf":token,"size":10})
        self.assertEqual(status,303);path=h["Location"]
        self.assertEqual(self.request("POST","/adaptive",{"csrf":token,"size":10})[1]["Location"],path)
        self.assertIn("Active session: 10 questions",self.request("GET","/study")[2])
        _,_,body=self.request("GET",path)
        self.assertIn("Adaptive study plan — Question 1/10",body)
        self.assertEqual(self.request("POST",path,{"csrf":token,"revision":self.revision(body),"index":0,"review":1})[0],303)
        _,_,body=self.request("GET",path+"?review=1")
        self.assertEqual(self.request("POST",path,{"csrf":token,"revision":self.revision(body),"submit_review":1,"confirm":1})[0],303)
        _,_,body=self.request("GET","/study")
        self.assertIn("Next deferred review:",body);self.assertNotIn("Active session:",body)
        self.assertIn("Session budget: 30 min",body)
    def test_host_and_csrf(self):
        self.assertEqual(self.request("GET","/",host="example.com")[0],403)
        self.assertEqual(self.request("POST","/adaptive",{"csrf":"wrong","size":10})[0],403)
        self.assertEqual(self.request("POST","/adaptive",{"csrf":self.token(),"size":99})[0],400)
if __name__=="__main__":unittest.main()
