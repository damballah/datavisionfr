# Petit serveur local pour tester DataVision France : comme « python -m http.server », mais sans cache,
# pour que chaque modification (styles, scripts) soit prise en compte immédiatement au rechargement.
import http.server, socketserver, os, sys
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
os.chdir(os.path.dirname(os.path.abspath(__file__)))
class H(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, '.js': 'text/javascript', '.mjs': 'text/javascript', '.wasm': 'application/wasm'}
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()
socketserver.TCPServer.allow_reuse_address = True
with socketserver.ThreadingTCPServer(('', PORT), H) as s:
    print(f'DataVision France : http://localhost:{PORT}  (Ctrl+C pour arreter)')
    s.serve_forever()
