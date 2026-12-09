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
from bank import load_bank,practice_forms
from engine import Store

class HttpTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.items,_=load_bank();cls.forms=practice_forms(cls.items)
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();ready=queue.Queue()
        def run():
            s=Store(Path(self.tmp.name)/"db.sqlite")
            server=make_server(s,self.forms,0,self.items)
            ready.put(server)
            try:server.serve_forever(poll_interval=.05)
            finally:server.server_close();s.close()
        self.thread=threading.Thread(target=run,daemon=True);self.thread.start()
        self.server=ready.get(timeout=10);self.port=self.server.server_port
    def tearDown(self):
        self.server.shutdown();self.thread.join(timeout=5);self.tmp.cleanup()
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
    def test_host_and_csrf(self):
        self.assertEqual(self.request("GET","/",host="example.com")[0],403)
        self.assertEqual(self.request("POST","/adaptive",{"csrf":"wrong","size":10})[0],403)
        self.assertEqual(self.request("POST","/adaptive",{"csrf":self.token(),"size":99})[0],400)
if __name__=="__main__":unittest.main()
