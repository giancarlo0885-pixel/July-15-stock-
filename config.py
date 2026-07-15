from __future__ import annotations
import os
APP_NAME="GARIBALDI MARKET ORACLE™"
STARTING_BALANCE=float(os.getenv("STARTING_BALANCE","200"))
DATABASE_URL=os.getenv("DATABASE_URL") or os.getenv("DATABASE_PUBLIC_URL") or "sqlite:///oracle.db"
PAPER_TRADING=os.getenv("PAPER_TRADING","true").lower() in {"1","true","yes","on"}
STOCK_WORKER_INTERVAL_SECONDS=int(os.getenv("STOCK_WORKER_INTERVAL_SECONDS","300"))
CRYPTO_WORKER_INTERVAL_SECONDS=int(os.getenv("CRYPTO_WORKER_INTERVAL_SECONDS","120"))
INTELLIGENCE_WORKER_INTERVAL_SECONDS=int(os.getenv("INTELLIGENCE_WORKER_INTERVAL_SECONDS","300"))
MAX_POSITION_PCT=float(os.getenv("MAX_POSITION_PCT","0.20"))
MAX_TOTAL_EXPOSURE_PCT=float(os.getenv("MAX_TOTAL_EXPOSURE_PCT","0.85"))
STOP_LOSS_PCT=float(os.getenv("STOP_LOSS_PCT","0.06"))
TAKE_PROFIT_PCT=float(os.getenv("TAKE_PROFIT_PCT","0.15"))
MIN_COUNCIL_SCORE=float(os.getenv("MIN_COUNCIL_SCORE","67"))
MIN_RISK_REWARD=float(os.getenv("MIN_RISK_REWARD","1.6"))
TRADE_COOLDOWN_MINUTES=int(os.getenv("TRADE_COOLDOWN_MINUTES","90"))
NEWSAPI_KEY=os.getenv("NEWSAPI_KEY","")
FINNHUB_API_KEY=os.getenv("FINNHUB_API_KEY","")
POLYGON_API_KEY=os.getenv("POLYGON_API_KEY","")
EODHD_API_KEY=os.getenv("EODHD_API_KEY","")
ALPHA_VANTAGE_KEY=os.getenv("ALPHA_VANTAGE_KEY","")
OPENAI_API_KEY=os.getenv("OPENAI_API_KEY","")
STOCK_WATCHLIST={"AAPL":"Apple","MSFT":"Microsoft","NVDA":"NVIDIA","AMD":"AMD","GOOGL":"Alphabet","AMZN":"Amazon","META":"Meta","TSLA":"Tesla","PLTR":"Palantir","RKLB":"Rocket Lab","IONQ":"IonQ","GLW":"Corning","CAT":"Caterpillar","DE":"Deere","UNP":"Union Pacific","CSX":"CSX","NEE":"NextEra Energy","XOM":"Exxon Mobil","CVX":"Chevron","JPM":"JPMorgan","LLY":"Eli Lilly","WMT":"Walmart","COST":"Costco","SPY":"S&P 500 ETF","QQQ":"Nasdaq 100 ETF","IWM":"Russell 2000 ETF","GLD":"Gold ETF","SLV":"Silver ETF","COPX":"Copper Miners ETF","URA":"Uranium ETF","BOTZ":"Robotics ETF","ARKQ":"Autonomous Tech ETF","XLE":"Energy ETF","XLF":"Financial ETF","XLV":"Healthcare ETF","XLP":"Consumer Staples ETF","XLI":"Industrial ETF","XLB":"Materials ETF"}
CRYPTO_WATCHLIST={"BTC-USD":"Bitcoin","ETH-USD":"Ethereum","SOL-USD":"Solana","XRP-USD":"XRP","ADA-USD":"Cardano","DOGE-USD":"Dogecoin","LINK-USD":"Chainlink","AVAX-USD":"Avalanche"}
SECTOR_MAP={"technology":{"AAPL","MSFT","NVDA","AMD","GOOGL","META","PLTR","IONQ","GLW","BOTZ","ARKQ","QQQ"},"energy":{"XOM","CVX","NEE","XLE","URA"},"metals":{"GLD","SLV","COPX","XLB"},"agriculture":{"DE","CAT","XLP"},"transport":{"UNP","CSX","XLI"},"healthcare":{"LLY","XLV"},"consumer":{"WMT","COST","AMZN","XLP"},"finance":{"JPM","XLF"},"space":{"RKLB","ARKQ"},"broad_market":{"SPY","IWM"}}
