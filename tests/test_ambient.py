
import json, os, re, sys, threading, unittest, urllib.request
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from ambient_planner.core import demo, plan, sensor_risk, grafico_svg, demo_data
from ambient_planner.web import PAGE
from ambient_planner.server import make_server
ROOT=os.path.join(os.path.dirname(__file__),"..")
class Core(unittest.TestCase):
    def test_demo_shape(self):
        r=demo(); self.assertEqual(len(r["sensors"]),7); self.assertEqual(len(r["rooms"]),4)
    def test_refused_camera_highest(self):
        r=demo(); top=max(r["sensors"],key=lambda s:s["risk"]); self.assertEqual(top["name"],"Mic array")
    def test_consent_lowers_risk(self):
        base={"kind":"camera","retention_days":30,"local_only":True}
        self.assertLess(sensor_risk({**base,"consent":"granted"}),sensor_risk({**base,"consent":"refused"}))
    def test_cloud_raises_risk(self):
        base={"kind":"microphone","consent":"granted","retention_days":10}
        self.assertLess(sensor_risk({**base,"local_only":True}),sensor_risk({**base,"local_only":False}))
    def test_retention_raises_risk(self):
        base={"kind":"presence","consent":"granted","local_only":True}
        self.assertLess(sensor_risk({**base,"retention_days":0}),sensor_risk({**base,"retention_days":365}))
    def test_recommendations(self):
        codes=[x["code"] for x in demo()["recommendations"]]
        self.assertIn("remove_refused",codes); self.assertIn("ask_consent",codes); self.assertIn("keep_local",codes)
    def test_empty_rejected(self):
        with self.assertRaises(ValueError): plan({"sensors":[]})
    def test_all_clear(self):
        r=plan({"sensors":[{"name":"Light","room":"Hall","kind":"light","consent":"granted","retention_days":3,"local_only":True}]})
        self.assertEqual(r["recommendations"][0]["code"],"all_clear"); self.assertEqual(r["consent_coverage"],100.0)
    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(),grafico_svg()); self.assertIn("#f59e0b",grafico_svg())
    def test_example_matches_demo(self):
        data=json.load(open(os.path.join(ROOT,"exemplo","plano.json"),encoding="utf-8"))
        self.assertEqual(plan(data)["overall_risk"],demo()["overall_risk"])
class I18n(unittest.TestCase):
    def test_key_parity_and_selector(self):
        m=re.search(r'<script id="i18n"[^>]*>(.*?)</script>',PAGE,re.S); d=json.loads(m.group(1))
        self.assertEqual(set(d),{"en","pt","es"})
        self.assertEqual(set(d["en"]),set(d["pt"])); self.assertEqual(set(d["en"]),set(d["es"]))
        for l in ("en","pt","es"): self.assertIn(f'data-l="{l}"',PAGE)
        self.assertIn("localStorage",PAGE)
    def test_readmes_link(self):
        for f in ("README.md","README.pt-BR.md","README.es.md"):
            with open(os.path.join(ROOT,f),encoding="utf-8") as fh: txt=fh.read()
            for other in ("README.md","README.pt-BR.md","README.es.md"): self.assertIn(other,txt)
class Api(unittest.TestCase):
    def test_health_demo_post(self):
        srv=make_server(0); port=srv.server_address[1]
        th=threading.Thread(target=srv.serve_forever,daemon=True); th.start()
        try:
            h=json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health"))
            self.assertEqual(h,{"ok":True,"agente":"ara2074","porta":20740})
            d=json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo"))
            self.assertEqual(d["overall_risk"],demo()["overall_risk"])
            req=urllib.request.Request(f"http://127.0.0.1:{port}/api/plan",
              data=json.dumps(demo_data()).encode(),headers={"Content-Type":"application/json"})
            p=json.load(urllib.request.urlopen(req)); self.assertEqual(p["band"],demo()["band"])
        finally: srv.shutdown()
if __name__=="__main__": unittest.main()
