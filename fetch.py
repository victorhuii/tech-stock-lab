import hashlib,json,urllib.request
from datetime import datetime,timezone
from analysis import ROOT,TICKERS

def main():
 root=ROOT/'runtime/data';root.mkdir(parents=True,exist_ok=True);manifest_path=root/'source.json';source=json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
 for t in TICKERS:
  path=root/f'{t}.csv';url=f'https://raw.githubusercontent.com/sajal2692/data-science-portfolio/main/data/stocks/{t}.csv'
  if not path.exists():
   raw=urllib.request.urlopen(url,timeout=30).read();path.write_bytes(raw);source[t]=dict(url=url,retrieved_utc=datetime.now(timezone.utc).isoformat(),sha256=hashlib.sha256(raw).hexdigest(),upstream='vendored yfinance/Yahoo snapshot; original acquisition timestamp unknown')
  elif t not in source or source[t]['sha256']!=hashlib.sha256(path.read_bytes()).hexdigest():raise ValueError('Cached file lacks matching provenance; preserve/review it before refreshing')
 manifest_path.write_text(json.dumps(source,indent=2)+'\n')
if __name__=='__main__':main()
