from database import execute,utcnow,fetch_one
from config import MIN_COUNCIL_SCORE,MIN_RISK_REWARD
from .market_data import technical_snapshot
from .news import get_news_signal
from .council import deliberate
from .portfolio import buy,sell,mark_price
def analyze(symbol,name,asset_type):
 s=technical_snapshot(symbol)
 if not s.get('valid'):return None
 n=get_news_signal(symbol,name); r=deliberate(symbol,s,n); r['price']=s['price']; r['snapshot']=s; execute('INSERT INTO signals(symbol,asset_type,decision,score,confidence,evidence,risks,created_at) VALUES(:s,:a,:d,:sc,:c,:e,:r,:t)',{'s':symbol,'a':asset_type,'d':r['decision'],'sc':r['score'],'c':r['confidence'],'e':r['explanation'],'r':r['risks'],'t':utcnow()}); return r
def act(r,a):
 s=r['symbol']; p=float(r['price']); sc=float(r['score']); mark_price(s,p); x=fetch_one('SELECT * FROM positions WHERE symbol=:s',{'s':s})
 if x:
  if p<=float(x['stop_price'] or 0):return 'SOLD_STOP' if sell(s,p,sc,'Protective stop reached.') else 'NO_ACTION'
  if p>=float(x['target_price'] or 10**18):return 'SOLD_TARGET' if sell(s,p,sc,'Profit target reached.') else 'NO_ACTION'
  if r['decision']=='REDUCE':return 'SOLD_COUNCIL' if sell(s,p,sc,r['explanation']) else 'NO_ACTION'
  return 'HELD'
 if sc>=MIN_COUNCIL_SCORE and r['decision'] in {'BUY','STRONG_BUY'}:
  risk=max(.01,r['snapshot']['volatility']/15); reward=.15
  if reward/risk>=MIN_RISK_REWARD:return 'BOUGHT' if buy(s,a,p,sc,r['explanation']) else 'NO_ACTION'
 return 'WATCHED'
