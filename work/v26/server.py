from http.server import HTTPServer,BaseHTTPRequestHandler
from pathlib import Path
class Page(BaseHTTPRequestHandler):
 def do_GET(self):
  if self.path!='/Doppler-v24-3D.html':return self.send_error(404)
  x=Path('outputs/Doppler-v24-3D.html').read_bytes()
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Cache-Control','no-store');self.send_header('Content-Length',str(len(x)));self.end_headers();self.wfile.write(x)
s=HTTPServer(('127.0.0.1',0),Page)
print('http://127.0.0.1:%d/Doppler-v24-3D.html'%s.server_port,flush=True)
s.timeout=1
while not Path('work/v26/stopserver').exists():s.handle_request()
