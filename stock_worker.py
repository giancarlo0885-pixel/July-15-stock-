from config import STOCK_WATCHLIST,STOCK_WORKER_INTERVAL_SECONDS
from oracle.worker_common import run_loop
if __name__=='__main__':run_loop('Stock Trading Department',STOCK_WATCHLIST,'stock',STOCK_WORKER_INTERVAL_SECONDS)
