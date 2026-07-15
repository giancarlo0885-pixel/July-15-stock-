from functools import lru_cache
import pandas as pd,yfinance as yf
@lru_cache(maxsize=512)
def history(symbol,period="6mo",interval="1d"):
 try:
  df=yf.download(symbol,period=period,interval=interval,progress=False,auto_adjust=True)
  if isinstance(df.columns,pd.MultiIndex): df.columns=df.columns.get_level_values(0)
  return df.dropna()
 except Exception: return pd.DataFrame()
def technical_snapshot(symbol):
 df=history(symbol)
 if len(df)<30:return {'symbol':symbol,'valid':False}
 c=df['Close'].astype(float); v=df['Volume'].astype(float) if 'Volume' in df else pd.Series(index=df.index,data=0.0); last=float(c.iloc[-1]); ma20=float(c.rolling(20).mean().iloc[-1]); ma50=float(c.rolling(50).mean().iloc[-1]) if len(c)>=50 else ma20; ret=c.pct_change(); vol=float(ret.tail(20).std()*(252**0.5)); m5=float(c.iloc[-1]/c.iloc[-6]-1); m20=float(c.iloc[-1]/c.iloc[-21]-1); av=float(v.tail(20).mean()) if len(v) else 0; vr=float(v.iloc[-1]/av) if av>0 else 1; dip=max(0.0,float(-(last/c.tail(20).max()-1))); trend=1 if last>ma20>ma50 else (-1 if last<ma20<ma50 else 0)
 return {'symbol':symbol,'valid':True,'price':last,'ma20':ma20,'ma50':ma50,'volatility':vol,'momentum_5':m5,'momentum_20':m20,'volume_ratio':vr,'dip':dip,'trend':trend}
