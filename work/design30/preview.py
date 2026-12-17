from http.server import HTTPServer,BaseHTTPRequestHandler
from pathlib import Path
class Local(BaseHTTPRequestHandler):
 def do_GET(self):
  if self.path!='/Doppler-v24-3D.html':return self.send_error(404)
  current=Path('work/design30/current')
  root='outputs' if current.exists() else 'work/design30'
  data=Path(root,'Doppler-v24-3D.html').read_bytes()
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Cache-Control','no-store');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data)
s=HTTPServer(('127.0.0.1',54387),Local)
s.timeout=1
while not Path('work/design30/stop').exists():s.handle_request()
