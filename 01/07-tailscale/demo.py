from http.server import BaseHTTPRequestHandler, HTTPServer
PAGE = '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Inside PC Lab</title>\n<style>*{box-sizing:border-box}body{margin:0;background:#081929;color:white;font:clamp(16px,2.4vw,36px) \'Segoe UI\',sans-serif;display:grid;place-items:center;min-height:100vh}main{width:88%;padding:5%;border-left:6px solid #45ebbf;background:linear-gradient(112deg,#12314a,#0d253e)}h1{font-size:2em;margin:.4em 0}b{color:#56f6c3;letter-spacing:.1em}button{background:#b4ff55;color:#0b1528;border:none;padding:.55em 1em;font:inherit;border-radius:.5em;cursor:pointer}p{color:#c3d6e8}</style>\n<main><b>INSIDE PC LAB &nbsp; / &nbsp; 07</b><h1>Tailscale · Hola / Hello</h1><p id="result">index.html &nbsp; · &nbsp; HTML + CSS</p><button onclick="document.getElementById(\'result\').textContent=location.protocol+\' // \'+location.port+\' · \'+new Date().toLocaleTimeString()">Ver conexión / Check connection</button></main>'
class Demo(BaseHTTPRequestHandler):
    def log_message(self,*args): pass
    def do_GET(self):
        if self.path not in ('/', '/index.html'):
            self.send_error(404)
            return
        data = PAGE.encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type','text/html; charset=utf-8')
        self.send_header('Cache-Control','no-store')
        self.send_header('Content-Length',str(len(data)))
        self.end_headers()
        self.wfile.write(data)
if __name__=='__main__':
    with HTTPServer(('127.0.0.1',19081),Demo) as server:
        print('http://127.0.0.1:19081  /  Ctrl+C')
        try: server.serve_forever()
        except KeyboardInterrupt: pass
