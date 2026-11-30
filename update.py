"""Download genuine daily close prices; never generate sample prices."""
import concurrent.futures, datetime as dt, json, os, pathlib, tempfile, time
from zoneinfo import ZoneInfo
import yfinance as yf
ROOT=pathlib.Path(__file__).parent
DATA=ROOT/'data'/'quotes.json'
COMPANIES=json.loads((ROOT/'companies.json').read_text(encoding='utf-8'))
NOW=dt.datetime.now(dt.timezone.utc)
# The Friday snapshot is only advanced after ALL markets (including US) closed.
# Saturday UTC 06:00 is a conservative boundary for the completed week.
ny=NOW.astimezone(ZoneInfo('America/New_York'))
last_friday=ny.date()-dt.timedelta(days=(ny.weekday()-4)%7)
if ny.weekday()==4 and ny.hour<20: last_friday-=dt.timedelta(days=7)
if ny.weekday()==5 and ny.hour<1: last_friday-=dt.timedelta(days=7)
week_key=last_friday.isoformat()
try: old=json.loads(DATA.read_text(encoding='utf-8'))
except (OSError,ValueError): old={}
previous=old.get('quotes',{})

def fetch(company):
    symbol=company['symbol']
    for attempt in range(2):
        try:
            h=yf.Ticker(symbol).history(period='3mo',interval='1d',auto_adjust=False,raise_errors=True)
            if h is None or h.empty: raise ValueError('Keine Kurse')
            # Timestamp represents the exchange-local trading session date.
            entries=[]
            for stamp,row in h.iterrows():
                price=row.get('Close')
                if price is not None and float(price)>0 and float(price)==float(price):
                    entries.append((stamp.date().isoformat(),float(price)))
            entries=sorted(dict(entries).items())
            if len(entries)<2: raise ValueError('Zu wenige Handelstage')
            a,b=entries[-2:]
            day=(b[1]/a[1]-1)*100
            # Compare last close in completed Friday week with prior completed week.
            weekly={}
            for date,price in entries:
                d=dt.date.fromisoformat(date)
                end=d+dt.timedelta(days=4-d.weekday())
                if end<=last_friday: weekly[end.isoformat()]=price
            ends=sorted(weekly)
            item={'day':round(day,2),'dayDate':b[0],'updated':NOW.isoformat(),'source':'Yahoo Finance (yfinance)'}
            if len(ends)>=2:
                item.update(week=round((weekly[ends[-1]]/weekly[ends[-2]]-1)*100,2),weekEnd=ends[-1])
            return symbol,item,None
        except Exception as e:
            err=str(e)[:160]
            time.sleep(.5*(attempt+1))
    return symbol,None,err

quotes=dict(previous)
errors={}
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
    for symbol,item,error in pool.map(fetch,COMPANIES):
        if item:
            prior=quotes.get(symbol,{})
            # Freeze weekly performance until the next completed Friday.
            if prior.get('weekEnd') and item.get('weekEnd') and item['weekEnd']<prior['weekEnd']:
                item['week']=prior['week'];item['weekEnd']=prior['weekEnd']
            elif 'week' not in item and 'week' in prior:
                item['week']=prior['week'];item['weekEnd']=prior['weekEnd']
            quotes[symbol]=item
        else: errors[symbol]=error
# Do not overwrite all valid cached quotes on provider failure.
payload={'updated':NOW.isoformat(),'lastCompletedFriday':week_key,'successful':len(COMPANIES)-len(errors),'failed':len(errors),'errors':errors,'quotes':quotes}
DATA.parent.mkdir(parents=True,exist_ok=True)
with tempfile.NamedTemporaryFile('w',dir=DATA.parent,delete=False,encoding='utf-8') as f:
    json.dump(payload,f,ensure_ascii=False,indent=2);temp=f.name
os.replace(temp,DATA)
print(f"{payload['successful']} successful; {payload['failed']} failed; retained {len(quotes)} quotes")
