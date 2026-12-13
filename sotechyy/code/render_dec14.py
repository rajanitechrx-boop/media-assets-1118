# render_dec14.py : 14-15 Dec (8 posts, 7 slides each). Content only; helpers are loaded from render_dec11.py (BB/AE/PE/CH/FC/SP) and render_dec13.py (PH/am).
# usage (from repo root): python3 sotechyy/code/render_dec14.py <outdir> [repo_root]
import asyncio, os, sys
from playwright.async_api import async_playwright
from PIL import Image

OUT = sys.argv[1]; REPO = sys.argv[2] if len(sys.argv) > 2 else '.'
HERE = os.path.dirname(os.path.abspath(__file__))
def load(name, cut):
    ns = {}; exec(open(os.path.join(HERE, name), encoding='utf-8').read().split(cut)[0], ns); return ns
A = load('render_dec11.py', '# =================== Q1')
B = load('render_dec13.py', '# =================== A (12 Dec')
globals().update({k: v for k, v in A.items() if not k.startswith('__') and k not in ('OUT', 'REPO')})
EDU = FOOT_EDU

def vc(b, gap=40): return col(b, 150, 1060, gap)

# ============ d14hike (Mon 10:30) BB : lifestyle creep ============
bb(1, vc(t('तनख़्वाह बढ़ी, ख़ुशी हुई... और फिर?', 44, G, 600) + head(f'सैलरी {y("₹5,000")} बढ़ी, फिर भी बचत वही {y("₹3,000")}?', 84) + t('ये कहानी बहुत घरों की है →', 40, G), 52))
bb(2, vc(t('hike से पहले (उदाहरण)', 40, Y, 700) + stack(bbrow('सैलरी', '₹30,000'), bbrow('महीने का ख़र्च', '₹27,000'), bbrow('बचत', '₹3,000'), gap=18)))
bb(3, vc(t('hike के 3 महीने बाद', 40, Y, 700) + stack(bbrow('सैलरी', '₹35,000'), bbrow('महीने का ख़र्च', '₹32,000'), bbrow('बचत', '₹3,000'), gap=18) + t('बाहर खाना थोड़ा ज़्यादा, नया प्लान, एक नई EMI... ख़र्च भी साथ बढ़ गया। इसे lifestyle creep कहते हैं।', 36, G)))
bb(4, vc(head(f'{y("आधा-आधा")} नियम', 80) + calc('बढ़े हुए ₹5,000 का आधा', 'हर महीने सीधे बचत में', '₹2,500') + t('बाक़ी आधा ख़ुशी से ख़र्च करो, बिना guilt के।', 38, G), 44))
bb(5, vc(t('अब तस्वीर (उदाहरण)', 40, Y, 700) + stack(bbrow('सैलरी', '₹35,000'), bbrow('महीने का ख़र्च', '₹29,500'), bbrow('बचत', '₹5,500'), gap=18) + t('सिर्फ़ ये extra ₹2,500: साल में ₹30,000, 5 साल में ₹1,50,000 (बिना कोई रिटर्न जोड़े)।', 36, G)))
bb(6, vc(head(f'hike वाले महीने {y("3 काम")}', 74) + stack(kr('1', 'सैलरी आते ही बचत वाले खाते में auto-transfer लगाओ'), kr('2', 'नई EMI लेने से पहले 30 दिन रुको'), kr('3', 'साल में एक बार पूरे ख़र्च की list देखो'), gap=22), 48))
bb(7, col(head(f'ये अपने {y("family group")} में भेजो', 70) + fam() + YR('आपकी पिछली hike का पैसा कहाँ गया? कमेंट में बताओ।', 38) + t(EDU + ' सारी रक़म उदाहरण हैं।', 26, '#8d8d94'), 120, 1110, 36))
mv('bb', 'd14hike')

# ============ d14note (Mon 16:30) PE : viral new currency note claim ============
L = 'FACT CHECK'
def pc(x, fs=42): return f'<div style="background:#fff;border-radius:26px;padding:30px 34px;font-size:{fs}px;font-weight:600;line-height:1.55">{x}</div>'
def prow(k, x, c=COR, fs=39): return row(k, x, '#fff', c, '#fff', PI, fs)
pe2(1, pcol(f'<div style="font-size:150px;line-height:1">📰</div>' + head(f'घर में रखे {sp("₹5,000",COR)} के नोट बदलने पड़ेंगे?', 82) + t('वायरल “नए नोट” वाले वीडियो का सच →', 42), 44), L)
pe2(2, pcol(head('क्या वायरल हो रहा है?', 68) + pc('सोशल मीडिया पर “नए डिज़ाइन वाले नोट” की तस्वीरें और वीडियो घूम रहे हैं') + pc('दावा: नोटों के नए डिज़ाइन और नए मूल्य आने वाले हैं')), L)
pe2(3, pcol(head(f'सच: {sp("कोई ऐलान नहीं",COR)} हुआ', 70) + pc('PIB Fact Check और RBI ने कहा है कि नए नोट के डिज़ाइन या नए मूल्य की कोई घोषणा नहीं हुई है') + pc('यानी इस वीडियो के आधार पर कुछ बदलवाने या भरने की ज़रूरत नहीं') + t('स्रोत: PIB Fact Check / RBI (IANS रिपोर्ट, 11 दिसंबर 2026)', 27, '#8a7f6b')), L)
pe2(4, pcol(head(f'ठग ऐसी अफ़वाह का {sp("फ़ायदा",COR)} उठा सकते हैं', 62) + t('ऐसे message से सावधान (उदाहरण):', 34) + stack(prow('✕', '“पुराने नोट बदल देंगे, पहले fee भेजो”'), prow('✕', '“नया नोट पाने के लिए इस link पर form भरो”'), prow('✕', '“बैंक से बोल रहे हैं, OTP बताइए”'), gap=20), 28), L)
pe2(5, pcol(head(f'ख़बर {sp("कैसे जाँचें",COR)}?', 70) + stack(prow('1', 'RBI की site rbi.org.in देखो'), prow('2', 'PIB Fact Check के official handle देखो'), prow('3', 'जाँचे बिना forward मत करो'), gap=22)), L)
pe2(6, pcol(head(f'पैसा या OTP {sp("चला गया",COR)}?', 70) + stack(prow('1', 'तुरंत 1930 पर call करो'), prow('2', 'cybercrime.gov.in पर report करो'), prow('3', 'बैंक को बताकर card या UPI block करवाओ'), gap=22) + t('जितनी जल्दी, उतना अच्छा।', 36)), L)
pe2(7, pcol(head(f'ये अपने {sp("family group",COR)} में भेजें', 66) + fam(860) + YR('क्या आपके ग्रुप में भी ऐसा वीडियो आया? कमेंट में बताएँ।', 38) + t(EDU + ' हम RBI, PIB या सरकार से जुड़े नहीं हैं।', 26, '#8a7f6b'), 28), L)
mv('pe', 'd14note')

# ============ d14loan (Mon 20:30) SP face_84 : home loan interest ============
BL_, CL, ML, AL, SL = '#0E4D4A', '#17655F', '#9fd3cc', '#FFD35C', '#d3efeb'
def sl(i, body): spx('d14loan', i, body, BL_, ML, AL)
def yl(x): return f'<span style="color:{AL}">{x}</span>'
F84 = b64f('faces/cutouts/face_84_close_blackembroid.png')
cover_sp('d14loan', F84, BL_, f'₹30 लाख का लोन,<br>ब्याज {yl("₹34.8 लाख?")}<br><span style="font-size:36px;font-weight:600;color:{SL}">उदाहरण: 9% सालाना, 20 साल</span>', AL)
sl(2, spcol(head(f'पहले {yl("हिसाब")} देखो', 72) + scard('लोन ₹30 लाख · 9% floating · 20 साल', CL) + samt('EMI', '₹26,992', 'हर महीने', CL, AL, BL_, SL) + samt('ब्याज', '₹34.8 लाख', '20 साल में कुल', CL, AL, BL_, SL) + samt('कुल', '₹64.8 लाख', 'बैंक को वापस', CL, AL, BL_, SL) + f'<div style="font-size:29px;color:{ML}">मान लिया है कि rate पूरे समय 9% ही रहे।</div>'))
sl(3, spcol(f'<div style="color:{AL};font-size:40px;font-weight:700">तरीक़ा 1</div>' + head(f'साल में {yl("1 extra EMI")}', 68) + scard('हर साल के अंत में ₹26,992 सीधे principal में।', CL) + samt('समय', '16 साल 7 महीने', '20 साल की जगह', CL, AL, BL_, SL) + samt('बचत', '≈ ₹7 लाख', 'ब्याज में (ब्याज ≈ ₹27.8 लाख)', CL, AL, BL_, SL)))
sl(4, spcol(f'<div style="color:{AL};font-size:40px;font-weight:700">तरीक़ा 2</div>' + head(f'हर साल EMI {yl("5% बढ़ाओ")}', 68) + scard('पहले साल ₹26,992, दूसरे साल लगभग ₹28,342, ऐसे आगे।', CL, 41) + samt('समय', '12 साल 1 महीना', '20 साल की जगह', CL, AL, BL_, SL) + samt('बचत', '≈ ₹12.9 लाख', 'ब्याज में (ब्याज ≈ ₹21.9 लाख)', CL, AL, BL_, SL)))
sl(5, spcol(head(f'एक नज़र में {yl("कुल ब्याज")}', 66) + samt('₹34.8 L', 'कुछ extra नहीं', '20 साल', CL, AL, BL_, SL, 40) + samt('₹27.8 L', '+1 EMI हर साल', '16 साल 7 महीने', CL, AL, BL_, SL, 40) + samt('₹21.9 L', 'EMI हर साल 5% ज़्यादा', '12 साल 1 महीना', CL, AL, BL_, SL, 40) + samt('₹17.6 L', 'EMI हर साल 10% ज़्यादा', '9 साल 6 महीने', CL, AL, BL_, SL, 40) + f'<div style="font-size:29px;color:{ML}">पहले emergency fund रखो, फिर extra भुगतान।</div>', gap=24))
sl(6, spcol(head(f'बैंक से ये {yl("3 सवाल")}', 70) + scard('1. part-prepayment पर कोई charge है?', CL, 42) + scard('2. क्या मैं हर साल EMI बढ़ा सकता/सकती हूँ?', CL, 42) + scard('3. extra पैसा देने पर EMI घटेगी या साल?', CL, 42) + f'<div style="font-size:30px;color:{SL};line-height:1.55">RBI के नियम के अनुसार individuals के floating-rate (non-business) लोन पर prepayment charge नहीं लगता। Fixed rate में अलग हो सकता है।</div>'))
sl(7, spcol(head(f'ये अपने {yl("family group")} में भेजें', 70) + f'<div style="background:{AL};color:{BL_};border-radius:34px;padding:34px 40px;font-size:42px;font-weight:800;line-height:1.45">घर में कोई लोन चल रहा है? कितने साल बाक़ी हैं? कमेंट में बताएँ।</div>' + f'<div style="font-size:28px;color:{SL};line-height:1.6">{EDU}। सारे आँकड़े हमारी गणना के उदाहरण हैं। असली rate बदल सकता है, अपने बैंक से पूछें।</div>'))

# ============ d14sim (Mon 23:00) AE : SIM binding update + scam ============
def okrow(k, x, kbg='#2A9D8F', fs=40): return row(k, x, '#1b2850', kbg, '#fff', '#fff', fs)
ae(1, col(f'<div style="font-size:160px;line-height:1">📱</div>' + head(f'“SIM verify करो वरना WhatsApp बंद”: एक क्लिक और {sp("₹20,000",RD)} गए?', 68) + t('पहले असली नियम जानो →', 40, LB) + t('₹20,000 सिर्फ़ उदाहरण है', 28, '#8d9ac0'), 150, 1070, 40), '⚠ ज़रूरी अपडेट')
ae(2, col(head(f'{sp("SIM binding",Y)} क्या है?', 70) + box('App उसी SIM से जुड़ा रहे जिस नंबर से आपने account बनाया है') + box('मक़सद: निकाली या बंद हुई SIM वाले accounts से होने वाली ठगी रोकना'), 150, 1070, 36), 'आसान भाषा में')
ae(3, col(head(f'10 दिसंबर को {sp("क्या बदला",Y)}', 70) + box('1 जनवरी से अचानक बंद होने वाली सख़्त तारीख़ हटाई गई', 41) + box('31 दिसंबर तक app चला रहे users के लिए नियम धीरे-धीरे लागू होगा', 41) + box('Companies को SIM binding 31 दिसंबर तक लागू करनी ही है', 41) + t('स्रोत: संचार मंत्रालय के बयान पर आधारित समाचार रिपोर्ट, 10-11 Dec 2026', 27, '#8d9ac0'), 150, 1070, 28), 'नई ख़बर')
ae(4, col(head(f'आज ही {sp("ये देखो",Y)}', 72) + stack(okrow('✓', 'जिस नंबर पर WhatsApp है, वो SIM चालू रखो'), okrow('✓', 'मम्मी-पापा के फ़ोन में भी यही जाँचो'), okrow('✓', 'पुराना नंबर बंद है तो app में नया नंबर डालो'), gap=24), 150, 1070, 44), 'तैयारी')
ae(5, col(head(f'इसी बहाने {sp("ठगी",RD)} से बचो', 70) + stack(okrow('✕', '“SIM verify” वाले link पर click मत करो', RD), okrow('✕', 'WhatsApp का 6 अंकों वाला code किसी को मत बताओ', RD), okrow('✕', 'किसी के कहने पर screen-share app install मत करो', RD), gap=24), 150, 1070, 44), 'गलती मत करो')
ae(6, col(head(f'और {sp("पक्का",Y)} करो', 72) + stack(okrow('1', 'WhatsApp में Two-step verification चालू करो: Settings > Account', RD, 38), okrow('2', 'पैसे कट जाएँ तो तुरंत 1930 पर call करो', RD), okrow('3', 'cybercrime.gov.in पर report करो', RD), gap=26), 150, 1070, 44), 'सुरक्षा')
ae(7, col(head(f'ये अपने {sp("family group",Y)} में भेजो', 66) + fam() + f'<div style="background:{Y};color:{NAVY};border-radius:32px;padding:30px 36px;font-size:40px;font-weight:800;line-height:1.5">आपके घर में ऐसा “verify” वाला message किसे आया? कमेंट में बताओ।</div>'
    + t(EDU + ' ₹20,000 सिर्फ़ उदाहरण है। नियम आगे बदल सकते हैं।', 26, '#8d9ac0'), 120, 1110, 30), 'SHARE करो')
mv('ae', 'd14sim')

# ============ d15gold (Tue 16:30) CH : US rate and gold ============
LG_ = 'सोना और ब्याज'
def chc(i, body, src=''): ch2(i, body, LG_, src)
chc(1, head(f'शादी के लिए {sp("₹1 लाख",BL)} का सोना लेना है?', 76) + card('अमेरिका का एक फ़ैसला भी भाव पर असर डाल सकता है', '#FFF3C4') + stack(card('US में ब्याज ↑', '#EAF0FE'), card('डॉलर और निवेशक', '#EAF0FE'), card('आपका सोने का भाव', '#EAF0FE'), gap=14) + t('कैसे? आसान भाषा में →', 36, BL, 700))
chc(2, head('9 दिसंबर को क्या हुआ?', 66) + card('US Federal Reserve ने अपनी ब्याज दर 0.25% बढ़ाई') + bar('पहले', '3.75% से 4%', 640, '#94a3b8') + bar('अब', '4% से 4.25%', 700, BL) + t('सभी 12 वोट बढ़ाने के पक्ष में।', 34), 'स्रोत: federalreserve.gov, FOMC statement, 9 दिसंबर 2026')
chc(3, head(f'सोना {sp("ब्याज नहीं",OR)} देता', 68) + bar('सोना रखने पर ब्याज', '₹0', 40, OR) + bar('जमा या बॉन्ड पर', 'ब्याज मिलता है', 640, GR) + card('अमेरिका में ब्याज बढ़े तो कई निवेशक ब्याज वाली जगह की तरफ़ जाते हैं। इससे सोने पर दबाव आ सकता है।', fs=38) + t('हमेशा ऐसा ही हो, ज़रूरी नहीं।', 34, OR, 700))
chc(4, head(f'भारत में {sp("रुपया",BL)} भी मायने रखता है', 62) + stack(card('अंतरराष्ट्रीय भाव (डॉलर में)', '#EAF0FE', fs=38), card('× डॉलर का रुपये में भाव', '#EAF0FE', fs=38), card('+ import duty और GST', '#EAF0FE', fs=38), gap=14) + card('उदाहरण: डॉलर वाला भाव वही रहे और डॉलर 2% महँगा हो, तो ₹1,00,000 का सोना लगभग ₹1,02,000 का।', '#FFF3C4', fs=36), 'मोटा गणित, सिर्फ़ समझाने के लिए')
chc(5, head('और भी वजहें', 68) + stack(card('दुनिया में तनाव और अनिश्चितता'), card('देशों के central banks की ख़रीद'), card('शादी और त्योहार की माँग'), card('टैक्स और duty के फ़ैसले'), gap=18) + t('इसलिए एक ख़बर से भाव का अंदाज़ा नहीं लगता।', 34, BL, 700))
chc(6, head(f'ख़रीदने से पहले {sp("3 check",GR)}', 68) + stack(card('1. BIS hallmark और HUID देखो'), card('2. bill में वज़न, purity, making charge और GST अलग-अलग लिखे हों'), card('3. एक दिन की ख़बर पर जल्दबाज़ी नहीं'), gap=22))
chc(7, head(f'ये अपने {sp("family group",BL)} में भेजें', 68) + fam(880) + card('घर में अगली सोने की ख़रीद कब है? कमेंट में बताएँ।', '#FFF3C4') + t(EDU + '। भाव का कोई अनुमान नहीं, ख़रीदने या बेचने की सलाह नहीं।', 28, '#667085'))
mv('ch', 'd15gold')

# ============ d15dost (Tue 20:30) FC : two friends timeline (E17) ============
def who(n, a, b, c='#FFC93C'): return f'<div style="background:#1A1A20;border-left:14px solid {c};border-radius:30px;padding:28px 36px"><div style="font-size:40px;font-weight:800;color:{c}">{n}</div><div style="font-size:66px;font-weight:800;line-height:1.35">{a}</div><div style="font-size:33px;font-weight:500;line-height:1.5;color:#c4c4cb">{b}</div></div>'
BLU = '#6EC6FF'
fcs(1, 'shock', 'सैलरी एक जैसी: ₹28,000', f'30 साल बाद एक के पास {y("₹70 लाख")}, दूसरे के पास {y("₹20 लाख")}?', t('फ़र्क़ सिर्फ़ शुरुआत का था →', 40, G) + t('12% रिटर्न मानकर, गारंटी नहीं', 28, '#77777f'), 68)
fcs(2, 'smile', 'उम्र 22', f'दो दोस्त, {y("दो रास्ते")}', who('नेहा', '₹2,000 SIP', 'हर महीने, पहली सैलरी से') + who('अमन', '₹60,000 फ़ोन', 'EMI ₹2,938 × 24 महीने = ₹70,507 (16% उदाहरण)', BLU))
fcs(3, 'think', 'उम्र 32', f'10 साल {y("बाद")}', who('नेहा', '≈ ₹4.6 लाख', 'SIP चलती रही') + who('अमन', '₹0', 'हर 2-3 साल नया फ़ोन EMI पर; अब ₹2,000 की SIP शुरू की', BLU))
fcs(4, 'confident', 'उम्र 42', f'20 साल {y("बाद")}', who('नेहा', '≈ ₹19.8 लाख', '20 साल की SIP') + who('अमन', '≈ ₹4.6 लाख', '10 साल की SIP', BLU))
fcs(5, 'shock', 'उम्र 52', f'30 साल {y("बाद")}', who('नेहा', '≈ ₹69.9 लाख', 'लगाए ₹7.2 लाख') + who('अमन', '≈ ₹19.8 लाख', 'लगाए ₹4.8 लाख', BLU) + t('फ़र्क़ लगभग ₹50 लाख, लगाए पैसे का फ़र्क़ सिर्फ़ ₹2.4 लाख।', 34, Y, 700), 66)
fcs(6, 'smile', 'सबक', f'फ़ोन ग़लत नहीं, {y("क्रम")} ज़रूरी है', stack(kr('1', 'पहले emergency fund', fs=40), kr('2', 'EMI में महीने की किस्त नहीं, कुल रक़म देखो', fs=38), kr('3', 'बचत छोटी हो तो भी जल्दी शुरू करो', fs=38), gap=18), 62)
fc(7, col(head(f'ये अपने {y("family group")} में भेजो', 70) + f'<div style="align-self:center">{face("smile", 340)}</div>' + YR('आप नेहा वाले रास्ते पर हो या अमन वाले? कमेंट में बताओ।', 38)
    + t(EDU + ' नाम और रक़म काल्पनिक उदाहरण हैं। 12% सिर्फ़ मान लिया है। म्यूचुअल फ़ंड निवेश बाज़ार जोखिमों के अधीन हैं।', 26, '#8d8d94'), 120, 1110, 30))
mv('fc', 'd15dost')

# ============ PH + am (render_dec13 helpers) ============
pill, title, stepchip, tipbox, phone, appbar, btn, tile, left, checkrow, tick, cross, tx, mark2, cta, ph = (B[k] for k in ('pill', 'title', 'stepchip', 'tipbox', 'phone', 'appbar', 'btn', 'tile', 'left', 'checkrow', 'tick', 'cross', 'tx', 'mark', 'cta', 'ph'))
BI, TEAL, MUTE, RED2, SOFT, GRN = B['INK'], B['TEAL'], B['MUTE'], B['RED'], B['SOFT'], B['GRN']
def s7(pre, i, body): ph(i, pill(i, 7) + body, pre)

# ---- d15pf (Tue 10:30) PH face_48 ----
F48 = B['b64']('faces/web/face_48_waist_orange.jpg', 'JPEG')
B['photo_slide'](1, F48, f'<div style="display:inline-block;background:{TEAL};color:#fff;border-radius:14px;padding:4px 22px;font-size:28px;font-weight:800">अपने फ़ोन से चेक करें</div>'
    f'<div style="font-size:74px;font-weight:800;line-height:1.3;color:{BI};margin-top:18px">सैलरी से ₹1,800 PF कटा,<br>{mark2("जमा हुआ?")}</div>'
    f'<div style="font-size:32px;font-weight:600;color:#475467;margin-top:14px">2 मिनट का check · <span style="color:{TEAL};font-weight:800">Swipe →</span></div>', 850, 420, 7)
B['S']['d15pf_1'] = B['S'].pop('ph_1')
s7('d15pf', 2, title('PF में', 'क्या होना चाहिए') + left(checkrow('सैलरी से आपका हिस्सा कटता है (उदाहरण: basic ₹15,000 का 12% = ₹1,800)') + checkrow('कंपनी भी अपना हिस्सा जोड़ती है (उसका कुछ भाग पेंशन में जाता है)') + checkrow('कंपनी को अगले महीने की 15 तारीख़ तक जमा करना होता है'), 340, 960, 40, 700)
    + tipbox('कटना और जमा होना अलग बातें हैं। Passbook से पक्का करो।', '🔎'))
def fld(l, v): return f'<div style="border:2px solid #E2E6EC;border-radius:16px;padding:12px 14px"><div style="font-size:19px;color:{MUTE}">{l}</div><div style="font-size:24px;font-weight:700;color:{BI}">{v}</div></div>'
s7('d15pf', 3, title('PF passbook', 'देखने का तरीक़ा') + stepchip('स्टेप 1', 'Login करो') + left(tx('browser में खोलो:', 32) + tx('<b>passbook.epfindia.gov.in</b>', 34, TEAL) + checkrow('UAN नंबर और password डालो') + checkrow('UAN salary slip पर मिल सकता है, या HR से पूछो'), 350, 520, 28, 740)
    + phone(620, 320, 400, 770, appbar('EPF Passbook') + fld('UAN', '1XXXXXXXXXXX') + fld('Password', '••••••••') + fld('Captcha', 'AB12C') + btn('Sign In', TEAL)) + tipbox('सिर्फ़ official site पर login करो, किसी link से नहीं।', '🔒', bg='#FDE8E8', bd='#F0B4B4'))
def mon(m, ok): return f'<div style="display:flex;justify-content:space-between;align-items:center;border:{"2px solid #E2E6EC" if ok else "3px solid "+RED2};border-radius:16px;padding:14px 16px;background:{"#F7F9FB" if ok else "#FDE8E8"}"><div style="font-size:23px;font-weight:700;color:{BI}">{m}</div><div style="font-size:21px;font-weight:700;color:{GRN if ok else RED2}">{"जमा ✓" if ok else "नहीं दिखी ✗"}</div></div>'
s7('d15pf', 4, title('PF passbook', 'देखने का तरीक़ा') + stepchip('स्टेप 2', 'महीने मिलाओ') + left(checkrow('अपनी company वाली Member ID चुनो') + checkrow('हर महीने की entry देखो') + checkrow('salary slip की कटौती से मिलाओ') + tx('नई entry दिखने में कुछ समय लग सकता है।', 29, '#475467'), 350, 520, 28, 740)
    + phone(620, 320, 400, 770, appbar('मेरी passbook') + mon('सितंबर', True) + mon('अक्टूबर', True) + mon('नवंबर', False)) + tipbox('कोई महीना गायब लगे तो आगे वाला स्टेप करो।', '👀'))
def opt2(h, v, s): return f'<div style="background:#fff;border:2px solid #dfe3ea;border-radius:30px;padding:28px 34px"><div style="font-size:34px;font-weight:700;color:{TEAL}">{h}</div><div style="font-size:52px;font-weight:800;color:{BI};line-height:1.4">{v}</div><div style="font-size:28px;font-weight:500;color:#475467;line-height:1.5">{s}</div></div>'
def ambody(x, top=330, h=750, gap=24): return f'<div class="col chk" style="left:60px;top:{top}px;width:960px;height:{h}px;gap:{gap}px">{x}</div>'
s7('d15pf', 5, title('बिना login के', 'भी पता करो') + ambody(opt2('Missed call', '9966044425', 'UAN से जुड़े मोबाइल से') + opt2('SMS भेजो 7738299899 पर', 'EPFOHO UAN HIN', 'हिन्दी में जवाब के लिए; format official site पर जाँचें') + opt2('या UMANG app', 'View Passbook', 'EPFO सेवाओं में'), 290, 790, 26)
    + tipbox('UAN activate और मोबाइल जुड़ा होना चाहिए।', '📞'))
s7('d15pf', 6, title('entry गायब?', 'ये करो', RED2) + ambody(opt2('1', 'HR से लिखकर पूछो', 'message या email में, ताकि record रहे') + opt2('2', 'epfigms.gov.in', 'EPFO का grievance portal') + opt2('3', 'salary slip संभालो', 'हर महीने की कटौती का सबूत'), 290, 790, 26)
    + tipbox('OTP या password किसी को न दें। EPFO पैसे माँगने के लिए call नहीं करता।', '⚠️', bg='#FDE8E8', bd='#F0B4B4'))
cta(f'<div style="font-size:58px;font-weight:800;line-height:1.3;color:{BI}">ये office वाले दोस्त और {mark2("family group")} में भेजें।</div>'
    f'<div style="font-size:38px;font-weight:700;color:{TEAL};margin-top:20px;line-height:1.45">आपने PF passbook आख़िरी बार कब देखी थी? कमेंट में बताएँ।</div>'
    f'<div style="font-size:23px;line-height:1.55;color:{MUTE};margin-top:26px">{EDU} नमूना स्क्रीन, असली स्क्रीन अलग हो सकती है। रक़म उदाहरण है। हम EPFO या सरकार से जुड़े नहीं हैं।</div>', 'd15pf', 7, 7, 320)

# ---- d15fd (Tue 23:00) am cheat sheet ----
def tile4(n, x): return f'<div style="background:#fff;border:2px solid #dfe3ea;border-radius:26px;padding:28px 30px;height:220px"><div style="font-size:54px;font-weight:800;color:{TEAL}">{n}</div><div style="font-size:40px;font-weight:800;color:{BI};line-height:1.45">{x}</div></div>'
s7('d15fd', 1, f'<div class="abs" style="left:60px;top:70px;background:{TEAL};color:#fff;border-radius:14px;padding:6px 24px;font-size:28px;font-weight:800">चीट शीट · सेव करें</div>'
    f'<div class="abs" style="left:60px;top:150px;width:960px;font-size:96px;font-weight:800;line-height:1.2;color:{BI}">₹1 लाख की FD<br>से पहले<br>{mark2("4 check")}</div>'
    f'<div class="abs" style="left:60px;top:580px;width:960px;display:grid;grid-template-columns:1fr 1fr;gap:22px">{tile4("1", "कितने समय के लिए")}{tile4("2", "दर किसके लिए")}{tile4("3", "बीच में तोड़ा तो")}{tile4("4", "बीमा कितना")}</div>'
    f'<div class="abs" style="left:60px;top:1110px;width:960px;font-size:36px;font-weight:600;color:#475467;line-height:1.55">“8.25% तक” जैसा ad दिखा? पहले ये देखो।<br><span style="color:{TEAL};font-weight:800">Swipe →</span></div>')
def eg(x): return f'<div style="background:{SOFT};border-radius:30px;padding:28px 34px;font-size:34px;font-weight:700;color:{BI};line-height:1.65">{x}</div>'
def pt(x): return f'<div style="background:#fff;border:2px solid #dfe3ea;border-radius:30px;padding:30px 34px;font-size:38px;font-weight:600;color:{BI};line-height:1.55">{x}</div>'
s7('d15fd', 2, title('Check 1', 'कितने समय के लिए?') + ambody(pt('सबसे ऊँची दर अक्सर किसी ख़ास अवधि पर ही होती है') + pt('पहले तय करो: पैसा कब चाहिए?') + eg('उदाहरण, 1 साल, साधारण गणित:<br>₹1,00,000 पर 8.25% = ₹8,250<br>₹1,00,000 पर 7% = ₹7,000'), 300) + tipbox('अपनी अवधि वाली दर देखो, ad वाली सबसे बड़ी नहीं।', '🗓️'))
s7('d15fd', 3, title('Check 2', 'दर किसके लिए?') + ambody(pt('“तक” (up to) लिखा हो तो रुककर शर्तें पढ़ो') + pt('senior citizen की दर अक्सर अलग होती है') + pt('कुछ दरें सिर्फ़ ख़ास scheme या रक़म पर होती हैं'), 300) + tipbox('अपनी श्रेणी की दर बैंक की official site पर देखो।', '👥'))
s7('d15fd', 4, title('Check 3', 'बीच में तोड़ा तो?') + ambody(pt('कम अवधि वाली दर लग सकती है, और ऊपर से penalty भी') + eg('मान लो: 6 महीने पर तोड़ी, उस अवधि की दर 6%, penalty 1%<br>तो दर 5%, यानी ₹1,00,000 पर लगभग ₹2,500') + pt('penalty हर बैंक की अलग होती है, पहले पूछो'), 300) + tipbox('emergency का पूरा पैसा एक ही FD में न बाँधो।', '🛟'))
s7('d15fd', 5, title('Check 4', 'बीमा कितना?') + ambody(pt('बैंक जमा पर DICGC बीमा: ₹5 लाख तक') + pt('ये प्रति जमाकर्ता, प्रति बैंक है, मूल और ब्याज मिलाकर') + eg('उदाहरण: एक बैंक में ₹4 लाख FD + ₹2 लाख बचत = ₹6 लाख<br>बीमा ₹5 लाख तक'), 300) + tipbox('dicgc.org.in पर देखो कि बैंक insured है और सीमा क्या है।', '🏦'))
s7('d15fd', 6, title('जाते-जाते', '3 बातें') + ambody(pt('1. FD का ब्याज आपकी आय में जुड़ता है, टैक्स लग सकता है') + pt('2. auto-renew चालू है या बंद, देख लो') + pt('3. FD में nominee ज़रूर डालो'), 300) + tipbox('किसी ख़ास बैंक की सिफ़ारिश नहीं है।', '💡'))
cta(f'<div style="font-size:58px;font-weight:800;line-height:1.3;color:{BI}">ये चीट शीट अपने {mark2("family group")} में भेजें।</div>'
    f'<div style="font-size:38px;font-weight:700;color:{TEAL};margin-top:20px;line-height:1.45">FD लेते समय आप सबसे पहले क्या देखते हैं? कमेंट में बताएँ।</div>'
    f'<div style="font-size:23px;line-height:1.55;color:{MUTE};margin-top:26px">{EDU} सारी दरें और रक़म उदाहरण हैं। नियम और दरें बदल सकती हैं, बैंक की official site देखें।</div>', 'd15fd', 7, 7, 360)

S.update(B['S'])
ORDER = ['d14hike', 'd14note', 'd14loan', 'd14sim', 'd15pf', 'd15gold', 'd15dost', 'd15fd']
CHK = '''()=>[...document.querySelectorAll('.chk')].map(c=>{const r=c.getBoundingClientRect();const k=[...c.children].map(x=>x.getBoundingClientRect());const top=Math.min(...k.map(a=>a.top)),bot=Math.max(...k.map(a=>a.bottom));return (top<r.top-2||bot>r.bottom+2||c.scrollWidth>c.clientWidth+2)?[Math.round(r.top-top),Math.round(bot-r.bottom),c.scrollWidth]:null}).filter(Boolean)'''

async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        for pre in ORDER:
            for i in range(1, 8):
                await pg.set_content(BASE % S[f'{pre}_{i}']); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(250)
                bad = await pg.evaluate(CHK)
                if bad: print('OVERFLOW', pre, i, bad)
                await pg.screenshot(path=f'{OUT}/{pre}-{i}.png')
        await b.close()

os.makedirs(OUT, exist_ok=True)
asyncio.run(main())
for h in (0, 1):
    sh = Image.new('RGB', (7 * 300, 4 * 375), '#ff00ff')
    for r, pre in enumerate(ORDER[h * 4:h * 4 + 4]):
        for i in range(7):
            sh.paste(Image.open(f'{OUT}/{pre}-{i+1}.png').convert('RGB').resize((296, 371)), (i * 300 + 2, r * 375 + 2))
    sh.save(f'{OUT}/contact{h+1}.jpg', quality=85)
print('ok', len(ORDER) * 7)
