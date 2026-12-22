from http.server import HTTPServer,BaseHTTPRequestHandler
from pathlib import Path
import re
root=Path('work/bridge55')
class Local(BaseHTTPRequestHandler):
 def do_GET(self):
  if self.path!='/Doppler-v24-3D.html':return self.send_error(404)
  stage=(root/'stage').read_text().strip()
  src=(Path('outputs/Doppler-v24-3D.html') if stage=='final' else root/(stage+'.html')).read_text()
  src=src.replace('frame=driveFrame(tv)',"""if(tv!=null&&simObj?.geo?.over){
    const q=globalThis.qa55??={i:0,ms:[],speed:[],bad:0}
    const sample=[0,14.65,15.6,16.02][q.i]
    q.snap=null
    if(tv>=sample){q.snap=q.i++;tv=sample}
    }
    frame=driveFrame(tv)""")
  src=src.replace('r.render(scene,cam);g.drawImage(r.domElement,0,0,W,H)', 'r.render(scene,cam);g.drawImage(r.domElement,0,0,W,H)\n'+(root/'probe.js').read_text().replace('STAGE',stage))
  data=src.encode()
  self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Cache-Control','no-store');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data)
 def do_POST(self):
  n=int(self.headers.get('Content-Length',0))
  if self.headers.get('Origin')!='http://127.0.0.1:54455' or n>5000000 or not re.fullmatch('/(before|block|final)-(0|1|2|3)\.png|/(before|block|final)-perf.json',self.path):return self.send_error(400)
  (Path('outputs/bridge55')/self.path[1:]).write_bytes(self.rfile.read(n))
  self.send_response(204);self.end_headers()
s=HTTPServer(('127.0.0.1',54455),Local);s.timeout=1
while not (root/'stop').exists():s.handle_request()
