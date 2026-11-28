"""Create synthetic algorithm references, never publish real daily price files."""
from pathlib import Path
import hashlib,io,json,sys
import numpy as np,pandas as pd
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from analysis import read_stock,summarize,TICKERS,load
rng=np.random.default_rng(989);dates=pd.bdate_range('2025-07-01',periods=70);csvs={};frames={}
for j,ticker in enumerate(TICKERS):
 close=(80+j*40)*np.exp(np.cumsum(rng.normal(.0005,.015,70)));frame=pd.DataFrame({'Date':dates.strftime('%Y-%m-%d'),'Adj Close':close,'Close':close,'High':close*1.02,'Low':close*.98,'Open':close*.999,'Volume':np.arange(70)+10000})
 if j:frame=frame.drop(index=[j,10+j])
 raw=frame.to_csv(index=False);csvs[ticker]=raw;frames[ticker]=read_stock(io.StringIO(raw))
aligned=pd.concat({t:f['Adj Close'] for t,f in frames.items()},axis=1,join='inner')
source={t:dict(url=f'https://raw.githubusercontent.com/sajal2692/data-science-portfolio/main/data/stocks/{t}.csv',sha256=hashlib.sha256(raw.encode()).hexdigest()) for t,raw in csvs.items()}
cases=[]
for ticker in TICKERS:
 for start,end in [(str(aligned.index[0].date()),str(aligned.index[-1].date())),('2025-07-15','2025-09-01'),('2025-08-01','2025-10-01')]:
  x=aligned.loc[start:end,ticker];cases.append(dict(input=dict(ticker=ticker,start=start,end=end),expected=summarize(x),observed_start=str(x.index[0].date()),observed_end=str(x.index[-1].date())))
(ROOT/'browser_tests/synthetic.json').write_text(json.dumps(dict(label='Synthetic test-only prices; never bundled or used as a production fallback.',csv=csvs,source=source,cases=cases,aligned_rows=len(aligned)),separators=(',',':'))+'\n')
# Live integration references are aggregates only. Their source hashes are the frozen cache identities.
real,_=load();cases=[]
for ticker in TICKERS:
 for start,end in [('2025-07-01','2026-06-30'),('2025-09-01','2025-12-31'),('2026-01-01','2026-03-31')]:
  x=real.loc[start:end,ticker];cases.append(dict(input=dict(ticker=ticker,start=start,end=end),expected=summarize(x)))
(ROOT/'browser_tests/live-reference.json').write_text(json.dumps(dict(cases=cases),separators=(',',':'))+'\n')
print('Created 12 synthetic reference ranges and 12 aggregate-only live references')
