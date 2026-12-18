
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import demo, plan
from .web import PAGE
PORT=20740
def make_server(port=PORT):
    class H(BaseHTTPRequestHandler):
        def log_message(self,*a): pass
        def send_json(self,obj,code=200):
            b=json.dumps(obj).encode(); self.send_response(code)
            self.send_header("Content-Type","application/json"); self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b)
        def do_GET(self):
            if self.path=="/api/health": self.send_json({"ok":True,"agente":"ara2074","porta":20740})
            elif self.path=="/api/demo": self.send_json(demo())
            elif self.path in ("/","/index.html"):
                b=PAGE.encode(); self.send_response(200); self.send_header("Content-Type","text/html; charset=utf-8")
                self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b)
            else: self.send_json({"error":"not found"},404)
        def do_POST(self):
            if self.path!="/api/plan": return self.send_json({"error":"not found"},404)
            try:
                data=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))) or b"{}")
                self.send_json(plan(data))
            except Exception as e: self.send_json({"error":str(e)},400)
    return ThreadingHTTPServer(("127.0.0.1",port),H)
def serve(port=PORT):
    print(f"ARA 2074 at http://127.0.0.1:{port}"); make_server(port).serve_forever()
