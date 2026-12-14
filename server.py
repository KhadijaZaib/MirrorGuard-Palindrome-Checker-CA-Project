"""Local web UI -> real CPU Sim command-line process. No palindrome fallback."""
import argparse, json, os, re, subprocess, time
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
ROOT = Path(__file__).resolve().parent
MACHINE = ROOT / 'processor' / 'Palindrome16_Interactive.cpu'
PROGRAM = ROOT / 'processor' / 'Web_Checker.a'
CONFIG = ROOT / 'config.json'

def read_config():
    return json.loads(CONFIG.read_text(encoding='utf-8-sig'))

def command(config):
    folder = Path(config['cpusim_folder']).expanduser().resolve()
    if not folder.is_dir():
        raise ValueError('CPU Sim folder not found. Edit config.json with the extracted CPU Sim folder path.')
    jars = sorted(folder.rglob('*.jar'))
    if not any('cpusim' in j.name.lower() for j in jars):
        raise ValueError('CPU Sim JAR not found. Select the folder containing CPUSim-4.0.11.jar.')
    java = config.get('java_exe', 'java')
    return [java, '-cp', os.pathsep.join(str(j) for j in jars), 'cpusim.Main', '-c', '-m', str(MACHINE), '-t', str(PROGRAM)], folder

def parse_result(output):
    matches = re.findall(r'Output:\s*([012])\s*(?=\r?\n|$)', output)
    if len(matches) != 1:
        raise ValueError('CPU Sim did not return exactly one valid RESULT. Check the console output below.')
    return int(matches[0])

def verify(frame):
    if not isinstance(frame, str) or not 1 <= len(frame) <= 63 or any(not 32 <= ord(c) <= 126 or c == '#' for c in frame):
        raise ValueError('Enter 1–63 printable ASCII characters without #.')
    cmd, folder = command(read_config())
    start = time.perf_counter()
    try:
        p = subprocess.run(cmd, cwd=folder, input=frame+'#\n', text=True, encoding='utf-8', errors='replace', capture_output=True, timeout=20)
    except subprocess.TimeoutExpired as e:
        raise RuntimeError('CPU Sim timed out. Check Java 8 and machine compatibility.') from e
    except OSError as e:
        raise RuntimeError('Could not start Java. Check java_exe in config.json: '+str(e)) from e
    output = p.stdout + ('\n'+p.stderr if p.stderr else '')
    try:
        if p.returncode != 0:
            raise ValueError('CPU Sim exited with an error.')
        result = parse_result(p.stdout)
    except ValueError as e:
        return {'ok': False, 'error': str(e), 'console': output[-12000:]}
    return {'ok': True, 'result': result, 'message': ['Symmetry verified','Data mismatch detected','Invalid input'][result], 'engine': 'Native CPU Sim CLI', 'console': output[-12000:], 'elapsed_ms': round((time.perf_counter()-start)*1000), 'frame':frame}

class Handler(BaseHTTPRequestHandler):
    def send(self, status, content, mime):
        self.send_response(status); self.send_header('Content-Type',mime); self.send_header('Content-Length',str(len(content))); self.send_header('Cache-Control','no-store'); self.end_headers(); self.wfile.write(content)
    def json(self, status, payload):
        self.send(status,json.dumps(payload).encode(),'application/json; charset=utf-8')
    def do_GET(self):
        if self.path == '/': self.send(200,(ROOT/'web'/'index.html').read_bytes(),'text/html; charset=utf-8')
        elif self.path in ('/style.css', '/script.js'):
            name = self.path[1:]
            self.send(200, (ROOT/'web'/name).read_bytes(), 'text/css; charset=utf-8' if name.endswith('.css') else 'application/javascript; charset=utf-8')
        elif self.path == '/api/status':
            try:
                command(read_config()); self.json(200,{'configured':True,'message':'JAR folder found; run a test to verify the engine.'})
            except Exception as e: self.json(200,{'configured':False,'message':str(e)})
        else: self.json(404,{'error':'Not found'})
    def do_POST(self):
        if self.path != '/api/verify': return self.json(404,{'error':'Not found'})
        try:
            length=int(self.headers.get('Content-Length','0'))
            if not 0 < length <= 4096: raise ValueError('Invalid request size.')
            payload=json.loads(self.rfile.read(length)); response=verify(payload['frame']); self.json(200 if response['ok'] else 502,response)
        except Exception as e: self.json(400,{'ok':False,'error':str(e)})

if __name__ == '__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('--test', metavar='FRAME'); args=parser.parse_args()
    if args.test is not None:
        try: print(json.dumps(verify(args.test),indent=2))
        except Exception as e: raise SystemExit(str(e))
    else:
        print('MirrorGuard: open http://127.0.0.1:8081 in your browser. Ctrl+C to stop.')
        ThreadingHTTPServer(('127.0.0.1',8081),Handler).serve_forever()
