"""Local real HTTP navigation across independent Java and Spring stores."""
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
from navigation import navigation_html

class NavigationTests(unittest.TestCase):
    def test_nav_disabled_and_academy_links(self):
        self.assertNotIn('href="/spring"',navigation_html("java",False,False))
        self.assertIn('href="/academy"',navigation_html("java",False,True))

    def test_personal_navigation_and_resume(self):
        items,_=load_bank()
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);ready=queue.Queue()
            def serve():
                store=Store(root/"java.sqlite3")
                try:
                    server=make_server(store,practice_forms(items),0,items,spring_db=root/"spring.sqlite3")
                    ready.put(server)
                    try:server.serve_forever(poll_interval=.05)
                    finally:server.server_close()
                finally:store.close()
            thread=threading.Thread(target=serve,daemon=True);thread.start()
            server=ready.get(timeout=30)
            def request(method,path,data=None):
                conn=http.client.HTTPConnection("127.0.0.1",server.server_port,timeout=20)
                try:
                    conn.request(method,path,body=urlencode(data,doseq=True) if data is not None else None,headers={"Content-Type":"application/x-www-form-urlencoded"} if data is not None else {})
                    r=conn.getresponse()
                    return r.status,dict(r.getheaders()),r.read().decode("utf-8")
                finally:conn.close()
            def token(body):return re.search(r'name="csrf" value="([^"]+)"',body)[1]
            try:
                status,_,java=request("GET","/")
                self.assertEqual(status,200)
                self.assertIn('href="/spring"',java);self.assertIn('href="/catalog"',java)
                self.assertFalse((root/"spring.sqlite3").exists())
                java_token=token(java)
                status,headers,_=request("POST","/start",{"csrf":java_token,"form":1})
                self.assertEqual(status,303);java_attempt=headers["Location"]
                status,_,catalog=request("GET","/catalog")
                self.assertEqual(status,200)
                for name in ("OCP Java SE 25","Spring Professional","Kubernetes","Oracle Database","413","600","14"):self.assertIn(name,catalog)
                status,_,spring=request("GET","/spring")
                self.assertEqual(status,200);self.assertIn('href="/spring/library"',spring)
                self.assertIn('href="/spring/library/assets/labs"',spring)
                self.assertIn('href="/spring" aria-current="page"',spring)
                spring_token=token(spring)
                self.assertNotEqual(java_token,spring_token)
                self.assertEqual(request("POST","/spring/start",{"csrf":java_token})[0],403)
                status,headers,_=request("POST","/spring/start",{"csrf":spring_token})
                self.assertEqual(status,303);spring_attempt=headers["Location"]
                status,_,active=request("GET",spring_attempt)
                self.assertEqual(status,200)
                self.assertNotIn('class="review-option ',active)
                self.assertNotIn('data-correct="true"',active)
                self.assertEqual(request("GET","/spring/library")[0],200)
                self.assertEqual(request("GET","/spring/library/assets/labs")[0],200)
                self.assertEqual(request("GET","/spring/no-such-route")[0],404)
                self.assertEqual(request("GET",java_attempt)[0],200)
                self.assertEqual(request("POST","/start",{"csrf":java_token,"form":1})[1]["Location"],java_attempt)
                self.assertEqual(request("POST","/spring/start",{"csrf":spring_token})[1]["Location"],spring_attempt)
                self.assertTrue((root/"spring.sqlite3").exists())
                from catalog import spring_seed
                seed=spring_seed()
                submitted={"csrf":spring_token,"revision":0}
                submitted.update({"q"+str(i):list(q["correct"]) if i%2==0 else [next(k for k in range(len(q["options"]["en"])) if k not in q["correct"])] for i,q in enumerate(seed)})
                self.assertEqual(active.count('type="checkbox" name="q'),sum(len(q["options"]["en"]) for q in seed if len(q["correct"])>1))
                self.assertEqual(request("POST",spring_attempt,submitted)[0],303)
                status,_,review=request("GET",spring_attempt)
                self.assertEqual(status,200)
                self.assertIn(f"Result: {(len(seed)+1)//2}/{len(seed)}",review)
                self.assertEqual(review.count('data-state="correct-selected"'),sum(len(q["correct"]) for i,q in enumerate(seed) if i%2==0))
                self.assertEqual(review.count('data-state="wrong-selected"'),len(seed)//2)
                self.assertEqual(review.count('data-state="correct-missed"'),sum(len(q["correct"]) for i,q in enumerate(seed) if i%2==1))
            finally:
                server.shutdown();thread.join(timeout=10)
                self.assertFalse(thread.is_alive())
