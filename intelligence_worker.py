import time
from config import INTELLIGENCE_WORKER_INTERVAL_SECONDS
from oracle.worker_common import heartbeat
if __name__=='__main__':
 while True:
  heartbeat('Global Intelligence Department','RUNNING','News, macro, risk and opportunity specialists are available to every Council review.')
  time.sleep(INTELLIGENCE_WORKER_INTERVAL_SECONDS)
