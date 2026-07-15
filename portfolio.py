from datetime import datetime,timezone,timedelta
from database import fetch_one,fetch_all,execute,utcnow
from config import MAX_POSITION_PCT,MAX_TOTAL_EXPOSURE_PCT,STOP_LOSS_PCT,TAKE_PROFIT_PCT,TRADE_COOLDOWN_MINUTES
def portfolio():return fetch_one('SELECT * FROM portfolio WHERE id=1') or {}
def positions():return fetch_all('SELECT * FROM positions ORDER BY symbol')
def trades(limit=100):return fetch_all('SELECT * FROM trades ORDER BY id DESC LIMIT :n',{'n':limit})
def equity():return float(portfolio().get('cash',0))+sum(float(x['quantity'])*float(x['last_price']) for x in positions())
def exposure():
 e=equity(); return 0 if e<=0 else sum(float(x['quantity'])*float(x['last_price']) for x in positions())/e
def trading_paused():
 r=fetch_one("SELECT setting_value FROM system_settings WHERE setting_key='trading_paused'"); return bool(r and r['setting_value'].lower()=='true')
def set_trading_paused(v):execute("UPDATE system_settings SET setting_value=:v,updated_at=:t WHERE setting_key='trading_paused'",{'v':str(v).lower(),'t':utcnow()})
def recently_traded(s):
 r=fetch_one('SELECT created_at FROM trades WHERE symbol=:s ORDER BY id DESC LIMIT 1',{'s':s})
 if not r:return False
 try:return datetime.fromisoformat(r['created_at'])>datetime.now(timezone.utc)-timedelta(minutes=TRADE_COOLDOWN_MINUTES)
 except:return False
def mark_price(s,p):execute('UPDATE positions SET last_price=:p,updated_at=:t WHERE symbol=:s',{'p':p,'t':utcnow(),'s':s})
def buy(s,a,p,score,reason):
 if trading_paused() or recently_traded(s):return False
 pf=portfolio(); eq=equity(); budget=min(float(pf['cash']),eq*MAX_POSITION_PCT)
 if exposure()>=MAX_TOTAL_EXPOSURE_PCT or budget<5 or p<=0:return False
 q=budget/p; ex=fetch_one('SELECT * FROM positions WHERE symbol=:s',{'s':s})
 if ex:
  tq=float(ex['quantity'])+q; avg=(float(ex['quantity'])*float(ex['avg_price'])+budget)/tq; execute('UPDATE positions SET quantity=:q,avg_price=:a,last_price=:p,stop_price=:st,target_price=:tg,updated_at=:t WHERE symbol=:s',{'q':tq,'a':avg,'p':p,'st':avg*(1-STOP_LOSS_PCT),'tg':avg*(1+TAKE_PROFIT_PCT),'t':utcnow(),'s':s})
 else:execute('INSERT INTO positions(symbol,asset_type,quantity,avg_price,last_price,stop_price,target_price,opened_at,updated_at) VALUES(:s,:a,:q,:p,:p,:st,:tg,:t,:t)',{'s':s,'a':a,'q':q,'p':p,'st':p*(1-STOP_LOSS_PCT),'tg':p*(1+TAKE_PROFIT_PCT),'t':utcnow()})
 execute('UPDATE portfolio SET cash=cash-:v,updated_at=:t WHERE id=1',{'v':budget,'t':utcnow()}); execute("INSERT INTO trades(symbol,asset_type,side,quantity,price,value,pnl,council_score,reason,created_at) VALUES(:s,:a,'BUY',:q,:p,:v,0,:sc,:r,:t)",{'s':s,'a':a,'q':q,'p':p,'v':budget,'sc':score,'r':reason,'t':utcnow()}); return True
def sell(s,p,score,reason):
 x=fetch_one('SELECT * FROM positions WHERE symbol=:s',{'s':s})
 if not x or p<=0:return False
 q=float(x['quantity']); v=q*p; pnl=(p-float(x['avg_price']))*q; execute('DELETE FROM positions WHERE symbol=:s',{'s':s}); execute('UPDATE portfolio SET cash=cash+:v,realized_pnl=realized_pnl+:p,updated_at=:t WHERE id=1',{'v':v,'p':pnl,'t':utcnow()}); execute("INSERT INTO trades(symbol,asset_type,side,quantity,price,value,pnl,council_score,reason,created_at) VALUES(:s,:a,'SELL',:q,:p,:v,:pnl,:sc,:r,:t)",{'s':s,'a':x['asset_type'],'q':q,'p':p,'v':v,'pnl':pnl,'sc':score,'r':reason,'t':utcnow()}); return True
