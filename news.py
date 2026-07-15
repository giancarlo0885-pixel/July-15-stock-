import requests
from config import NEWSAPI_KEY,FINNHUB_API_KEY
POS={"beat","growth","record","contract","approval","partnership","profit","upgrade","surge","expansion"}; NEG={"miss","lawsuit","investigation","downgrade","decline","loss","recall","bankruptcy","cut","warning"}
def sc(t):
 w=set(t.lower().replace(',',' ').replace('.',' ').split()); p=len(w&POS); n=len(w&NEG); return max(-1,min(1,(p-n)/max(3,p+n)))
def get_news_signal(symbol,company=''):
 h=[]
 if FINNHUB_API_KEY:
  try:h += [x.get('headline','') for x in requests.get('https://finnhub.io/api/v1/company-news',params={'symbol':symbol.split('-')[0],'from':'2025-01-01','to':'2030-01-01','token':FINNHUB_API_KEY},timeout=10).json()[:15] if x.get('headline')]
  except Exception:pass
 if NEWSAPI_KEY and len(h)<5:
  try:h += [x.get('title','') for x in requests.get('https://newsapi.org/v2/everything',params={'q':company or symbol,'pageSize':15,'sortBy':'publishedAt','apiKey':NEWSAPI_KEY},timeout=10).json().get('articles',[]) if x.get('title')]
  except Exception:pass
 return {'score':sum(sc(x) for x in h)/len(h) if h else 0.0,'headlines':h[:8],'count':len(h)}
