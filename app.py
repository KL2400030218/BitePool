from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
import json, os
from engine import MENU, WINDOWS, HUBS, DEMO, optimize
ROOT=Path(__file__).resolve().parent/'static'
class Handler(BaseHTTPRequestHandler):
 def send(self,status,data,kind):
  self.send_response(status); self.send_header('Content-Type',kind); self.send_header('Content-Length',str(len(data))); self.send_header('Cache-Control','no-store'); self.end_headers(); self.wfile.write(data)
 def js(self,status,data): self.send(status,json.dumps(data,ensure_ascii=False).encode(),'application/json; charset=utf-8')
 def do_GET(self):
  if self.path=='/api/config': return self.js(200,dict(menu=MENU,windows=WINDOWS,hubs=HUBS,demo=DEMO))
  if self.path=='/health': return self.js(200,{'status':'ok','mode':'synthetic prototype'})
  files={'/':('index.html','text/html'),'/style.css':('style.css','text/css'),'/app.js':('app.js','application/javascript')}
  if self.path not in files: return self.js(404,{'error':'Not found'})
  name,kind=files[self.path]; self.send(200,(ROOT/name).read_bytes(),kind+'; charset=utf-8')
 def do_POST(self):
  if self.path!='/api/optimize': return self.js(404,{'error':'Not found'})
  try:
   size=int(self.headers.get('Content-Length','0'))
   if not 0<size<=100000: raise ValueError('Invalid request size')
   body=json.loads(self.rfile.read(size)); result=optimize(body['requests'],**body.get('settings',{})); self.js(200,result)
  except (ValueError,TypeError,KeyError) as e: self.js(400,{'error':str(e)})
if __name__=='__main__':
 port=int(os.environ.get('PORT','8000')); host=os.environ.get('HOST','127.0.0.1'); print(f'BitePool: http://{host}:{port}',flush=True); ThreadingHTTPServer((host,port),Handler).serve_forever()
