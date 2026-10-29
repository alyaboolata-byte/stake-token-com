from pathlib import Path
from collections import Counter
from html.parser import HTMLParser
from urllib.parse import urlsplit
import json,re,sys
from xml.etree import ElementTree as ET

ROOT=Path(__file__).parent
OUT=ROOT/'dist'

class Page(HTMLParser):
 def __init__(self):
  super().__init__();self.links=[];self.assets=[];self.canon=[];self.alts={};self.h1=[];self.title=[];self.desc=[];self.schemas=[];self.text=[];self._tag='';self._script=False;self._style=False;self._ld=False;self._json='';self.main=False;self.maintext=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs);self._tag=tag
  if tag=='main':self.main=True
  if tag=='a' and 'href' in a:self.links.append(a['href'])
  if tag=='img' and 'src' in a:self.assets.append(a['src'])
  if tag=='link' and a.get('rel')=='canonical':self.canon.append(a.get('href'))
  if tag=='link' and a.get('rel')=='alternate':self.alts[a.get('hreflang')]=a.get('href')
  if tag=='meta' and a.get('name')=='description':self.desc.append(a.get('content',''))
  if tag=='script':self._script=True;self._ld=a.get('type')=='application/ld+json';self._json=''
  if tag=='style':self._style=True
 def handle_endtag(self,tag):
  if tag=='main':self.main=False
  if tag=='script':
   if self._ld:
    try:self.schemas.append(json.loads(self._json))
    except ValueError:self.schemas.append(None)
   self._script=False;self._ld=False
  if tag=='style':self._style=False
  self._tag=''
 def handle_data(self,d):
  if self._ld:self._json+=d
  if self._script or self._style:return
  if self._tag=='h1':self.h1.append(d)
  if self._tag=='title':self.title.append(d)
  self.text.append(d)
  if self.main:self.maintext.append(d)

def main():
 manifest=json.loads((ROOT/'research/url-manifest.json').read_text());pages={};issues=[]
 for row in manifest:
  raw=(OUT/row['file']).read_text();p=Page();p.feed(raw);pages[row['url']]=p
  for key,val in [('H1',p.h1),('Title',p.title),('description',p.desc),('canonical',p.canon)]:
   if len(val)!=1:issues.append((row['file'],key,len(val)))
  if p.canon!=[row['url']]:issues.append((row['file'],'canonical mismatch'))
  if not p.schemas or None in p.schemas:issues.append((row['file'],'invalid schema'))
  if 'https://www.clarity.ms/tag/' not in raw or 'z3qz3to7bx' not in raw:issues.append((row['file'],'clarity missing'))
  if row['path']=='' and not any(isinstance(s,list) and any(x.get('@type')=='FAQPage' for x in s if isinstance(x,dict)) for s in p.schemas):issues.append((row['file'],'homepage FAQ schema missing'))
  if '500% on the first crypto deposit' in raw:issues.append((row['file'],'unverified bonus claim'))
  for marker in ['property="og:image:type"','property="og:image:width"','property="og:image:height"','property="og:image:alt"','name="twitter:image:alt"','/assets/stake-social-preview-v2.webp']:
   if marker not in raw:issues.append((row['file'],'social metadata missing',marker))
  for asset in p.assets:
   if asset.startswith('/') and not (OUT/asset.lstrip('/')).is_file():issues.append((row['file'],'missing asset',asset))
  bad=[c for c in raw if c in '—–' or 0x1f300<=ord(c)<=0x1faff]
  if bad:issues.append((row['file'],'forbidden characters',sorted(set(bad))))
 for url,p in pages.items():
  for link in p.links:
   u=urlsplit(link)
   if u.netloc and u.netloc!='stake-token.com':continue
   if not u.path or not u.path.startswith('/'):continue
   dest=OUT/u.path.strip('/')/'index.html'
   if not dest.exists() and not (OUT/u.path.strip('/')).is_file():issues.append((url,'broken link',link))
  for lang,target in p.alts.items():
   if target not in pages:issues.append((url,'alternate missing',lang,target));continue
   if lang=='x-default':continue
   other=pages[target]
   if url not in other.alts.values():issues.append((url,'non reciprocal',target))
 equivalent_labels=[]
 for field in ['h1','title','desc']:
  vals={}
  for url,p in pages.items():vals.setdefault(tuple(getattr(p,field)),[]).append(url)
  for val,urls in vals.items():
   if len(urls)>1:
    locales=[urlsplit(u).path.split('/')[1] for u in urls]
    if len(locales)!=len(set(locales)):issues.append(('duplicate '+field,urls))
    else:equivalent_labels.append({'field':field,'urls':urls})
 regional=[]
 for row in manifest:
  if row.get('cluster')!='geo':continue
  p=pages[row['url']];txt=' '.join(p.maintext)
  regional.append({'url':row['url'],'h1':p.h1[0],'words':len(txt.split()),'images':len(p.assets),'internal_links':sum(x.startswith('/') for x in p.links),'alternates':len(p.alts)})
 sitemap=ET.parse(OUT/'sitemap.xml').getroot();ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9'}
 entries=sitemap.findall('s:url',ns)
 if len(entries)!=len(manifest):issues.append(('sitemap','URL count mismatch',len(entries),len(manifest)))
 for entry in entries:
  lastmod=entry.find('s:lastmod',ns)
  if lastmod is None or not re.fullmatch(r'\d{4}-\d{2}-\d{2}',lastmod.text or ''):issues.append(('sitemap','invalid lastmod'))
 llms=(OUT/'llms.txt').read_text()
 for marker in ['# stake-token.com','## Important scope','Stake Cash','not a blockchain token','https://stake-token.com/sitemap.xml']:
  if marker not in llms:issues.append(('llms.txt','missing marker',marker))
 css=(OUT/'assets/site.css').read_text()
 for marker in ['.table-wrap table:not(.facts){min-width:620px}','-webkit-overflow-scrolling:touch','.network-table th:first-child']:
  if marker not in css:issues.append(('mobile tables','missing CSS',marker))
 result={'pages':len(pages),'regional_pages':len(regional),'issues':issues,'equivalent_cross_language_labels':equivalent_labels,'regional':regional}
 (ROOT/'research/geo-audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
 print(json.dumps({'pages':len(pages),'regional_pages':len(regional),'issues':len(issues),'issue_sample':issues[:12],'homes':[r for r in regional if len(urlsplit(r['url']).path.strip('/').split('/'))==1]},indent=2))
 return int(bool(issues))
if __name__=='__main__':sys.exit(main())

