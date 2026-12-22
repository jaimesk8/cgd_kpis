"""Fetch historical daily NAV from Yahoo Finance's unofficial chart endpoint."""
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
import requests

SYMBOL = '0P0000ZFDE.F'
ISIN = 'PTCXGUHM0006'
OUT = Path(__file__).with_name('prices.json')
URL = f'https://query1.finance.yahoo.com/v8/finance/chart/{SYMBOL}'

def main():
    errors=[]
    for host in ('query1.finance.yahoo.com','query2.finance.yahoo.com'):
        try:
            r=requests.get(URL.replace('query1.finance.yahoo.com',host),params={'range':'5y','interval':'1d'},headers={'User-Agent':'Mozilla/5.0','Accept':'application/json'},timeout=30)
            r.raise_for_status()
            payload=r.json()
            result=payload['chart']['result'][0]
            meta=result['meta']
            if meta.get('symbol','').upper()!=SYMBOL.upper():
                raise ValueError('Unexpected Yahoo symbol')
            if meta.get('currency')!='EUR':
                raise ValueError('Unexpected currency')
            timestamps=result['timestamp']
            closes=result['indicators']['quote'][0]['close']
            if len(timestamps)!=len(closes):
                raise ValueError('Misaligned history')
            rows={}
            for ts,close in zip(timestamps,closes):
                if close is None: continue
                price=float(close)
                if not (1<price<100): continue
                date=datetime.fromtimestamp(ts,timezone.utc).strftime('%Y-%m-%d')
                rows[date]={'date':date,'price':round(price,6)}
            if len(rows)<10: raise ValueError('Too few valid prices')
            old=json.loads(OUT.read_text()) if OUT.exists() else []
            for p in old:
                if isinstance(p,dict) and p.get('source')=='manual':
                    rows[p['date']]=p
            result_rows=sorted(rows.values(),key=lambda x:x['date'])
            OUT.write_text(json.dumps(result_rows,indent=2)+'\n')
            print(f'Saved {len(result_rows)} Yahoo daily prices for {SYMBOL}; latest {result_rows[-1]}')
            return
        except Exception as e:
            errors.append(f'{host}: {e}')
    raise RuntimeError('Yahoo history unavailable: '+'; '.join(errors))

if __name__=='__main__':
    try: main()
    except Exception as exc:
        print(exc,file=sys.stderr)
        sys.exit(1)
