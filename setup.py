"""Configure existing CPU Sim installation, without installing anything."""
from pathlib import Path
import json, shutil, subprocess
from server import command, verify, CONFIG

def main():
    print('MirrorGuard setup — use your existing CPU Sim 4.x folder.\n')
    try: cfg=json.loads(CONFIG.read_text(encoding='utf-8-sig'))
    except (OSError, ValueError): cfg={}
    while True:
        path=input('Paste CPU Sim extracted folder path: ').strip().strip('"')
        if path and Path(path).is_file(): path=str(Path(path).parent)
        if path and Path(path).is_dir() and any('cpusim' in p.name.lower() for p in Path(path).rglob('*.jar')): break
        print('No CPU Sim JAR found. Copy the folder path containing the JAR and try again.')
    java=input('Java executable path (Enter for java on PATH): ').strip().strip('"') or 'java'
    cfg={'cpusim_folder':str(Path(path).resolve()).replace('\\','/'),'java_exe':java.replace('\\','/')}
    CONFIG.write_text(json.dumps(cfg,indent=2)+'\n', encoding='utf-8')
    print('Saved config.json.')
    try:
        p=subprocess.run([java,'-version'],capture_output=True,text=True,timeout=10)
        print(p.stderr or p.stdout)
        if p.returncode: raise RuntimeError('java -version failed')
        for frame, expected in [('12344321',0),('12349321',1)]:
            result=verify(frame); print(json.dumps(result,indent=2));
            if not result.get('ok') or result.get('result')!=expected: raise RuntimeError('Native CPU Sim test did not produce the expected result.')
        print('Both native CPU Sim tests passed. Run start.bat next.')
    except Exception as e: print('Setup saved, but native execution is not verified:',e, '\nCheck Java 8 with JavaFX and your CPU Sim folder.')
if __name__=='__main__': main()
