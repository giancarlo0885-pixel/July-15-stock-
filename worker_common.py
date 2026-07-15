import logging,time
from database import execute,utcnow
from .engine import analyze,act
logging.basicConfig(level=logging.INFO,format='%(asctime)s | %(levelname)s | %(message)s'); log=logging.getLogger('oracle')
def heartbeat(n,state,msg,sc=0,dc=0):execute('INSERT INTO worker_status(worker_name,state,message,scanned_count,decisions_count,last_heartbeat) VALUES(:n,:s,:m,:sc,:dc,:t) ON CONFLICT(worker_name) DO UPDATE SET state=:s,message=:m,scanned_count=:sc,decisions_count=:dc,last_heartbeat=:t',{'n':n,'s':state,'m':msg,'sc':sc,'dc':dc,'t':utcnow()})
def run_loop(n,w,a,interval):
 while True:
  sc=dc=0
  try:
   heartbeat(n,'RUNNING','Starting scan')
   for sym,name in w.items():
    r=analyze(sym,name,a)
    if not r:continue
    sc+=1; out=act(r,a)
    if out in {'BOUGHT','SOLD_STOP','SOLD_TARGET','SOLD_COUNCIL'}:dc+=1; log.info('%s %s %s score=%s',n,out,sym,r['score'])
   heartbeat(n,'SLEEPING',f'Completed scan; sleeping {interval}s',sc,dc)
  except Exception as e:log.exception('Worker cycle failed'); heartbeat(n,'ERROR',str(e),sc,dc)
  time.sleep(interval)
