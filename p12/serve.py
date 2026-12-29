"""Loopback only. Serve this one page and accept explicit result deposits."""
import os,json,re
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from registry import ROOT,DEFAULT,register

class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args):pass
    def reply(self,status,data=b'',mime='text/plain'):
        self.send_response(status)
        self.send_header('Cache-Control','no-store')
        self.send_header('X-Frame-Options','DENY')
        self.send_header('Content-Type',mime)
        self.send_header('Content-Length',str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    def do_GET(self):
        if self.path!='/':return self.reply(404)
        page=(ROOT/'index.html').read_bytes().replace(b"connect-src 'none'",b"connect-src 'self'").replace(b'const registry=false',b'const registry=true')
        self.reply(200,page,'text/html; charset=utf-8')
    def do_POST(self):
        if self.path!='/results':return self.reply(404)
        port=self.server.server_port
        origins={f'http://127.0.0.1:{port}',f'http://localhost:{port}'}
        name=os.getenv('CODESPACE_NAME','')
        domain=os.getenv('GITHUB_CODESPACES_PORT_FORWARDING_DOMAIN','app.github.dev')
        if re.fullmatch('[a-z0-9-]+',name) and re.fullmatch('[a-z0-9.-]+',domain):
            origins.add(f'https://{name}-{port}.{domain}')
        if self.headers.get('Origin') not in origins or self.headers.get('Content-Type')!='application/json':
            return self.reply(403)
        try:
            n=int(self.headers.get('Content-Length','0'))
            if not 0<n<=16000:return self.reply(413)
            d=json.loads(self.rfile.read(n))
            ok=register(d,self.server.store)
        except (ValueError,RecursionError):return self.reply(400)
        self.reply(201 if ok else 200,b'stored')
def make(port=8120,store=DEFAULT):
    httpd=ThreadingHTTPServer(('127.0.0.1',port),Handler)
    httpd.store=store
    return httpd
if __name__=='__main__':
    os.umask(0o077)
    print('Open http://127.0.0.1:8120/ or the private forwarded port.',flush=True)
    make().serve_forever()
