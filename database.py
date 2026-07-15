from __future__ import annotations
from datetime import datetime,timezone
from sqlalchemy import create_engine,text
from config import DATABASE_URL,STARTING_BALANCE
def utcnow(): return datetime.now(timezone.utc).isoformat()
engine=create_engine(DATABASE_URL,pool_pre_ping=True,future=True,connect_args={"check_same_thread":False} if DATABASE_URL.startswith("sqlite") else {})
SCHEMA=["CREATE TABLE IF NOT EXISTS portfolio (id INTEGER PRIMARY KEY,cash DOUBLE PRECISION NOT NULL,starting_balance DOUBLE PRECISION NOT NULL,realized_pnl DOUBLE PRECISION NOT NULL DEFAULT 0,updated_at TEXT NOT NULL)","CREATE TABLE IF NOT EXISTS positions (symbol TEXT PRIMARY KEY,asset_type TEXT NOT NULL,quantity DOUBLE PRECISION NOT NULL,avg_price DOUBLE PRECISION NOT NULL,last_price DOUBLE PRECISION NOT NULL,stop_price DOUBLE PRECISION,target_price DOUBLE PRECISION,opened_at TEXT NOT NULL,updated_at TEXT NOT NULL)","CREATE TABLE IF NOT EXISTS trades (id INTEGER PRIMARY KEY AUTOINCREMENT,symbol TEXT NOT NULL,asset_type TEXT NOT NULL,side TEXT NOT NULL,quantity DOUBLE PRECISION NOT NULL,price DOUBLE PRECISION NOT NULL,value DOUBLE PRECISION NOT NULL,pnl DOUBLE PRECISION NOT NULL DEFAULT 0,council_score DOUBLE PRECISION,reason TEXT,created_at TEXT NOT NULL)","CREATE TABLE IF NOT EXISTS signals (id INTEGER PRIMARY KEY AUTOINCREMENT,symbol TEXT NOT NULL,asset_type TEXT NOT NULL,decision TEXT NOT NULL,score DOUBLE PRECISION NOT NULL,confidence DOUBLE PRECISION NOT NULL,evidence TEXT,risks TEXT,created_at TEXT NOT NULL)","CREATE TABLE IF NOT EXISTS worker_status (worker_name TEXT PRIMARY KEY,state TEXT NOT NULL,message TEXT,scanned_count INTEGER NOT NULL DEFAULT 0,decisions_count INTEGER NOT NULL DEFAULT 0,last_heartbeat TEXT NOT NULL)","CREATE TABLE IF NOT EXISTS system_settings (setting_key TEXT PRIMARY KEY,setting_value TEXT NOT NULL,updated_at TEXT NOT NULL)"]
def initialize_database():
 d=engine.dialect.name
 with engine.begin() as c:
  for s in SCHEMA:
   if d!='sqlite': s=s.replace('INTEGER PRIMARY KEY AUTOINCREMENT','BIGSERIAL PRIMARY KEY')
   c.execute(text(s))
  if not c.execute(text('SELECT COUNT(*) FROM portfolio')).scalar_one(): c.execute(text('INSERT INTO portfolio(id,cash,starting_balance,realized_pnl,updated_at) VALUES(1,:c,:s,0,:t)'),{'c':STARTING_BALANCE,'s':STARTING_BALANCE,'t':utcnow()})
  c.execute(text("INSERT INTO system_settings(setting_key,setting_value,updated_at) VALUES('trading_paused','false',:t) ON CONFLICT(setting_key) DO NOTHING"),{'t':utcnow()})
def fetch_all(q,p=None):
 with engine.connect() as c: return [dict(r._mapping) for r in c.execute(text(q),p or {})]
def fetch_one(q,p=None):
 with engine.connect() as c:
  r=c.execute(text(q),p or {}).first(); return dict(r._mapping) if r else None
def execute(q,p=None):
 with engine.begin() as c: c.execute(text(q),p or {})
initialize_database()
