import json, tempfile, threading, unittest, urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path
from miranda_builders.core import Store, AGENTS, TEMPLATES
from miranda_builders.webapp import make_handler

class CoreTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.store=Store(Path(self.tmp.name)/"data.json")
    def tearDown(self): self.tmp.cleanup()
    def test_seed_demo_labeled(self):
        self.assertTrue(self.store.data["projects"][0]["demo"])
        self.assertEqual(len(self.store.data["tasks"]),10)
    def test_create_project_prd_sprint(self):
        p=self.store.create_project("Loja X","Vender setup sem bagunça","Gamers","store")
        self.assertIn("outcome",p["prd"]); self.assertEqual(len([t for t in self.store.data["tasks"] if t["project_id"]==p["id"]]),10)
    def test_templates_agents(self): self.assertGreaterEqual(len(TEMPLATES),5); self.assertEqual(len(AGENTS),5)
    def test_task_flow_metrics(self):
        t=self.store.data["tasks"][0]; self.store.set_task_status(t["id"],"done")
        self.assertEqual(self.store.metrics()["done"],1)
    def test_invalid_status(self):
        with self.assertRaises(ValueError): self.store.set_task_status("x","nope")
    def test_add_task_validation(self):
        p=self.store.data["projects"][0]
        with self.assertRaises(ValueError): self.store.add_task(p["id"],"x","hacker")
    def test_export_prompt_pack(self):
        p=self.store.data["projects"][0]; md=self.store.export_markdown(p["id"])
        self.assertIn("Pacote de contexto",md); self.assertIn("Mirandadeveloper",md)
    def test_persistence(self):
        p=self.store.create_project("A","Dor real"); again=Store(self.store.path)
        self.assertTrue(any(x["id"]==p["id"] for x in again.data["projects"]))
    def test_logs(self): self.assertTrue(self.store.data["logs"])
    def test_delete(self):
        p=self.store.create_project("A","Dor"); self.store.delete_project(p["id"])
        self.assertFalse(any(t["project_id"]==p["id"] for t in self.store.data["tasks"]))

class ApiTests(unittest.TestCase):
    def test_api_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            store=Store(Path(d)/"data.json")
            srv=ThreadingHTTPServer(("127.0.0.1",0),make_handler(store))
            th=threading.Thread(target=srv.serve_forever,daemon=True); th.start()
            base=f"http://127.0.0.1:{srv.server_port}"
            try:
                status=json.load(urllib.request.urlopen(base+"/api/status"))
                self.assertFalse(status["external_ai_calls"])
                req=urllib.request.Request(base+"/api/projects",data=json.dumps({"name":"Novo","idea":"Resolver dor","template":"agent"}).encode(),headers={"Content-Type":"application/json"})
                created=json.load(urllib.request.urlopen(req)); self.assertEqual(created["name"],"Novo")
                state=json.load(urllib.request.urlopen(base+"/api/state")); self.assertGreaterEqual(state["metrics"]["projects"],2)
                html=urllib.request.urlopen(base+"/").read().decode(); self.assertIn("Miranda",html)
            finally: srv.shutdown()
if __name__=="__main__": unittest.main()
