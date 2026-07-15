from config import CRYPTO_WATCHLIST,CRYPTO_WORKER_INTERVAL_SECONDS
from oracle.worker_common import run_loop
if __name__=='__main__':run_loop('Crypto Trading Department',CRYPTO_WATCHLIST,'crypto',CRYPTO_WORKER_INTERVAL_SECONDS)
