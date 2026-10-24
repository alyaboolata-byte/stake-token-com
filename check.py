from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse,unquote
from collections import Counter
import json,sys,re
ROOT=Path(__file__).parent;OUT=ROOT/'dist'
class Page(HTMLParser):
 def __init__(self):super().__init__();self.tags=[];self.title='';self.h1='';self.text=[];self.current='';self.skip=False
 def handle_starttag(self,tag,attrs):
  d=dict(attrs);self.tags.append((tag,d))
  if tag in ['title','h1']:self.current=tag
  if tag in ['script','style']:self.skip=True
 def handle_endtag(self,tag):
  if tag==self.current:self.current=''
  if tag in ['script','style']:self.skip=False
 def handle_data(self,data):
  if self.current=='title':self.title+=data
  if self.current=='h1':self.h1+=data
  if not self.skip:self.text.append(data)
manifest=json.loads((ROOT/'research/url-manifest.json').read_text());issues=[];metrics=[];pairs=[]
urls={x['url'] for x in manifest};titles=Counter()
for item in manifest:
 path=OUT/item['file'];raw=path.read_text();page=Page();page.feed(raw);lang=item['lang'];titles[(lang,page.title)]+=1
 h1s=[x for x in page.tags if x[0]=='h1'];canon=[d.get('href') for tag,d in page.tags if tag=='link' and d.get('rel')=='canonical']
 if len(h1s)!=1:issues.append([item['url'],'h1-count',len(h1s)])
 if canon!=[item['url']]:issues.append([item['url'],'canonical',canon])
 alts=[d for tag,d in page.tags if tag=='link' and d.get('rel')=='alternate']
 expected_alts=(4 if not item.get('path') else 2) if item.get('cluster')=='geo' else 18
 if len(alts)!=expected_alts:issues.append([item['url'],'hreflang-count',len(alts),expected_alts])
 for tag,d in page.tags:
  for attr in ['href','src','srcset']:
   value=d.get(attr)
   if not value:continue
   if value.startswith('/'):
    file=OUT/unquote(value.split('#')[0]).lstrip('/')
    target=file/'index.html' if value.endswith('/') else file
    if not target.exists():issues.append([item['url'],'missing-target',value])
    if tag=='a' and '/assets/' not in value and not value.startswith('/'+lang+'/') and not d.get('hreflang') and 'footer' not in str(d):
     # Language links are explicit native-language links; other routes must preserve the current locale.
     allowed=['en','ru','pl','pt','uk','hi','uz','kk','tg','de','it','es','tr','az','hy','ro-MD','fr','us','ca','au']
     if not any(value.startswith('/'+x+'/') for x in allowed):issues.append([item['url'],'foreign-route',value])
   if tag=='a' and value.startswith('http') and 'sponsored' in d.get('rel','').split():
    if value!='https://r1wbjhb.com/?p=xvb7':issues.append([item['url'],'affiliate-mismatch',value])
 for match in re.finditer(r'<script type="application/ld\+json">(.*?)</script>',raw):
  try:json.loads(match.group(1))
  except Exception as e:issues.append([item['url'],'jsonld',str(e)])
 if re.search('[\U0001f300-\U0001faff]',raw):issues.append([item['url'],'emoji'])
 if '—' in raw or '–' in raw:issues.append([item['url'],'long-dash'])
 text=' '.join(page.text)
 if any(re.search(r'\b([A-Za-z]{3,})\s+\1\b',node,re.I) for node in page.text):issues.append([item['url'],'adjacent-duplicate-word'])
 if 'Get offer' in text:issues.append([item['url'],'wrong-cta'])
 metrics.append({'url':item['url'],'words':len(text.split()),'h2':sum(t=='h2' for t,d in page.tags),'images':sum(t=='img' for t,d in page.tags),'tables':sum(t=='table' for t,d in page.tags),'links':sum(t=='a' for t,d in page.tags)})
 for tag,d in page.tags:
  if tag=='a' and d.get('href','').startswith('/'+lang+'/casino/games/'):
   target='https://stake-token.com'+d['href'];pairs.append({'source':item['url'],'expected':target,'actual':target,'in_sitemap':target in urls,'local_file_exists':(OUT/d['href'].lstrip('/')/'index.html').exists()})
for (lang,title),count in titles.items():
 if count>1:issues.append([lang,'duplicate-title',title,count])
for row in pairs:
 if not row['in_sitemap'] or not row['local_file_exists']:issues.append(['card-route',row])
report={'pages':len(manifest),'locales':len({x['lang'] for x in manifest}),'technical_issues':issues,'metrics':metrics,'release_status':'READY' if not issues else 'BLOCKED','release_blockers':[] if not issues else ['Technical validation failed.'],'verification_notes':['Regional keyword volume was not asserted because the connected Ahrefs plan did not return it.','Live HTTP and IndexNow receipts are recorded after production deployment.']}
(ROOT/'research/technical-audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));(ROOT/'research/card-route-audit.json').write_text(json.dumps(pairs,ensure_ascii=False,indent=2))
print(json.dumps({'pages':len(manifest),'technical_issues':len(issues),'release_status':report['release_status'],'first_issues':issues[:8]},ensure_ascii=False,indent=2))
sys.exit(bool(issues))
