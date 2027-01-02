"""Adds each day's poster to feed.xml. Posting tools watch that feed. Usage: feed.py [YYYY-MM-DD]"""
import csv,sys,datetime as d
from xml.sax.saxutils import escape as e
from zoneinfo import ZoneInfo
from email.utils import format_datetime
S="https://malakarinternational.github.io/secret-silk/";Z=ZoneInfo("Australia/Sydney")
now=d.datetime.now(Z) if len(sys.argv)<2 else d.datetime.fromisoformat(sys.argv[1]+"T19:00").replace(tzinfo=Z)
it=[]
for r in csv.DictReader(open("posts.csv",encoding="utf-8-sig")):
    t=d.datetime.fromisoformat(r["Date"]+"T"+r["Time"]).replace(tzinfo=Z)
    if t.date()<=now.date():
        p=r["Picture link"];c=r["Caption"]
        it.append(f'<item><title>{e(c.splitlines()[0][:100])}</title><link>{S}?post={r["Date"]}</link><guid isPermaLink="false">{r["Date"]}</guid><pubDate>{format_datetime(t)}</pubDate><description>{e(c)}</description><enclosure url="{p}" type="image/jpeg" length="0"/><media:content url="{p}" medium="image"/></item>')
open("feed.xml","w",encoding="utf-8").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:media="http://search.yahoo.com/mrss/"><channel><title>Secret Silk</title><link>{S}</link><description>Where to go, what to wear, what to say.</description>'+"".join(it[::-1][:20])+"</channel></rss>\n")
print(len(it),"posts released")
