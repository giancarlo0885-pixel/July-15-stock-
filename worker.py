import subprocess,sys,time
ps=[subprocess.Popen([sys.executable,'stock_worker.py']),subprocess.Popen([sys.executable,'crypto_worker.py']),subprocess.Popen([sys.executable,'intelligence_worker.py'])]
try:
 while True:
  [(_ for _ in ()).throw(SystemExit(f'Child worker exited {p.returncode}')) for p in ps if p.poll() is not None]
  time.sleep(10)
finally:
 [p.terminate() for p in ps]
