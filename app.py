import pandas as pd,plotly.express as px,streamlit as st
from config import APP_NAME,STARTING_BALANCE,PAPER_TRADING
from database import initialize_database,fetch_all
from oracle.portfolio import portfolio,positions,trades,equity,exposure,set_trading_paused,trading_paused
initialize_database(); st.set_page_config(page_title=APP_NAME,page_icon='🔮',layout='wide'); st.title('🔮 '+APP_NAME); st.caption('Global opportunity intelligence, specialist collaboration, disciplined paper trading, and plain-language explanations.')
p=portfolio(); pos=positions(); eq=equity(); c1,c2,c3,c4=st.columns(4); c1.metric('Portfolio equity',f'${eq:,.2f}',f'${eq-float(p.get("starting_balance",STARTING_BALANCE)):,.2f}'); c2.metric('Cash',f'${float(p.get("cash",0)):,.2f}'); c3.metric('Open positions',len(pos)); c4.metric('Exposure',f'{exposure()*100:.1f}%')
t1,t2,t3,t4,t5=st.tabs(['Opportunity Feed','Portfolio','Oracle Council','Mission Control','Safety & APIs'])
with t1:
 s=fetch_all('SELECT * FROM signals ORDER BY id DESC LIMIT 100')
 if s:
  d=pd.DataFrame(s).sort_values(['score','id'],ascending=[False,False]).drop_duplicates('symbol').head(20); st.dataframe(d[['symbol','asset_type','decision','score','confidence','evidence','risks','created_at']],use_container_width=True,hide_index=True)
 else:st.info('No signals yet. Deploy the workers.')
with t2:
 if pos:
  d=pd.DataFrame(pos); d['market_value']=d['quantity']*d['last_price']; d['unrealized_pnl']=(d['last_price']-d['avg_price'])*d['quantity']; st.dataframe(d,use_container_width=True,hide_index=True); st.plotly_chart(px.pie(d,values='market_value',names='symbol',title='Current allocation'),use_container_width=True)
 else:st.info('No open paper positions.')
 tr=trades(100); st.subheader('Trade journal'); st.dataframe(pd.DataFrame(tr),use_container_width=True,hide_index=True) if tr else st.caption('No trades yet.')
with t3:
 st.markdown("""### The Oracle Council
Chief Market Strategist, Dip & Dislocation, Global Economist, Sector, News, Sentiment, Risk, Opportunity, Learning, Devil's Advocate, and Chief Oracle collective decision layer.""")
with t4:
 x=fetch_all('SELECT * FROM worker_status ORDER BY worker_name'); st.dataframe(pd.DataFrame(x),use_container_width=True,hide_index=True) if x else st.info('No worker heartbeats yet.')
with t5:
 paused=trading_paused(); st.write('Paper trading:',PAPER_TRADING); st.write('Emergency pause:','ON' if paused else 'OFF')
 if st.button('Resume trading' if paused else 'Pause trading'):set_trading_paused(not paused); st.rerun()
 st.warning('No investment system can guarantee profits. This release performs paper trades only and prioritizes evidence quality, transparency, and capital preservation.')
