import json, urllib.request, xml.etree.ElementTree as ET, datetime, pathlib, email.utils
P=pathlib.Path(__file__).resolve().parents[1]/'data'/'news.json'
feeds=[('MLB','MLB.com','공식 매체','https://www.mlb.com/feeds/news/rss.xml'),('MLB','MLB Trade Rumors','이적시장 보도','https://www.mlbtraderumors.com/feed'),('KBO','Google 뉴스 검색','언론 보도 모음','https://news.google.com/rss/search?q=KBO+%EC%95%BC%EA%B5%AC+when:7d&hl=ko&gl=KR&ceid=KR:ko')]
old=json.loads(P.read_text()) if P.exists() else {}; items=[]; errors=[]; succeeded=0
for league,name,kind,url in feeds:
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'Baseball365PersonalRSSReader/1.0'})
  with urllib.request.urlopen(req,timeout=25) as r: root=ET.fromstring(r.read(4000000))
  found=root.findall('.//item'); rows=[]
  if not found: raise ValueError('RSS 항목 없음')
  for it in found[:25]:
   title=it.findtext('title','').strip(); link=it.findtext('link','').strip(); date=it.findtext('pubDate',''); publisher=it.findtext('source',name)
   if not title or not link.startswith(('https://','http://')): continue
   try: date=email.utils.parsedate_to_datetime(date).isoformat()
   except Exception: date=None
   rows.append(dict(league=league,source=name,publisher=publisher,kind=kind,title=title,url=link,date=date))
  if not rows: raise ValueError('유효 기사 없음')
  items+=rows; succeeded+=1
 except Exception as e:
  errors.append({'source':name,'message':str(e)}); items.extend(i for i in old.get('items',[]) if i.get('source')==name)
seen=set(); unique=[]
for item in sorted(items,key=lambda x:x.get('date') or '',reverse=True):
 if item['title'].casefold() in seen: continue
 seen.add(item['title'].casefold());unique.append(item)
P.write_text(json.dumps({'updated':datetime.datetime.now(datetime.timezone.utc).isoformat() if succeeded else old.get('updated'),'items':unique,'errors':errors},ensure_ascii=False,indent=2)+'\n')
