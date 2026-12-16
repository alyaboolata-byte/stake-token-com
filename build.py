from pathlib import Path
import sys,json,html,shutil,re
sys.path.insert(0,str(Path(__file__).parent/'src'))
from locales import UI
from content import COPY
from games import GAMES,GAME_COPY
from faq import FAQ
from editorial import PAGES
from game_editorial import LABELS,FACTS,SOURCES,EXTRA
from geo import GEO
from geo_revision import enhance
GEO=enhance(GEO)

ROOT=Path(__file__).parent
OUT=ROOT/'dist'
DOMAIN='https://stake-token.com'
AFF='https://go.apswatchbracelet.com/stake-token-com'
CLARITY_ID='z3qz3to7bx'
LASTMOD='2026-10-29'
E=html.escape
ROUTES={'casino':'casino','sports':'sports','payments':'payments','registration':'registration','login':'login','mirror':'mirror','bonus':'bonus','vip':'vip','app':'app','pulse':'esports/stake-pulse','high':'casino/high-stakes','fairness':'casino/provably-fair'}
PROVIDERS={'pragmatic-play':'Pragmatic Play','hacksaw-gaming':'Hacksaw Gaming','evolution':'Evolution'}
CATEGORY={'originals':'Stake Originals','slots':'Slots','live':'Live Casino'}
INTERFACE_IMAGES={
'plinko':'/assets/screens/plinko-interface.webp','mines':'/assets/screens/mines-interface.webp',
'crash':'/assets/screens/crash-interface.webp','dice':'/assets/screens/dice-interface.webp',
'keno':'/assets/screens/keno-interface.webp','limbo':'/assets/screens/limbo-interface.webp',
'sweet-bonanza':'/assets/interfaces/sweet-bonanza.webp',
'wanted-dead-or-a-wild':'/assets/interfaces/wanted-dead-or-a-wild.webp'}
CAT_LABELS={
'en':['Stake Originals','Slots','Live Casino'],'ru':['Stake Originals','Слоты','Live-казино'],'pl':['Stake Originals','Automaty','Kasyno na żywo'],'pt':['Stake Originals','Slots','Casino ao vivo'],'uk':['Stake Originals','Слоти','Live-казино'],'hi':['Stake Originals','स्लॉट','लाइव कैसीनो'],'uz':['Stake Originals','Slotlar','Jonli kazino'],'kk':['Stake Originals','Слоттар','Тікелей казино'],'tg':['Stake Originals','Слотҳо','Казинои зинда'],'de':['Stake Originals','Slots','Live-Casino'],'it':['Stake Originals','Slot','Casinò live'],'es':['Stake Originals','Tragaperras','Casino en vivo'],'tr':['Stake Originals','Slotlar','Canlı casino'],'az':['Stake Originals','Slotlar','Canlı kazino'],'hy':['Stake Originals','Սլոթեր','Ուղիղ կազինո'],'ro-MD':['Stake Originals','Sloturi','Cazinou live'],'fr':['Stake Originals','Machines à sous','Casino en direct']}
TOKEN_INFO={
'en':('Stake token: coin, network and balance are different','Stake does not publish a native casino cryptocurrency called Stake Token. The international wallet accepts specific cryptocurrencies on specific networks. Stake Cash is a separate promotional balance used by Stake.us, not a blockchain asset. Never send a coin or token merely because its name contains Stake.','Does Stake have an official crypto token?','The current official crypto guidance lists supported assets and networks but does not identify a native Stake Token. Stake Cash belongs to the separate US promotional product and is not a cryptocurrency.'),
'ru':('Stake token: монета, сеть и баланс отличаются','Stake не публикует собственную криптовалюту казино под названием Stake Token. Международный кошелёк принимает конкретные криптовалюты в конкретных сетях. Stake Cash является отдельным промобалансом Stake.us, а не блокчейн-активом. Не отправляй монету или токен только из-за слова Stake в названии.','Есть ли у Stake официальный криптотокен?','В актуальной официальной справке перечислены поддерживаемые активы и сети, но собственного Stake Token там нет. Stake Cash относится к отдельному продукту США и не является криптовалютой.'),
'pl':('Stake token: moneta, sieć i saldo to różne rzeczy','Stake nie publikuje własnej kryptowaluty kasyna o nazwie Stake Token. Portfel międzynarodowy przyjmuje określone kryptowaluty w określonych sieciach. Stake Cash to osobne saldo promocyjne Stake.us, a nie aktywo blockchain.','Czy Stake ma oficjalny token kryptowalutowy?','Aktualna oficjalna pomoc wymienia obsługiwane aktywa i sieci, ale nie wskazuje własnego Stake Token. Stake Cash należy do osobnego produktu w USA i nie jest kryptowalutą.'),
'pt':('Stake token: moeda, rede e saldo são diferentes','A Stake não publica uma criptomoeda nativa de casino chamada Stake Token. A carteira internacional aceita criptomoedas específicas em redes específicas. Stake Cash é um saldo promocional separado da Stake.us, não um ativo blockchain.','A Stake tem um token cripto oficial?','A ajuda oficial atual lista ativos e redes suportados, mas não identifica um Stake Token nativo. Stake Cash pertence ao produto promocional separado dos EUA e não é criptomoeda.'),
'uk':('Stake token: монета, мережа та баланс відрізняються','Stake не публікує власну криптовалюту казино під назвою Stake Token. Міжнародний гаманець приймає конкретні криптовалюти в конкретних мережах. Stake Cash є окремим промобалансом Stake.us, а не блокчейн-активом.','Чи має Stake офіційний криптотокен?','Актуальна офіційна довідка перелічує підтримувані активи й мережі, але власного Stake Token там немає. Stake Cash належить до окремого продукту США і не є криптовалютою.'),
'hi':('Stake token: सिक्का, नेटवर्क और बैलेंस अलग हैं','Stake, Stake Token नाम की कोई मूल कैसीनो क्रिप्टोकरेंसी प्रकाशित नहीं करता। अंतरराष्ट्रीय वॉलेट केवल तय क्रिप्टोकरेंसी और तय नेटवर्क स्वीकार करता है। Stake Cash, Stake.us का अलग प्रचार बैलेंस है, ब्लॉकचेन संपत्ति नहीं।','क्या Stake का आधिकारिक क्रिप्टो टोकन है?','मौजूदा आधिकारिक सहायता समर्थित संपत्तियाँ और नेटवर्क बताती है, लेकिन किसी मूल Stake Token को नहीं। Stake Cash अलग अमेरिकी प्रचार उत्पाद है और क्रिप्टोकरेंसी नहीं है।'),
'uz':('Stake token: tanga, tarmoq va balans boshqa tushunchalar','Stake Stake Token nomli o‘z kazino kriptovalyutasini e’lon qilmagan. Xalqaro hamyon faqat ko‘rsatilgan kriptovalyuta va tarmoqlarni qabul qiladi. Stake Cash Stake.us uchun alohida reklama balansi, blokcheyn aktivi emas.','Stake rasmiy kripto tokeniga egami?','Amaldagi rasmiy yordam qo‘llab-quvvatlanadigan aktiv va tarmoqlarni sanaydi, lekin mahalliy Stake Tokenni ko‘rsatmaydi. Stake Cash AQShdagi alohida reklama mahsuloti va kriptovalyuta emas.'),
'kk':('Stake token: монета, желі және баланс бөлек','Stake Stake Token деп аталатын жеке казино криптовалютасын жарияламайды. Халықаралық әмиян нақты криптовалюталарды нақты желілерде қабылдайды. Stake Cash Stake.us жүйесіндегі бөлек промобаланс, блокчейн активі емес.','Stake ресми криптотокені бар ма?','Қазіргі ресми анықтамада қолдау көрсетілетін активтер мен желілер бар, бірақ жеке Stake Token көрсетілмеген. Stake Cash АҚШ-тағы бөлек промоөнім және криптовалюта емес.'),
'tg':('Stake token: танга, шабака ва баланс фарқ доранд','Stake криптовалютаи худии казино бо номи Stake Token нашр намекунад. Ҳамёни байналмилалӣ танҳо дороиҳо ва шабакаҳои муайянро қабул мекунад. Stake Cash баланси алоҳидаи таблиғотии Stake.us аст, на дороии блокчейн.','Оё Stake токени расмии крипто дорад?','Роҳнамои расмӣ дороиҳо ва шабакаҳои дастгиришавандаро меорад, аммо Stake Token-и худиро нишон намедиҳад. Stake Cash маҳсулоти алоҳидаи ИМА аст ва криптовалюта нест.'),
'de':('Stake Token: Coin, Netzwerk und Guthaben sind verschieden','Stake veröffentlicht keine eigene Casino-Kryptowährung namens Stake Token. Die internationale Wallet akzeptiert bestimmte Kryptowährungen in bestimmten Netzwerken. Stake Cash ist ein separates Aktionsguthaben von Stake.us und kein Blockchain-Asset.','Hat Stake einen offiziellen Krypto-Token?','Die aktuelle offizielle Hilfe nennt unterstützte Assets und Netzwerke, aber keinen eigenen Stake Token. Stake Cash gehört zum separaten US-Aktionsprodukt und ist keine Kryptowährung.'),
'it':('Stake token: moneta, rete e saldo sono diversi','Stake non pubblica una criptovaluta nativa del casinò chiamata Stake Token. Il wallet internazionale accetta criptovalute specifiche su reti specifiche. Stake Cash è un saldo promozionale separato di Stake.us, non un asset blockchain.','Stake ha un token crypto ufficiale?','La guida ufficiale attuale elenca asset e reti supportati, ma non identifica uno Stake Token nativo. Stake Cash appartiene al prodotto promozionale separato degli USA e non è una criptovaluta.'),
'es':('Stake token: moneda, red y saldo son distintos','Stake no publica una criptomoneda nativa del casino llamada Stake Token. El monedero internacional acepta criptomonedas concretas en redes concretas. Stake Cash es un saldo promocional separado de Stake.us, no un activo blockchain.','¿Stake tiene un token cripto oficial?','La ayuda oficial actual enumera activos y redes admitidos, pero no identifica un Stake Token nativo. Stake Cash pertenece al producto promocional separado de EE. UU. y no es una criptomoneda.'),
'tr':('Stake token: coin, ağ ve bakiye farklıdır','Stake, Stake Token adlı yerel bir casino kripto parası yayımlamaz. Uluslararası cüzdan yalnızca belirli kripto paraları belirli ağlarda kabul eder. Stake Cash, Stake.us için ayrı bir promosyon bakiyesidir ve blockchain varlığı değildir.','Stake’in resmi bir kripto tokeni var mı?','Güncel resmi yardım desteklenen varlıkları ve ağları listeler, ancak yerel bir Stake Token belirtmez. Stake Cash ayrı ABD promosyon ürününe aittir ve kripto para değildir.'),
'az':('Stake token: sikkə, şəbəkə və balans fərqlidir','Stake Stake Token adlı yerli kazino kriptovalyutası dərc etmir. Beynəlxalq pulqabı yalnız müəyyən kriptovalyutaları müəyyən şəbəkələrdə qəbul edir. Stake Cash Stake.us üçün ayrıca promo balansıdır, blokçeyn aktivi deyil.','Stake-in rəsmi kripto tokeni varmı?','Cari rəsmi yardım dəstəklənən aktiv və şəbəkələri sadalayır, amma yerli Stake Token göstərmir. Stake Cash ayrıca ABŞ promo məhsuludur və kriptovalyuta deyil.'),
'hy':('Stake token. մետաղադրամը, ցանցը և հաշվեկշիռը տարբեր են','Stake-ը չի հրապարակում Stake Token անունով սեփական կազինո կրիպտոարժույթ։ Միջազգային դրամապանակն ընդունում է որոշակի կրիպտոարժույթներ որոշակի ցանցերում։ Stake Cash-ը Stake.us-ի առանձին խթանային հաշվեկշիռ է, ոչ բլոկչեյն ակտիվ։','Stake-ն ունի՞ պաշտոնական կրիպտո թոքեն։','Գործող պաշտոնական օգնությունը թվարկում է աջակցվող ակտիվներն ու ցանցերը, բայց սեփական Stake Token չի նշում։ Stake Cash-ը ԱՄՆ-ի առանձին խթանային արտադրանք է և կրիպտոարժույթ չէ։'),
'ro-MD':('Stake token: moneda, rețeaua și soldul sunt diferite','Stake nu publică o criptomonedă nativă de cazinou numită Stake Token. Portofelul internațional acceptă criptomonede precise pe rețele precise. Stake Cash este un sold promoțional separat al Stake.us, nu un activ blockchain.','Stake are un token cripto oficial?','Ajutorul oficial actual enumeră activele și rețelele acceptate, dar nu identifică un Stake Token nativ. Stake Cash aparține produsului promoțional separat din SUA și nu este criptomonedă.'),
'fr':('Stake token : monnaie, réseau et solde sont différents','Stake ne publie pas de cryptomonnaie native de casino appelée Stake Token. Le portefeuille international accepte des cryptomonnaies précises sur des réseaux précis. Stake Cash est un solde promotionnel séparé de Stake.us, pas un actif blockchain.','Stake possède-t-il un token crypto officiel ?','L’aide officielle actuelle répertorie les actifs et réseaux pris en charge, mais aucun Stake Token natif. Stake Cash appartient au produit promotionnel américain séparé et n’est pas une cryptomonnaie.')
}
NETWORK_WARNING={
'en':'Use only the asset and network currently shown in the account wallet. Supported routes, minimums and withdrawal fees can change. Check the withdrawal screen before approving a transfer; this table is not a fixed fee quote.',
'ru':'Используй только актив и сеть, которые сейчас показаны в кошельке аккаунта. Маршруты, минимумы и комиссии на вывод могут меняться. Перед подтверждением проверь экран вывода: эта таблица не является фиксированным тарифом.',
'pl':'Używaj tylko aktywa i sieci widocznych obecnie w portfelu konta. Trasy, minima i opłaty za wypłatę mogą się zmieniać. Przed zatwierdzeniem sprawdź ekran wypłaty; tabela nie jest stałym cennikiem.',
'pt':'Usa apenas o ativo e a rede mostrados na carteira da conta. Rotas, mínimos e taxas de levantamento podem mudar. Confirma o ecrã de levantamento antes da transferência; a tabela não é uma tarifa fixa.',
'uk':'Використовуй лише актив і мережу, які зараз показані в гаманці акаунта. Маршрути, мінімуми та комісії на виведення можуть змінюватися. Перед підтвердженням перевір екран виведення.',
'hi':'केवल वही संपत्ति और नेटवर्क उपयोग करें जो खाते के वॉलेट में अभी दिख रहे हैं। मार्ग, न्यूनतम राशि और निकासी शुल्क बदल सकते हैं। स्वीकृति से पहले निकासी स्क्रीन जाँचें; यह तालिका तय शुल्क नहीं है।',
'uz':'Faqat hisob hamyonida hozir ko‘rsatilgan aktiv va tarmoqdan foydalaning. Yo‘nalishlar, minimumlar va yechish to‘lovlari o‘zgarishi mumkin. Tasdiqlashdan oldin yechish oynasini tekshiring.',
'kk':'Тек аккаунт әмиянында қазір көрсетілген актив пен желіні пайдалан. Бағыттар, минимумдар және шығару комиссиялары өзгеруі мүмкін. Растау алдында шығару экранын тексер.',
'tg':'Танҳо дороӣ ва шабакаеро истифода бар, ки ҳоло дар ҳамёни ҳисоб нишон дода шудааст. Роҳҳо, минимумҳо ва ҳаққи барориш метавонанд тағйир ёбанд. Пеш аз тасдиқ экрани бароришро санҷ.',
'de':'Nutze nur Asset und Netzwerk, die aktuell in der Konto-Wallet angezeigt werden. Routen, Mindestbeträge und Auszahlungsgebühren können sich ändern. Prüfe vor der Freigabe den Auszahlungsbildschirm; die Tabelle ist kein Festpreis.',
'it':'Usa solo asset e rete mostrati al momento nel wallet dell’account. Reti, minimi e commissioni di prelievo possono cambiare. Controlla la schermata di prelievo prima di approvare; la tabella non è una tariffa fissa.',
'es':'Usa solo el activo y la red que aparecen en ese momento en el monedero de la cuenta. Las rutas, los mínimos y las comisiones de retiro pueden cambiar. Revisa la pantalla de retiro antes de aprobar.',
'tr':'Yalnızca hesap cüzdanında o anda gösterilen varlık ve ağı kullan. Yollar, minimumlar ve çekim ücretleri değişebilir. Onaylamadan önce çekim ekranını kontrol et; tablo sabit ücret değildir.',
'az':'Yalnız hesabın pulqabısında hazırda göstərilən aktiv və şəbəkədən istifadə et. Marşrutlar, minimumlar və çıxarış haqları dəyişə bilər. Təsdiqdən əvvəl çıxarış ekranını yoxla.',
'hy':'Օգտագործիր միայն այն ակտիվն ու ցանցը, որոնք տվյալ պահին ցուցադրված են հաշվի դրամապանակում։ Ուղիները, նվազագույնները և ելքի վճարները կարող են փոխվել։ Հաստատելուց առաջ ստուգիր ելքի էկրանը։',
'ro-MD':'Folosește doar activul și rețeaua afișate în acel moment în portofelul contului. Rutele, minimele și comisioanele de retragere se pot schimba. Verifică ecranul de retragere înainte de aprobare.',
'fr':'Utilise uniquement l’actif et le réseau affichés actuellement dans le portefeuille du compte. Les routes, minimums et frais de retrait peuvent changer. Vérifie l’écran de retrait avant de valider.'
}
NETWORK_HEADERS={
'en':('Asset','Networks in the current official list','Important field'),'ru':('Актив','Сети в актуальном официальном списке','Важное поле'),'pl':('Aktywo','Sieci w aktualnej oficjalnej liście','Ważne pole'),'pt':('Ativo','Redes na lista oficial atual','Campo importante'),'uk':('Актив','Мережі в актуальному офіційному списку','Важливе поле'),'hi':('संपत्ति','मौजूदा आधिकारिक सूची के नेटवर्क','महत्वपूर्ण फ़ील्ड'),'uz':('Aktiv','Joriy rasmiy ro‘yxatdagi tarmoqlar','Muhim maydon'),'kk':('Актив','Қазіргі ресми тізімдегі желілер','Маңызды өріс'),'tg':('Дороӣ','Шабакаҳои рӯйхати расмии ҷорӣ','Майдони муҳим'),'de':('Asset','Netzwerke der aktuellen offiziellen Liste','Wichtiges Feld'),'it':('Asset','Reti nell’elenco ufficiale attuale','Campo importante'),'es':('Activo','Redes en la lista oficial actual','Campo importante'),'tr':('Varlık','Güncel resmi listedeki ağlar','Önemli alan'),'az':('Aktiv','Cari rəsmi siyahıdakı şəbəkələr','Vacib sahə'),'hy':('Ակտիվ','Գործող պաշտոնական ցանկի ցանցեր','Կարևոր դաշտ'),'ro-MD':('Activ','Rețele din lista oficială actuală','Câmp important'),'fr':('Actif','Réseaux de la liste officielle actuelle','Champ important')
}
def catlabel(lang,cat):return CAT_LABELS[lang][list(CATEGORY).index(cat)]
MANIFEST=[]

def url(lang,path=''):
 return '/'+lang+'/'+(path.strip('/')+'/' if path else '')
def a(lang,path,title,cls=''):
 return f'<a class="{cls}" href="{url(lang,path)}">{E(title)}</a>'
def cta(u,label=None,cls=''):
 return f'<a class="btn {cls}" href="{E(AFF)}" rel="sponsored noopener" target="_blank">{E(label or u["register"])}</a>'
def clarity_tag():
 return '<script>(function(c,l,a,r,i,t,y){c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);})(window,document,"clarity","script","'+CLARITY_ID+'");</script>'
def heading(u,k):
 return {'fairness':'Provably Fair'}.get(k,u.get(k,k))
def language(lang,path):
 u=UI[lang]
 return '<details class="language"><summary aria-label="'+E(u['language'])+'">'+E(u['name'])+'</summary><div class="language-panel">'+''.join(f'<a href="{url(l,path)}" lang="{l}" hreflang="{l}"'+(' aria-current="true"' if l==lang else '')+'>'+E(v['name'])+'</a>' for l,v in UI.items())+'</div></details>'
def cards(lang,subset=None):
 u=UI[lang];items=GAMES if subset is None else subset
 return '<div class="games">'+''.join(f'<article class="gamecard" data-game-name="{E(name+" "+provider)}"><a class="gamecover" href="{url(lang,"casino/games/"+slug)}"><img src="/assets/games/{slug}.webp" width="300" height="400" alt="{E(name)} — {E(provider)}" loading="lazy"></a><h3>{a(lang,"casino/games/"+slug,name)}</h3><p>{E(provider)}</p>{a(lang,"casino/games/"+slug,u["details"],"textlink")}{cta(u,cls="card-cta")}</article>' for slug,name,provider,cat in items)+'</div>'
def paragraph(text):return '<p>'+E(text)+'</p>'
def detail_blocks(lang,key):
 parts=PAGES[lang][key].split('|')
 return '<div class="steps">'+''.join('<section class="step">'+paragraph(part)+'</section>' for part in parts)+'</div>'
def facts_table(lang,items):
 labels=LABELS[lang]
 display={'game':UI[lang]['game'],'provider':UI[lang]['provider']}
 rows=''.join('<tr><th>'+E(display.get(k,labels.get(k,k)))+'</th><td>'+E(str(v))+'</td></tr>' for k,v in items if v)
 return '<div class="table-wrap"><table class="facts">'+rows+'</table></div>'
def calculator(lang,odds='5'):
 l=LABELS[lang]
 return '<div class="calculator" data-calculator><h2>'+E(l['example'])+'</h2><div class="calc-grid"><label>'+E(l['stake'])+'<input type="number" min="0" step="0.01" value="20" data-stake></label><label>'+E(l['multiplier'])+'<input type="number" min="0" step="0.01" value="'+odds+'" data-multiplier></label><div><span>'+E(l['return'])+'</span><strong data-return>100.00</strong></div><div><span>'+E(l['profit'])+'</span><strong data-profit>80.00</strong></div></div></div>'
def topic(lang,key):
 u=UI[lang];t=COPY[lang]
 return f'<article class="topic"><h3>{E(heading(u,key))}</h3>{paragraph(t[key])}{a(lang,ROUTES[key],u["details"],"textlink")}{cta(u,cls="card-cta")}</article>'
def promo(lang):
 u=UI[lang]
 return '<a class="promo" href="'+E(AFF)+'" rel="sponsored noopener" target="_blank" aria-label="'+E(u['register'])+'"><img src="/assets/stake-social-preview-v2.webp" alt="Stake '+E(u['casino'])+'" width="1200" height="630" loading="lazy"></a>'
def provider_cards(lang):
 u=UI[lang]
 return '<div class="providers">'+''.join('<article class="provider">'+a(lang,'providers/'+slug,f'{name}')+f'<a href="{url(lang,"providers/"+slug)}"><img src="/assets/providers/{slug}.webp" alt="{name}" width="300" height="80" loading="lazy"></a><h3>'+E(name)+'</h3>'+paragraph(' · '.join(g[1] for g in GAMES if g[2]==name))+a(lang,'providers/'+slug,u['details'],'textlink')+'</article>' for slug,name in PROVIDERS.items())+'</div>'
def faq(lang,keys):
 u=UI[lang];t=COPY[lang]
 return '<section class="section faq"><h2>'+E(u['faq'])+'</h2>'+''.join('<details><summary>'+E(heading(u,k))+'</summary>'+paragraph(t[k])+a(lang,ROUTES[k],u['details'],'textlink')+'</details>' for k in keys)+'</section>'
def product_rail(prefix,links):
 if prefix.strip('/') in GEO:
  geo=prefix.strip('/');data=GEO[geo]
  local=''.join('<a href="'+gurl(geo,p)+'">'+E(d['h1'])+'</a>' for p,d in data['pages'].items() if p)
  return '<aside class="product-rail"><a class="rail-brand" href="'+prefix+'"><img src="/assets/stake-logo.png" alt="Stake" width="2025" height="1154"></a><div class="rail-section">'+local+'</div></aside>'
 lang=prefix.strip('/');u=UI[lang]
 return '<aside class="product-rail"><a class="rail-brand" href="'+prefix+'"><img src="/assets/stake-logo.png" alt="Stake" width="2025" height="1154"></a><div class="rail-section"><span class="rail-label">'+E(u['casino'])+'</span>'+''.join('<a href="'+prefix+path+'">'+E(label)+'</a>' for path,label in links)+'</div><div class="rail-section"><span class="rail-label">'+E(u['explore'])+'</span><a href="'+prefix+'casino/originals/">Stake Originals</a><a href="'+prefix+'casino/slots/">'+E(catlabel(lang,'slots'))+'</a><a href="'+prefix+'casino/live/">'+E(catlabel(lang,'live'))+'</a><a href="'+prefix+'sports/">'+E(u['sports'])+'</a></div><div class="rail-section rail-bottom"><a href="'+prefix+'bonus/">'+E(u['bonus'])+'</a><a href="'+prefix+'vip/">'+E(u['vip'])+'</a></div></aside>'
def header(lang,path):
 u=UI[lang]
 mobile='<details class="mobile-menu"><summary aria-label="Menu">Menu</summary><nav>'+''.join(a(lang,ROUTES[k],heading(u,k)) for k in ['casino','sports','bonus','payments','registration','login','mirror','vip','app'])+'</nav></details>'
 links=[(ROUTES[k],u[k]) for k in ['casino','sports','bonus','payments']]
 return '<a class="skip" href="#content">'+E(u['explore'])+'</a><header class="header"><div class="wrap header-inner"><a class="brand" href="'+url(lang)+'" aria-label="Stake"><img src="/assets/stake-logo.png" width="2025" height="1154" alt="Stake"></a><nav class="nav">'+''.join(a(lang,ROUTES[k],u[k]) for k in ['casino','sports','bonus','payments'])+'</nav><div class="actions">'+mobile+language(lang,path)+f'<a class="login small" href="{E(AFF)}" rel="sponsored noopener" target="_blank">{E(u["login"])}</a>'+cta(u)+'</div></div></header>'+product_rail(url(lang),links)
def footer(lang,path):
 u=UI[lang]
 groups=[['casino','high','fairness'],['sports','pulse','vip'],['registration','login','payments','mirror','app']]
 return '<footer class="footer"><div class="wrap"><div class="footer-grid"><div><a class="brand" href="'+url(lang)+'"><img src="/assets/stake-logo.png" alt="Stake" width="2025" height="1154"></a><p>stake-token.com</p></div>'+''.join('<div><h3>'+E(heading(u,g[0]))+'</h3>'+''.join(a(lang,ROUTES[k],heading(u,k)) for k in g)+'</div>' for g in groups)+'</div><div class="footer-languages">'+''.join(a(l,path,v['name']) for l,v in UI.items())+'</div></div></footer>'
def document(lang,path,title,h1,description,body,kind='WebPage',faqdata=None):
 u=UI[lang];canonical=DOMAIN+url(lang,path)
 if path:description=h1+'. '+description
 alternates=''.join(f'<link rel="alternate" hreflang="{l}" href="{DOMAIN+url(l,path)}">' for l in UI)+f'<link rel="alternate" hreflang="x-default" href="{DOMAIN+url("en",path)}">'
 for g,d in GEO.items():
  match=geo_equivalent(g,path)
  if match is not None:alternates+='<link rel="alternate" hreflang="'+d['hreflang']+'" href="'+DOMAIN+gurl(g,match)+'">'
 schema=[{'@context':'https://schema.org','@type':kind,'name':h1,'description':description,'url':canonical,'inLanguage':lang,'isPartOf':{'@type':'WebSite','name':'Stake','url':DOMAIN+url(lang)}}]
 if path:schema.append({'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Stake','item':DOMAIN+url(lang)},{'@type':'ListItem','position':2,'name':h1,'item':canonical}]})
 if faqdata:schema.append({'@context':'https://schema.org','@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':answer}} for q,answer in faqdata]})
 locales={'en':'en_US','ru':'ru_RU','pl':'pl_PL','pt':'pt_PT','uk':'uk_UA','hi':'hi_IN','uz':'uz_UZ','kk':'kk_KZ','tg':'tg_TJ','de':'de_DE','it':'it_IT','es':'es_ES','tr':'tr_TR','az':'az_AZ','hy':'hy_AM','ro-MD':'ro_MD','fr':'fr_FR'}
 og=DOMAIN+'/assets/stake-social-preview-v2.webp'
 meta=f'<title>{E(title)}</title><meta name="description" content="{E(description)}"><meta name="robots" content="index,follow,max-image-preview:large"><link rel="canonical" href="{canonical}">{alternates}<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(description)}"><meta property="og:type" content="website"><meta property="og:url" content="{canonical}"><meta property="og:site_name" content="Stake"><meta property="og:locale" content="{locales[lang]}"><meta property="og:image" content="{og}"><meta property="og:image:type" content="image/webp"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{E(u["hero"])}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(description)}"><meta name="twitter:image" content="{og}"><meta name="twitter:image:alt" content="{E(u["hero"])}">'+''.join(f'<meta property="og:locale:alternate" content="{v}">' for k,v in locales.items() if k!=lang)
 out='<!doctype html><html lang="'+lang+'"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'+meta+'<link rel="icon" href="/assets/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png"><link rel="stylesheet" href="/assets/site.css?v=mobile-hero-20261026"><script src="/assets/site.js" defer></script>'+clarity_tag()+'<script type="application/ld+json">'+json.dumps(schema,ensure_ascii=False).replace('</', '<' + chr(92) + '/')+'</script></head><body>'+header(lang,path)+'<main id="content">'+body+'</main>'+footer(lang,path)+'</body></html>'
 out=re.sub(r'<p class="source-note">.*?</p>','',out)
 out=out.replace('</body>',mobile_actions(lang)+'</body>')
 out=out.replace('—','-').replace('–','-')
 dest=OUT/lang/path/'index.html';dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(out)
 MANIFEST.append({'lang':lang,'path':path,'url':canonical,'lastmod':LASTMOD,'title':title,'h1':h1,'description':description,'file':str(dest.relative_to(OUT))})
def home(lang):
 u=UI[lang];t=COPY[lang]
 u={**u,'hero':{'en':'Stake Casino and Sports Betting','ru':'Stake: казино и ставки на спорт','pl':'Stake: kasyno i zakłady sportowe','pt':'Stake: casino e apostas desportivas','uk':'Stake: казино та ставки на спорт','hi':'Stake कैसीनो और स्पोर्ट्स बेटिंग','uz':'Stake kazino va sportga stavkalar','kk':'Stake казино және спортқа ставкалар','tg':'Stake казино ва шартҳои варзишӣ','de':'Stake Casino und Sportwetten','it':'Stake casinò e scommesse sportive','es':'Stake casino y apuestas deportivas','tr':'Stake casino ve spor bahisleri','az':'Stake kazino və idman mərcləri','hy':'Stake կազինո և սպորտային խաղադրույքներ','ro-MD':'Stake cazinou și pariuri sportive','fr':'Stake casino et paris sportifs'}[lang]}
 hero='<section class="hero"><img class="hero-art" src="/assets/screens/plinko-interface.webp" width="1194" height="685" alt="Stake Plinko — English interface" fetchpriority="high"><div class="wrap hero-copy"><h1>'+E(u['hero'])+'</h1>'+paragraph(u['intro'])+'<div class="hero-cta">'+cta(u)+a(lang,'casino/originals','Stake Originals','btn secondary')+'</div></div></section>'
 ribbon='<div class="ribbon"><nav class="wrap">'+''.join(a(lang,p,label) for p,label in [('casino/originals','Stake Originals'),('casino/slots',catlabel(lang,'slots')),('casino/live',catlabel(lang,'live')),('esports/stake-pulse','Stake Pulse'),('casino/high-stakes',u['high'])])+'</nav></div>'
 casino='<section class="section wrap"><div class="section-head"><div><h2>'+E(u['choose'])+'</h2>'+paragraph(t['casino'])+'</div>'+a(lang,'casino',u['allgames'],'textlink')+'</div><label><span class="small">'+E(u['search'])+'</span><input class="search" data-game-search type="search" placeholder="'+E(u['search'])+'"></label><span class="small muted" data-search-status role="status" aria-live="polite"></span>'+cards(lang,[g for g in GAMES if g[3]=='originals'])+'</section>'
 featured=[g for g in GAMES if g[0] in ['plinko','mines','crash','dice','keno','limbo']]
 feature='<section class="section feature"><div class="wrap"><div class="section-head"><div><p class="eyebrow">Stake Originals</p><h2>'+E(u['how'])+'</h2>'+paragraph(PAGES[lang]['casino'].split('|')[0])+'</div>'+a(lang,'casino/originals',u['details'],'textlink')+'</div><div class="screen-grid">'+''.join('<figure><a href="'+url(lang,'casino/games/'+g[0])+'"><img src="'+INTERFACE_IMAGES[g[0]]+'" alt="Stake '+E(g[1])+' — English interface" loading="lazy"></a></figure>' for g in featured)+'</div></div></section>'
 slots='<section class="section wrap"><div class="section-head"><h2>'+E(catlabel(lang,'slots'))+' & '+E(catlabel(lang,'live'))+'</h2>'+a(lang,'casino/slots',u['explore'],'textlink')+'</div>'+cards(lang,[g for g in GAMES if g[3] in ['slots','live']])+'</section>'
 sport='<section class="wrap"><div class="sport-box"><div><h2>'+E(u['sports'])+'</h2>'+paragraph(t['sports'])+a(lang,'sports',u['details'],'textlink')+'</div><div><h3>Stake Pulse</h3>'+paragraph(t['pulse'])+a(lang,'esports/stake-pulse',u['details'],'textlink')+'</div></div></section>'
 topics='<section class="section wrap"><h2>'+E(u['about'])+'</h2><div class="topic-grid">'+''.join(topic(lang,k) for k in ['registration','login','payments','bonus','vip','app','mirror','high','fairness'])+'</div></section>'
 providers='<section class="section wrap"><h2>'+E(u['provider'])+'</h2>'+provider_cards(lang)+'</section>'
 geos=geo_selector() if lang=='en' else ''
 body=hero+ribbon+geos+casino+feature+slots+sport+topics+'<section class="wrap">'+promo(lang)+'</section>'+providers+'<section class="section wrap faq"><h2>'+E(u['faq'])+'</h2>'+''.join('<details><summary>'+E(q)+'</summary>'+paragraph(ans)+'</details>' for q,ans in FAQ[lang])+'</section>'
 document(lang,'','Stake - '+u['casino']+', '+u['sports']+' & Originals',u['hero'],u['intro'],body,faqdata=FAQ[lang])
def article(lang,path,name,lead,content,image=None,faqdata=None):
 u=UI[lang]
 body='<div class="wrap"><nav class="crumb">'+a(lang,'','Stake')+' / '+E(name)+'</nav><header class="article-head"><h1>'+E(name)+'</h1>'+paragraph(lead)+'</header><div class="article-layout"><article class="article">'+content+'<div class="bottom-cta"><h2>'+E(u['register'])+'</h2>'+cta(u)+'</div></article><aside class="side">'+(f'<img src="{image}" alt="{E(name)}" width="300" height="400">' if image else '')+cta(u)+''.join(a(lang,ROUTES[k],heading(u,k)) for k in ['casino','payments','registration','vip','mirror'])+'</aside></div></div>'
 document(lang,path,name+' - Stake',name,lead,body,faqdata=faqdata)
def category_page(lang,cat):
 u=UI[lang];t=COPY[lang];items=[g for g in GAMES if g[3]==cat];labels=LABELS[lang]
 comparison=[]
 for slug,name,provider,_ in items:
  f=FACTS[slug]
  comparison.append('<tr><td>'+a(lang,'casino/games/'+slug,name)+'</td><td>'+E(provider)+'</td><td>'+E(f.get('rtp','—'))+'</td><td>'+E(f.get('field') or f.get('rows') or f.get('features') or '—')+'</td></tr>')
 table='<div class="table-wrap"><table><thead><tr><th>'+E(u['game'])+'</th><th>'+E(u['provider'])+'</th><th>RTP</th><th>'+E(labels['features'])+'</th></tr></thead><tbody>'+''.join(comparison)+'</tbody></table></div>'
 content='<h2>'+E(u['choose'])+'</h2>'+paragraph(t['casino'])+table+cards(lang,items)+'<h2>'+E(u['check'])+'</h2>'+''.join('<section class="compact-review"><h3>'+E(g[1])+'</h3><p class="insight">'+E(EXTRA[lang][GAMES.index(g)])+'</p></section>' for g in items)
 article(lang,'casino/'+cat,catlabel(lang,cat),PAGES[lang]['casino'].split('|')[0],content)
def topic_page(lang,key):
 u=UI[lang];t=COPY[lang];name=heading(u,key);labels=LABELS[lang]
 sets={'casino':['fairness','high'],'sports':['pulse','high'],'payments':['registration','login'],'registration':['login','payments'],'login':['mirror','registration'],'mirror':['login','app'],'bonus':['vip','registration'],'vip':['bonus','fairness'],'app':['login','mirror'],'pulse':['sports'],'high':['casino','fairness'],'fairness':['casino','high']}
 content=detail_blocks(lang,key)
 if key=='casino':content+='<h2>'+E(u['choose'])+'</h2>'+cards(lang)+''.join('<div class="category-link"><h3>'+E(catlabel(lang,k))+'</h3>'+a(lang,'casino/'+k,u['details'],'textlink')+'</div>' for k in CATEGORY)
 elif key=='pulse':content+='<div class="table-wrap"><table><tr><th>Stake Pulse</th><td>Beat III</td></tr><tr><th>'+E(labels['version'])+'</th><td>12–17.10.2026</td></tr><tr><th>'+E(labels['features'])+'</th><td>16 teams · 80,000 USD · CS2</td></tr></table></div>'+a(lang,'esports/stake-pulse/beat-iii-2026','Stake Pulse Beat III — 2026','textlink')
 elif key=='high':content+=calculator(lang,'5')+facts_table(lang,[(labels['example'],'20 × 5 = 100'),(labels['profit'],'100 − 20 = 80')])
 elif key=='sports':content+=calculator(lang,'2.4')+'<div class="listlinks">'+a(lang,'esports/stake-pulse','Stake Pulse','pill')+'</div>'
 elif key=='vip':content+='<h2>VIP thresholds</h2><div class="table-wrap"><table><tr><th>Bronze</th><td>10,000</td><th>Silver</th><td>50,000</td></tr><tr><th>Gold</th><td>100,000</td><th>Platinum I</th><td>250,000</td></tr><tr><th>Platinum II</th><td>500,000</td><th>Platinum III</th><td>1,000,000</td></tr><tr><th>Diamond I</th><td>25,000,000</td><th>Obsidian</th><td>1,000,000,000</td></tr></table></div>'
 elif key=='payments':
  token_title,token_copy,token_q,token_a=TOKEN_INFO[lang]
  nh=NETWORK_HEADERS[lang]
  content+='<h2>'+E(u['check'])+'</h2><div class="table-wrap" role="region" aria-label="'+E(nh[1])+'" tabindex="0"><table class="network-table"><thead><tr><th>'+E(nh[0])+'</th><th>'+E(nh[1])+'</th><th>'+E(nh[2])+'</th></tr></thead><tbody><tr><td>BTC</td><td>Bitcoin native</td><td>Wallet address</td></tr><tr><td>ETH</td><td>Ethereum ERC20, BSC BEP20</td><td>Network</td></tr><tr><td>USDT</td><td>Ethereum ERC20, BSC BEP20, Polygon, Tron TRC20, Solana</td><td>Network</td></tr><tr><td>USDC</td><td>Ethereum ERC20, BSC BEP20, Polygon, Solana</td><td>Network</td></tr><tr><td>XRP</td><td>Ripple</td><td>Destination tag</td></tr><tr><td>EOS</td><td>EOS</td><td>Memo</td></tr></tbody></table></div><p class="insight">'+E(NETWORK_WARNING[lang])+'</p><section class="token-clarity"><h2>'+E(token_title)+'</h2>'+paragraph(token_copy)+'</section><section class="faq"><h2>'+E(u['faq'])+'</h2><details><summary>'+E(token_q)+'</summary>'+paragraph(token_a)+'</details></section>'
 content+='<h2>'+E(u['related'])+'</h2><div class="listlinks">'+''.join(a(lang,ROUTES[k],heading(u,k),'pill') for k in sets[key])+'</div>'
 article(lang,ROUTES[key],('Stake '+name if 'Stake' not in name else name),t[key],content,faqdata=[TOKEN_INFO[lang][2:]] if key=='payments' else None)
def game_page(lang,g):
 slug,name,provider,cat=g;u=UI[lang];labels=LABELS[lang];copy=GAME_COPY[lang][slug];facts=FACTS[slug]
 factrows=[('game',name),('provider',provider),('rtp',facts.get('rtp')),('field',facts.get('field')),('rows',facts.get('rows')),('risk',facts.get('risk')),('mines',facts.get('mines')),('numbers',facts.get('numbers')),('draw',facts.get('draw')),('selected',facts.get('selected')),('lines',facts.get('lines')),('symbols',facts.get('symbols')),('scatter',facts.get('scatter')),('free',facts.get('free')),('multiplier',facts.get('multiplier')),('settings',facts.get('settings')),('features',facts.get('features'))]
 content='<div class="game-info"><img src="/assets/games/'+slug+'.webp" alt="'+E(name)+'" width="300" height="400"><div><h2>'+E(u['how'])+'</h2>'+paragraph(copy)+'<p class="insight">'+E(EXTRA[lang][GAMES.index(g)])+'</p></div></div>'+facts_table(lang,factrows)
 if slug in INTERFACE_IMAGES:
  content+='<figure class="interface-shot"><img src="'+INTERFACE_IMAGES[slug]+'" alt="Stake '+E(name)+' — English interface" loading="lazy"></figure>'
 if slug in ['mines','dice','limbo']:content+=calculator(lang,'2')
 content+='<section class="faq"><h2>'+E(u['faq'])+'</h2><details open><summary>'+E(name+' — '+labels['question'])+'</summary>'+paragraph(EXTRA[lang][GAMES.index(g)])+'</details></section><p class="source-note">'+E(labels['version'])+': '+f'<a href="{E(SOURCES[slug])}" rel="nofollow noopener" target="_blank">{E(labels["source"])}</a></p><h2>'+E(u['related'])+'</h2>'+cards(lang,[x for x in GAMES if x[3]==cat and x[0]!=slug][:3])
 article(lang,'casino/games/'+slug,name+': '+u['how']+' - '+provider,copy,content,'/assets/games/'+slug+'.webp')
def provider_page(lang,slug,name):
 u=UI[lang];items=[g for g in GAMES if g[2]==name];labels=LABELS[lang]
 rows=''.join('<tr><td>'+a(lang,'casino/games/'+g[0],g[1])+'</td><td>'+E(FACTS[g[0]].get('rtp','—'))+'</td><td>'+E(FACTS[g[0]].get('field') or FACTS[g[0]].get('features') or '—')+'</td></tr>' for g in items)
 lead=name+': '+', '.join(g[1] for g in items)+'. '+COPY[lang]['casino']
 content='<img class="provider-logo" src="/assets/providers/'+slug+'.webp" alt="'+E(name)+'" width="300" height="80"><h2>'+E(u['allgames'])+'</h2><div class="table-wrap"><table><tr><th>'+E(u['game'])+'</th><th>RTP</th><th>'+E(labels['features'])+'</th></tr>'+rows+'</table></div>'+cards(lang,items)+'<h2>'+E(u['check'])+'</h2><p>'+E(PAGES[lang]['casino'].split('|')[1])+'</p>'
 article(lang,'providers/'+slug,name+': '+u['provider'],lead,content)
def beat_page(lang):
 u=UI[lang];lead=PAGES[lang]['pulse'].split('|')[2]
 content=detail_blocks(lang,'pulse')+'<div class="table-wrap"><table><tr><th>Series</th><td>Stake Pulse</td></tr><tr><th>Edition</th><td>Beat III</td></tr><tr><th>Game</th><td>Counter-Strike 2</td></tr><tr><th>Date</th><td>12–17 October 2026</td></tr><tr><th>Teams</th><td>16</td></tr><tr><th>Prize pool</th><td>80,000 USD</td></tr><tr><th>Match boundary</th><td>BO3 differs from a single-map market</td></tr></table></div><h2>'+E(u['related'])+'</h2>'+a(lang,'esports/stake-pulse','Stake Pulse','textlink')
 article(lang,'esports/stake-pulse/beat-iii-2026','Stake Pulse Beat III — 2026',lead,content)

GEO_SCREENS=['plinko','mines','dice','crash','limbo','keno']
def gurl(geo,path=''):
 return '/'+geo+'/'+(path.strip('/')+'/' if path else '')
def geo_selector():
 return '<section class="geo-selector wrap"><div><h2>Stake in the USA, Canada and Australia</h2><p>Compare the US social casino, Canadian account and payment options, and Australian product availability.</p></div><div class="geo-choice-grid">'+''.join('<a class="geo-choice geo-'+slug+'" href="'+gurl(slug)+'"><img src="'+data['flag']+'" alt="'+E(data['name'])+' flag" width="96" height="52"><span><strong>'+E(data['primary'])+'</strong><small>'+E(data['name'])+'</small></span></a>' for slug,data in GEO.items())+'</div></section>'
def geo_switcher(active,path=''):
 return '<details class="country-select"><summary>'+E(GEO[active]['short'])+'</summary><div>'+''.join('<a href="'+gurl(slug,geo_equivalent(slug,path) or '')+'"'+(' aria-current="page"' if slug==active else '')+'><img src="'+data['flag']+'" alt="" width="44" height="24"><span>'+E(data['short'])+'</span></a>' for slug,data in GEO.items())+'</div></details>'
def geo_actions(geo,compact=False):
 if geo=='au':
  direct='<a class="btn'+(' small' if compact else '')+'" href="'+E(AFF)+'" rel="sponsored noopener" target="_blank">Visit Stake</a>'
  info='<a class="'+('login small' if compact else 'btn secondary')+'" href="'+gurl(geo,'availability')+'">Availability</a>'
  return info+direct if compact else direct+info
 return '<a class="login small" href="'+E(AFF)+'" rel="sponsored noopener" target="_blank">Sign in</a>'+cta(UI['en']) if compact else cta(UI['en'])+'<a class="btn secondary" href="'+gurl(geo,'games' if geo=='us' else 'casino')+'">Casino games</a>'
def geo_header(geo,path):
 data=GEO[geo]
 nav='<nav class="nav geo-nav">'+''.join('<a href="'+gurl(geo,slug)+'">'+E(label)+'</a>' for slug,label in data['nav'])+'</nav>'
 links=[(slug,label) for slug,label in data['nav']]
 langpath=geo_language_path(geo,path)
 mobile='<details class="mobile-menu"><summary aria-label="Open navigation">Menu</summary><nav>'+''.join('<a href="'+gurl(geo,p)+'">'+E(v['h1'])+'</a>' for p,v in data['pages'].items())+'</nav></details>'
 return '<a class="skip" href="#content">Skip to content</a><header class="header"><div class="wrap header-inner"><a class="brand" href="'+gurl(geo)+'" aria-label="Stake"><img src="/assets/stake-logo.png" width="2025" height="1154" alt="Stake"></a>'+nav+'<div class="actions">'+mobile+language('en',langpath)+'<a class="region-pill" href="'+gurl(geo)+'"><img src="'+data['flag']+'" alt="" width="34" height="18"><span>'+E(data['short'])+'</span></a>'+geo_actions(geo,True)+'</div></div></header>'+product_rail(gurl(geo),links)

def geo_language_path(geo,path):
 if path.startswith('casino/games/'):return path
 return {'games':'casino','availability':'registration','verification':'registration','withdrawals':'payments','support':'login'}.get(path,path)

def geo_equivalent(geo,path):
 intent='casino' if path=='games' else path
 candidate='games' if geo=='us' and intent=='casino' else intent
 return candidate if candidate in GEO[geo]['pages'] else None

def geo_alternates(geo,path):
 pairs=[(d['hreflang'],DOMAIN+gurl(g,p)) for g,d in GEO.items() if (p:=geo_equivalent(g,path)) is not None]
 base='casino' if path=='games' else path
 generic=base in ['',*ROUTES.values(),*['casino/'+c for c in CATEGORY]] or base.startswith('casino/games/')
 if generic:pairs.extend((l,DOMAIN+url(l,base)) for l in UI)
 default=DOMAIN+url('en',base) if generic else pairs[0][1]
 return ''.join('<link rel="alternate" hreflang="'+lang+'" href="'+href+'">' for lang,href in pairs)+'<link rel="alternate" hreflang="x-default" href="'+default+'">'

def mobile_actions(lang,geo=None):
 u=UI[lang]
 if geo=='au':return '<nav class="mobile-actions" aria-label="Australia access information"><a class="btn secondary" href="'+gurl('au','availability')+'">Availability</a><a class="btn" href="'+E(AFF)+'" rel="sponsored noopener" target="_blank">Visit Stake</a></nav>'
 return '<nav class="mobile-actions" aria-label="'+E(u['login'])+' / '+E(u['register'])+'"><a class="btn secondary" href="'+E(AFF)+'" rel="sponsored noopener" target="_blank">'+E(u['login'])+'</a>'+cta(u)+'</nav>'
def geo_footer(geo,path):
 data=GEO[geo]
 return '<footer class="footer geo-footer"><div class="wrap"><div class="footer-grid"><div><a class="brand" href="'+gurl(geo)+'"><img src="/assets/stake-logo.png" alt="Stake" width="2025" height="1154"></a><p>stake-token.com</p></div><div><h3>'+E(data['primary'])+'</h3>'+''.join('<a href="'+gurl(geo,slug)+'">'+E(label)+'</a>' for slug,label in data['nav'])+'</div><div><h3>Account and payments</h3>'+''.join('<a href="'+gurl(geo,p)+'">'+E(v['h1'])+'</a>' for p,v in data['pages'].items() if p in ['registration','verification','withdrawals','support','availability'])+'</div><div><h3>Countries</h3>'+''.join('<a href="'+gurl(slug)+'">'+E(item['primary'])+'</a>' for slug,item in GEO.items())+'</div></div>'+geo_switcher(geo,path)+'</div></footer>'+mobile_actions('en',geo)
def geo_document(geo,path,page,body):
 data=GEO[geo];canonical=DOMAIN+gurl(geo,path)
 alternates=geo_alternates(geo,path)
 schema=[{'@context':'https://schema.org','@type':'WebPage','name':page['h1'],'description':page['description'],'url':canonical,'inLanguage':data['hreflang'],'isPartOf':{'@type':'WebSite','name':'Stake','url':DOMAIN+'/en/'}},{'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':data['primary'],'item':DOMAIN+gurl(geo)},{'@type':'ListItem','position':2,'name':page['h1'],'item':canonical}]}]
 schema[0]['spatialCoverage']={'@type':'Country','name':data['name']}
 if page.get('faq'):
  schema.append({'@context':'https://schema.org','@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':answer}} for q,answer in page['faq']]})
 og=DOMAIN+'/assets/stake-social-preview-v2.webp'
 meta='<title>'+E(page['title'])+'</title><meta name="description" content="'+E(page['description'])+'"><meta name="robots" content="index,follow,max-image-preview:large"><link rel="canonical" href="'+canonical+'">'+alternates+'<meta property="og:title" content="'+E(page['title'])+'"><meta property="og:description" content="'+E(page['description'])+'"><meta property="og:type" content="website"><meta property="og:url" content="'+canonical+'"><meta property="og:site_name" content="Stake"><meta property="og:locale" content="'+data['hreflang'].replace('-','_')+'"><meta property="og:image" content="'+og+'"><meta property="og:image:type" content="image/webp"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="'+E(page['h1'])+'"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="'+E(page['title'])+'"><meta name="twitter:description" content="'+E(page['description'])+'"><meta name="twitter:image" content="'+og+'"><meta name="twitter:image:alt" content="'+E(page['h1'])+'">'
 out='<!doctype html><html lang="'+data['hreflang']+'"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'+meta+'<link rel="icon" href="/assets/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png"><link rel="stylesheet" href="/assets/site.css?v=mobile-hero-20261026"><script src="/assets/site.js" defer></script>'+clarity_tag()+'<script type="application/ld+json">'+json.dumps(schema,ensure_ascii=False).replace('</','<'+chr(92)+'/')+'</script></head><body class="geo-document geo-'+geo+'">'+geo_header(geo,path)+'<main id="content">'+body+'</main>'+geo_footer(geo,path)+'</body></html>'
 out=out.replace('—','-').replace('–','-')
 dest=OUT/geo/path/'index.html';dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(out)
 MANIFEST.append({'lang':data['hreflang'],'cluster':'geo','geo':geo,'path':path,'url':canonical,'lastmod':LASTMOD,'title':page['title'],'h1':page['h1'],'description':page['description'],'file':str(dest.relative_to(OUT))})
def geo_page(geo,path,page):
 data=GEO[geo]
 if path=='payments' and TOKEN_INFO['en'][2] not in [q for q,_ in page.get('faq',[])]:
  page={**page,'faq':[ *page.get('faq',[]), (TOKEN_INFO['en'][2],TOKEN_INFO['en'][3]) ]}
 catalogue='games' if geo=='us' else 'casino'
 crumb='<nav class="wrap crumb" aria-label="Breadcrumb"><a href="'+gurl(geo)+'">'+E(data['primary'])+'</a>'+(' / '+E(page['h1']) if path else '')+'</nav>'
 hero=crumb+'<section class="geo-hero geo-editorial-hero"><div class="wrap geo-hero-copy"><div class="geo-kicker"><img src="'+data['flag']+'" alt="'+E(data['name'])+' flag" width="72" height="39"><span>'+E(data['name'])+'</span></div><h1>'+E(page['h1'])+'</h1>'+paragraph(page['lead'])+'<div class="hero-cta">'+geo_actions(geo)+'</div></div></section>'
 nav='<nav class="geo-toc wrap" aria-label="On this page">'+''.join('<a href="#section-'+str(i)+'">'+E(title)+'</a>' for i,(title,_) in enumerate(page['sections']))+'</nav>'
 blocks=[]
 for i,(title,copy) in enumerate(page['sections']):
  block='<section id="section-'+str(i)+'"><h2>'+E(title)+'</h2>'+paragraph(copy)
  if not path and i<len(GEO_SCREENS):
   slug=GEO_SCREENS[i]
   block+='<figure class="interface-shot"><a href="'+url('en','casino/games/'+slug)+'"><img src="'+INTERFACE_IMAGES[slug]+'" alt="Stake '+slug.title()+' game controls in English" width="1194" height="685" loading="lazy"></a></figure>'
  if i in [2,6]:block+='<div class="context-cta">'+geo_actions(geo)+'</div>'
  block+='</section>';blocks.append(block)
 contents=''.join(blocks)
 if page.get('table'):
  rows=page['table'];contents+='<section><h2>'+E(page['table_title'])+'</h2><div class="table-wrap"><table><thead><tr>'+''.join('<th scope="col">'+E(x)+'</th>' for x in rows[0])+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+E(x)+'</td>' for x in row)+'</tr>' for row in rows[1:])+'</tbody></table></div></section>'
 if page.get('facts'):contents+=facts_table('en',page['facts'])
 if path=='payments':
  token_title,token_copy,_,_=TOKEN_INFO['en']
  contents+='<section><h2>Cryptocurrency networks and changing fees</h2><div class="table-wrap" role="region" aria-label="Networks in the current official list" tabindex="0"><table class="network-table"><thead><tr><th>Asset</th><th>Networks in the current official list</th><th>Important field</th></tr></thead><tbody><tr><td>BTC</td><td>Bitcoin native</td><td>Wallet address</td></tr><tr><td>ETH</td><td>Ethereum ERC20, BSC BEP20</td><td>Network</td></tr><tr><td>USDT</td><td>Ethereum ERC20, BSC BEP20, Polygon, Tron TRC20, Solana</td><td>Network</td></tr><tr><td>USDC</td><td>Ethereum ERC20, BSC BEP20, Polygon, Solana</td><td>Network</td></tr><tr><td>XRP</td><td>Ripple</td><td>Destination tag</td></tr><tr><td>EOS</td><td>EOS</td><td>Memo</td></tr></tbody></table></div><p class="insight">'+E(NETWORK_WARNING['en'])+'</p></section><section class="token-clarity"><h2>'+E(token_title)+'</h2>'+paragraph(token_copy)+'</section>'
 if path:
  shot=page.get('game',GEO_SCREENS[list(data['pages']).index(path)%len(GEO_SCREENS)])
  contents+='<figure class="interface-shot"><a href="'+url('en','casino/games/'+shot)+'"><img src="'+INTERFACE_IMAGES[shot]+'" alt="Stake '+E(shot.title())+' English game interface" width="1194" height="685" loading="lazy"></a></figure>'
 sidebar='<aside><a class="brand" href="'+gurl(geo)+'"><img src="/assets/stake-logo.png" alt="Stake" width="2025" height="1154"></a><nav>'+''.join('<a href="'+gurl(geo,p)+'">'+E(v['h1'])+'</a>' for p,v in data['pages'].items() if p and not p.startswith('casino/games/') and p!=path)+'</nav>'+geo_switcher(geo,path)+geo_actions(geo)+'</aside>'
 sections='<section class="section wrap geo-copy"><div class="geo-copy-main">'+contents+'</div>'+sidebar+'</section>'
 screens=''
 if not path or path==catalogue:
  screens='<section class="section wrap"><h2>Stake Originals games</h2><div class="games">'+''.join('<article class="gamecard"><a class="gamecover" href="'+url('en','casino/games/'+slug)+'"><img src="/assets/games/'+slug+'.webp" alt="Stake '+slug.title()+'" width="300" height="400" loading="lazy"></a><h3><a href="'+url('en','casino/games/'+slug)+'">'+slug.title()+'</a></h3>'+('<a class="textlink" href="'+url('en','casino/games/'+slug)+'">Game guide</a>' if geo=='au' else cta(UI['en'],cls='card-cta'))+'</article>' for slug in GEO_SCREENS)+'</div></section>'
 related='<section class="section wrap"><h2>Account, games and payments</h2><div class="geo-card-grid">'+''.join('<a href="'+gurl(geo,p)+'"><span>'+E(v['h1'])+'</span></a>' for p,v in data['pages'].items() if p and p!=path and not p.startswith('casino/games/'))+'</div></section>'
 faq=''
 if page.get('faq'):
  faq='<section class="section wrap faq"><h2>Questions about '+E(data['primary'])+'</h2>'+''.join('<details><summary>'+E(q)+'</summary>'+paragraph(a)+'</details>' for q,a in page['faq'])+'</section>'
 geo_document(geo,path,page,hero+nav+sections+screens+related+faq)

def main():
 if OUT.exists():shutil.rmtree(OUT)
 OUT.mkdir();shutil.copytree(ROOT/'public',OUT,dirs_exist_ok=True)
 for lang in UI:
  home(lang)
  for key in ROUTES:topic_page(lang,key)
  for cat in CATEGORY:category_page(lang,cat)
  for g in GAMES:game_page(lang,g)
  for slug,name in PROVIDERS.items():provider_page(lang,slug,name)
  beat_page(lang)
 for geo,data in GEO.items():
  for path,page in data['pages'].items():geo_page(geo,path,page)
 urls=[x['url'] for x in MANIFEST]
 sitemap='<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+E(x)+'</loc><lastmod>'+LASTMOD+'</lastmod></url>' for x in urls)+'</urlset>'
 (OUT/'sitemap.xml').write_text(sitemap)
 (OUT/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+DOMAIN+'/sitemap.xml\n')
 llms='''# stake-token.com

> A multilingual reference to Stake casino games, sports, account access and cryptocurrency payment checks, with separate United States, Canada and Australia sections.

## Important scope

- The name stake-token.com does not identify or issue a cryptocurrency.
- The current official payment guidance lists supported cryptocurrencies and blockchain networks, but it does not identify a native casino coin called Stake Token.
- Stake Cash is a promotional balance of the separate Stake.us social-casino product, not a blockchain token.
- Networks, withdrawal minimums and fees can change. The current account wallet and withdrawal screen are the final checks before a transfer.
- Availability and account eligibility depend on the country and current product terms.

## Primary pages

- [English home](https://stake-token.com/en/)
- [Casino catalogue](https://stake-token.com/en/casino/)
- [Stake Originals](https://stake-token.com/en/casino/originals/)
- [Sports betting](https://stake-token.com/en/sports/)
- [Crypto payments and networks](https://stake-token.com/en/payments/)
- [Account registration](https://stake-token.com/en/registration/)
- [Account login](https://stake-token.com/en/login/)
- [Promotions and eligibility](https://stake-token.com/en/bonus/)
- [VIP levels](https://stake-token.com/en/vip/)
- [Provably fair games](https://stake-token.com/en/casino/provably-fair/)

## Regional sections

- [Stake Casino USA](https://stake-token.com/us/)
- [Stake Canada Casino](https://stake-token.com/ca/)
- [Stake Casino Australia availability](https://stake-token.com/au/)

## Languages

English, Russian, Polish, Portuguese, Ukrainian, Hindi, Uzbek, Kazakh, Tajik, German, Italian, Spanish, Turkish, Azerbaijani, Armenian, Romanian for Moldova and French.

## Machine-readable discovery

- [XML sitemap](https://stake-token.com/sitemap.xml)
- [Robots policy](https://stake-token.com/robots.txt)

Last content update: 2026-10-29
'''
 (OUT/'llms.txt').write_text(llms)
 root='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,follow"><title>Stake</title><script>const supported='''+json.dumps(list(UI))+''';let locale='en';for(const raw of navigator.languages||[navigator.language]){let l=raw.toLowerCase();if(l==='en-us'){locale='us';break;}if(l==='en-ca'){locale='ca';break;}if(l==='en-au'){locale='au';break;}if(l.startsWith('ro')){locale='ro-MD';break;}let found=supported.find(x=>x.toLowerCase()===l)||supported.find(x=>x===l.split('-')[0]);if(found){locale=found;break;}}location.replace('/'+locale+'/');</script></head><body><a href="/en/">Stake</a></body></html>'''
 (OUT/'index.html').write_text(root)
 (OUT/'404.html').write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex"><title>404 | Stake</title></head><body><h1>404</h1><a href="/en/">Stake</a></body></html>')
 (ROOT/'research/url-manifest.json').write_text(json.dumps(MANIFEST,ensure_ascii=False,indent=2))
 print(f'Built {len(MANIFEST)} localized pages across {len(UI)} locales')
if __name__=='__main__':main()


