# render_dec10.py : 10-11 Dec posts (BB SIP cost of delay, CH city vs city, AE AI voice scam, FC loan statement; PE deposit insurance, BB money meeting, CH AI bank complaint, FC yearly expenses)
# usage: python3 render_dec10.py <outdir> [repo_root]
import asyncio, base64, io, os, sys
from playwright.async_api import async_playwright
from PIL import Image

OUT = sys.argv[1]; REPO = sys.argv[2] if len(sys.argv) > 2 else '.'
os.makedirs(OUT, exist_ok=True)
_b = io.BytesIO()
Image.open(os.path.join(REPO, 's', 'd4fc-7.png')).convert('RGB').crop((74, 391, 1006, 851)).save(_b, 'PNG')
FAM = 'data:image/png;base64,' + base64.b64encode(_b.getvalue()).decode()
BASE = '''<html><head><meta charset="utf-8"><style>*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;font-family:'Poppins',sans-serif;position:relative;overflow:hidden}
.abs{position:absolute}.col{position:absolute;display:flex;flex-direction:column;justify-content:center}</style></head><body>%s</body></html>'''
S = {}
N = 7

def face(expr, size):
    skin, hair = '#C68E62', '#1B1210'
    brows = {'shock': 'M140 128 Q165 112 188 126 M212 126 Q235 112 260 128', 'worry': 'M142 140 Q165 140 188 124 M212 124 Q235 140 258 140',
             'think': 'M142 138 Q165 128 188 136 M212 124 Q235 110 258 124', 'smile': 'M142 136 Q165 124 188 136 M212 136 Q235 124 258 136',
             'confident': 'M142 134 Q165 124 188 134 M212 134 Q235 124 258 134'}[expr]
    def oe(dx=0, dy=0):
        return ''.join(f'<ellipse cx="{x}" cy="162" rx="15" ry="14" fill="#fff"/><circle cx="{x+dx}" cy="{163+dy}" r="7.5" fill="#111"/><circle cx="{x+dx+2.5}" cy="{160+dy}" r="2.4" fill="#fff"/>' for x in (165, 235))
    arcs = '<path d="M148 166 Q165 148 182 166 M218 166 Q235 148 252 166" stroke="#111" stroke-width="7" fill="none" stroke-linecap="round"/>'
    eyes = {'shock': oe(), 'worry': oe(0, 3), 'think': oe(5, -3), 'smile': arcs, 'confident': oe()}[expr]
    mouth = {'shock': '<ellipse cx="200" cy="228" rx="14" ry="18" fill="#5a1620"/>',
             'worry': '<path d="M178 232 Q200 218 222 232" stroke="#5a1620" stroke-width="7" fill="none" stroke-linecap="round"/>',
             'think': '<path d="M184 230 L218 224" stroke="#5a1620" stroke-width="7" fill="none" stroke-linecap="round"/>',
             'smile': '<path d="M170 214 Q200 252 230 214 Z" fill="#fff" stroke="#5a1620" stroke-width="6" stroke-linejoin="round"/>',
             'confident': '<path d="M176 220 Q200 242 224 220" stroke="#5a1620" stroke-width="7" fill="none" stroke-linecap="round"/>'}[expr]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="40 0 320 320">
<path d="M60 400 Q70 300 140 288 L260 288 Q330 300 340 400 Z" fill="#E4572E"/><path d="M120 400 Q130 320 190 300 L260 300 Q300 340 300 400 Z" fill="#2E86AB"/>
<rect x="176" y="248" width="48" height="52" rx="14" fill="{skin}"/><ellipse cx="200" cy="170" rx="82" ry="94" fill="{skin}"/>
<ellipse cx="118" cy="176" rx="12" ry="20" fill="{skin}"/><ellipse cx="282" cy="176" rx="12" ry="20" fill="{skin}"/>
<circle cx="116" cy="194" r="7" fill="#E0A526"/><circle cx="284" cy="194" r="7" fill="#E0A526"/>
<path d="M114 168 Q104 70 200 62 Q296 70 286 168 Q272 108 200 104 Q128 108 114 168Z" fill="{hair}"/><circle cx="200" cy="48" r="34" fill="{hair}"/><circle cx="200" cy="112" r="6" fill="#D7263D"/>
<path d="{brows}" stroke="{hair}" stroke-width="8" fill="none" stroke-linecap="round"/>{eyes}<path d="M200 176 q-8 20 2 26" stroke="#9c6a47" stroke-width="5" fill="none" stroke-linecap="round"/>{mouth}</svg>'''

def dots(i, col, act, left=72, n=N):
    s = ''.join(f'<div style="width:{26 if j==i else 12}px;height:12px;border-radius:6px;background:{act if j==i else col}"></div>' for j in range(n))
    return f'<div class="abs" style="left:{left}px;top:1274px;display:flex;gap:10px">{s}</div>'
def foot(col, last, right=72):
    return f'<div class="abs" style="right:{right}px;top:1262px;font-size:28px;font-weight:700;color:{col}">{"@sotechyy" if last else "SWIPE →"}</div>'
def col(body, top=140, h=1080, gap=36, left=72, w=936):
    return f'<div class="col chk" style="left:{left}px;top:{top}px;width:{w}px;height:{h}px;gap:{gap}px">{body}</div>'
def t(x, fs=38, c='#475467', w=500): return f'<div style="font-size:{fs}px;font-weight:{w};line-height:1.55;color:{c}">{x}</div>'
def head(x, fs=70): return f'<div style="font-size:{fs}px;font-weight:800;line-height:1.28">{x}</div>'
def sp(x, c): return f'<span style="color:{c}">{x}</span>'
def row(k, x, bg, kbg, kfg, fg, fs=36):
    return (f'<div style="display:flex;gap:28px;align-items:center;background:{bg};border-radius:30px;padding:28px 32px;color:{fg}"><div style="flex:none;width:68px;height:68px;border-radius:34px;background:{kbg};color:{kfg};display:flex;align-items:center;justify-content:center;font-size:34px;font-weight:800">{k}</div>'
            f'<div style="font-size:{fs}px;font-weight:600;line-height:1.5">{x}</div></div>')
def stack(*a, gap=20): return f'<div style="display:flex;flex-direction:column;gap:{gap}px">{"".join(a)}</div>'
def fam(w=936): return f'<img src="{FAM}" style="width:{w}px;align-self:center;border-radius:32px">'

INK = '#17202E'; BL = '#2563EB'; OR = '#F97316'; GR = '#0F9D76'
def ch(i, body, src=''):
    S[f'ch_{i}'] = (f'<div style="width:1080px;height:1350px;background:#E9EDF3;color:{INK}"><div class="abs" style="left:40px;top:40px;width:1000px;height:1200px;background:#fff;border-radius:44px"></div>'
        f'<div class="abs" style="left:88px;top:82px;font-size:29px;font-weight:700;color:{BL}">₹500 नोट की जाँच</div><div class="abs" style="right:88px;top:82px;font-size:27px;font-weight:700;color:#98a2b3">{i}/7</div>'
        + col(body, 140, 1010, 34, 88, 904) +
        f'<div class="abs" style="left:88px;top:1168px;width:904px;font-size:22px;line-height:1.5;color:#8a93a3">{src}</div>{dots(i-1,"#c3cad6",BL)}{foot(BL,i==7)}</div>')
def card(x, bg='#F2F4F7', fg=INK, fs=41): return f'<div style="background:{bg};color:{fg};border-radius:30px;padding:28px 34px;font-size:{fs}px;font-weight:600;line-height:1.6">{x}</div>'
PI = '#1b1b1b'; COR = '#B03A2E'; HL = '#FFD35C'
def mark(x): return f'<span style="background:linear-gradient(transparent 60%,{HL} 60%)">{x}</span>'
Y = '#FFC93C'
def y(x): return sp(x, Y)
def bb(i, body):
    S[f'bb_{i}'] = f'<div style="width:1080px;height:1350px;background:#0B0B0D;color:#fff"><div class="abs" style="right:72px;top:62px;font-size:26px;font-weight:700;color:#66666e">{i}/7</div>{body}{dots(i-1,"#3a3a3f",Y)}{foot("#8a8a92",i==7)}</div>'
G = '#b9b9c0'
def calc(a, b, c): return f'<div style="background:#1A1A20;border-radius:34px;padding:36px 40px"><div style="font-size:38px;font-weight:600;color:{G};line-height:1.6">{a}</div><div style="font-size:44px;font-weight:700;line-height:1.6">{b}</div><div style="font-size:120px;font-weight:800;line-height:1.3;color:{Y}">{c}</div></div>'
def bbrow(a, b): return f'<div style="display:flex;justify-content:space-between;align-items:center;gap:20px;background:#1A1A20;border-radius:30px;padding:34px 36px"><div style="font-size:37px;font-weight:600;line-height:1.5">{a}</div><div style="font-size:52px;font-weight:800;color:{Y};white-space:nowrap">{b}</div></div>'
NAVY = '#101a33'; LB = '#b4bddb'; RD = '#FF5A4F'
def ae(i, body, tag):
    S[f'ae_{i}'] = (f'<div style="width:1080px;height:1350px;background:{NAVY};color:#fff"><div class="abs" style="left:72px;top:56px;background:{Y};color:{NAVY};border-radius:60px;padding:10px 32px;font-size:30px;font-weight:800">{tag}</div>'
        f'<div class="abs" style="right:72px;top:66px;font-size:28px;font-weight:700;color:#8d9ac0">{i}/7</div>{body}{dots(i-1,"#2c3a63",Y)}{foot("#8d9ac0",i==7)}</div>')
def box(x, fs=42): return f'<div style="background:#1b2850;border-radius:30px;padding:28px 34px;font-size:{fs}px;font-weight:600;line-height:1.55">{x}</div>'
def fc(i, body):
    S[f'fc_{i}'] = f'<div style="width:1080px;height:1350px;background:#0B0B0D;color:#fff">{body}{dots(i-1,"#3a3a3f",Y)}{foot("#8a8a92",i==7)}</div>'
def fcs(i, expr, kicker, hd, body, hs=70):
    fc(i, f'<div class="abs" style="right:40px;top:34px">{face(expr,250)}</div><div class="abs" style="left:72px;top:100px;width:660px;font-size:40px;font-weight:700;color:{Y}">{kicker}</div>'
          + col(head(hd, hs) + body, 300, 920, 40))
def fcard(x, fs=45): return f'<div style="background:#1A1A20;border-radius:32px;padding:30px 38px;font-size:{fs}px;font-weight:600;line-height:1.6">{x}</div>'
def p(x): return t(x, 40, '#c4c4cb')

# ---------- extra wrappers ----------
def mv(old, new):
    for i in range(1, N + 1): S[f'{new}_{i}'] = S.pop(f'{old}_{i}')
def pe2(i, body, label):
    S[f'pe_{i}'] = (f'<div style="width:1080px;height:1350px;background:#F4ECDD;color:{PI}"><div class="abs" style="left:72px;top:62px;font-size:26px;font-weight:700;letter-spacing:3px;color:{COR}">{label}</div>'
        f'<div class="abs" style="right:72px;top:62px;font-size:26px;font-weight:700;color:#8a7f6b">{i}/7</div>{body}{dots(i-1,"#d8cdb8",COR)}{foot(COR,i==7)}</div>')
def ch2(i, body, label, src=''):
    S[f'ch_{i}'] = (f'<div style="width:1080px;height:1350px;background:#E9EDF3;color:{INK}"><div class="abs" style="left:40px;top:40px;width:1000px;height:1200px;background:#fff;border-radius:44px"></div>'
        f'<div class="abs" style="left:88px;top:82px;font-size:29px;font-weight:700;color:{BL}">{label}</div><div class="abs" style="right:88px;top:82px;font-size:27px;font-weight:700;color:#98a2b3">{i}/7</div>'
        + col(body, 140, 1010, 34, 88, 904) +
        f'<div class="abs" style="left:88px;top:1168px;width:904px;font-size:22px;line-height:1.5;color:#8a93a3">{src}</div>{dots(i-1,"#c3cad6",BL)}{foot(BL,i==7)}</div>')
DARK = '#0B0B0D'
def pcol(b, gap=34): return col(b, 150, 1060, gap)
def ps(a, b, fs=36):
    fs = fs + 5  # PE white row: left text, right number
    return f'<div style="display:flex;justify-content:space-between;align-items:center;gap:18px;background:#fff;border-radius:26px;padding:26px 32px"><div style="font-size:{fs}px;font-weight:600;line-height:1.45">{a}</div><div style="font-size:46px;font-weight:800;color:{COR};white-space:nowrap">{b}</div></div>'
def dk(x, fs=43): return f'<div style="background:#1A1A20;border-radius:30px;padding:28px 36px;font-size:{fs}px;font-weight:600;line-height:1.55">{x}</div>'
YR = lambda a, fs=44: f'<div style="background:{Y};color:{DARK};border-radius:32px;padding:34px 38px;font-size:{fs}px;font-weight:800;line-height:1.5">{a}</div>'
def kr(k, x, bg='#1A1A20', fs=41): return row(k, x, bg, Y, DARK, '#fff', fs)
def bar(label, amt, w, c): return f'<div style="background:#F2F4F7;border-radius:28px;padding:22px 30px"><div style="display:flex;justify-content:space-between;font-size:34px;font-weight:700;color:{INK}"><div>{label}</div><div style="color:{c}">{amt}</div></div><div style="height:30px;width:{w}px;border-radius:15px;background:{c};margin-top:12px"></div></div>'
FOOT_EDU = 'सिर्फ़ शैक्षिक जानकारी, वित्तीय सलाह नहीं।'

# =================== P1 (10 Dec 10:30) BB : SIP cost of delay story, HI ===================
bb(1, col(t('नई शादी, शगुन के ₹50,000 आए', 44, G, 600) + head(f'₹5,000 महीना SIP: आज शुरू करें या {y("5 साल बाद")}? फ़र्क़ लगभग आधा', 80) + t('गणित देखो, उदाहरण के साथ →', 40, G), 150, 1060, 52))
bb(2, col(t('पहले ये मान लो (उदाहरण)', 40, Y, 700) + stack(bbrow('हर महीने SIP', '₹5,000'), bbrow('मानी हुई सालाना कमाई', '12%'), bbrow('रास्ता A: अभी शुरू', '20 साल'), bbrow('रास्ता B: 5 साल बाद', '15 साल'), gap=16)
    + t('12% सिर्फ़ गणित समझाने के लिए है। असली रिटर्न घट-बढ़ सकते हैं, कोई गारंटी नहीं।', 28, '#77777f'), 150, 1060, 36))
bb(3, col(t('रास्ता A · अभी शुरू', 40, Y, 700) + calc('₹5,000 × 240 महीने = ₹12,00,000 लगाए', '20 साल बाद लगभग', '₹49.5 लाख') + t('उदाहरण का गणित, असली रिटर्न अलग होंगे।', 30, '#77777f'), 150, 1060, 48))
bb(4, col(t('रास्ता B · 5 साल बाद', 40, Y, 700) + calc('₹5,000 × 180 महीने = ₹9,00,000 लगाए', '15 साल बाद लगभग', '₹25 लाख') + t('उदाहरण का गणित, असली रिटर्न अलग होंगे।', 30, '#77777f'), 150, 1060, 48))
bb(5, col(head(f'फ़र्क़ देखो {y("हैरान")} करने वाला', 72) + stack(bbrow('लगाए पैसों का फ़र्क़', '₹3 लाख'), bbrow('बनी रक़म का फ़र्क़', '₹24.5 लाख'), gap=22)
    + t('5 साल देर से सिर्फ़ ₹3 लाख कम लगे, पर रक़म लगभग आधी रह गई। वजह: ब्याज पर ब्याज को बढ़ने का समय कम मिला।', 36, G), 150, 1060, 44))
bb(6, col(head(f'शुरू करने से पहले {y("3 बातें")}', 76) + stack(kr('1', 'पहले emergency fund बनाओ'), kr('2', 'जितना आराम से निकल सके, उतनी छोटी रक़म से भी शुरुआत हो सकती है'), kr('3', 'अपनी ज़रूरत और जोखिम देखकर तय करो, ज़रूरत हो तो SEBI-registered सलाहकार से पूछो', fs=37), gap=22), 150, 1060, 48))
bb(7, col(head(f'ये अपने {y("family group")} में भेजो', 70) + fam() + YR('आपके घर में पहली SIP किसने शुरू की थी? कमेंट में बताओ।', 38)
    + t(FOOT_EDU + ' म्यूचुअल फंड निवेश बाज़ार जोखिम के अधीन हैं। 12% और रक़म सिर्फ़ उदाहरण हैं।', 26, '#8d8d94'), 120, 1110, 36))
mv('bb', 'p1')

# =================== P2 (10 Dec 16:30) CH : city vs city savings, HI (non-family test) ===================
L2 = 'शहर बनाम शहर · बचत'
ch2(1, head(f'भैया को मेट्रो में {sp("₹40,000",OR)}, आपके शहर में ₹28,000। बचत किसकी ज़्यादा?', 62) + bar('मेट्रो की सैलरी', '₹40,000', 560, BL) + bar('अपने शहर की सैलरी', '₹28,000', 392, OR) + card('जवाब सैलरी में नहीं, ख़र्च में छुपा है →'), L2)
ch2(2, head(f'मेट्रो: ₹40,000 में से {sp("ख़र्च",OR)}', 60) + stack(card('किराया ₹14,000', fs=38), card('खाना ₹8,000', fs=38), card('आना-जाना ₹4,000', fs=38), card('बिल, फ़ोन ₹3,000', fs=38), card('बाक़ी ख़र्च ₹5,000', fs=38), card('बचा: ₹6,000', INK, '#fff', 42), gap=14), L2)
ch2(3, head(f'अपना शहर: ₹28,000 में से {sp("ख़र्च",OR)}', 60) + stack(card('किराया ₹5,000', fs=38), card('खाना ₹6,500', fs=38), card('आना-जाना ₹1,500', fs=38), card('बिल, फ़ोन ₹2,500', fs=38), card('बाक़ी ख़र्च ₹4,000', fs=38), card('बचा: ₹8,500', INK, '#fff', 42), gap=14), L2)
ch2(4, head(f'बचत: कम सैलरी, {sp("ज़्यादा बचत",OR)}?', 66) + bar('मेट्रो में बचत', '₹6,000', 380, BL) + bar('अपने शहर में बचत', '₹8,500', 538, OR) + card('इस उदाहरण में सैलरी ₹12,000 कम है, फिर भी बचत ₹2,500 ज़्यादा।', '#FFF4D1', INK, 38), L2)
ch2(5, head(f'पर सिर्फ़ बचत {sp("मत देखो",OR)}', 64) + card('मेट्रो में सीखने और आगे बढ़ने के मौक़े ज़्यादा हो सकते हैं') + card('अपने शहर में परिवार का साथ और कम दबाव मिल सकता है') + card('सैलरी बढ़ने की रफ़्तार भी देखो, सिर्फ़ आज की सैलरी नहीं', '#E7F6F0', INK), L2)
ch2(6, head(f'फ़ैसले से पहले {sp("3 सवाल",OR)}', 66) + stack(card('1. दोनों जगह का असली किराया और ख़र्च लिखकर देखा?'), card('2. अगले 2-3 साल में सैलरी कहाँ पहुँचेगी?'), card('3. बचत का पैसा कहाँ और कैसे लगेगा?'), gap=20), L2)
ch2(7, head('ये उस दोस्त को भेजो जो शहर बदलने की सोच रहा है', 54) + fam(860) + card('आपके शहर में एक कमरे का किराया कितना है? कमेंट करें।', INK, '#fff', 34), L2, FOOT_EDU + ' सारे आँकड़े उदाहरण हैं, असली किराया और ख़र्च शहर और नौकरी के हिसाब से अलग होंगे।')
mv('ch', 'p2')

# =================== P3 (10 Dec 20:30) AE : AI voice scam + family code word, MIX ===================
ae(1, col(f'<div style="font-size:170px;line-height:1">📞</div>' + head(f'Mummy ke phone par aapki hi awaaz: “Abhi {sp("₹20,000",RD)} bhejo”. Asli ya nakli?', 74) + t('Pehle ye ek kaam karo →', 40, LB), 150, 1070, 44), '⚠ SAVDHAN')
ae(2, col(head(f'Aisi call ka {sp("pattern",RD)}', 74) + box('Naye number se call aati hai, awaaz jaani-pehchani lagti hai') + box('Jaldi ka dabaav: “abhi bhejo, baad mein samjhaunga”') + box('“Kisi ko mat batana” aur UPI se turant paise bhejne ki maang'), 150, 1070, 34), 'PEHCHAAN')
ae(3, col(head(f'Sirf awaaz par {sp("bharosa",RD)} kyun nahi?', 70) + box('Aisi khabrein aayi hain ki kuch thag AI se kisi ki awaaz ki nakal karne ki koshish karte hain') + box('Isliye call par awaaz jaani-pehchani lage, tab bhi confirm karo') + box('Social media par apni lambi voice clips daalne se pehle sochiye'), 150, 1070, 34), 'DHYAN DO')
ae(4, col(head(f'Ghar ka {sp("code word",Y)} tay karo', 74) + box('Ek chhota, secret shabd jo sirf ghar ke log jaante hon') + box('Paise ya emergency ki maang par pehle wahi poochho') + box('Code word kabhi chat ya social media par mat likho'), 150, 1070, 34), 'SAFE TARIKA')
ae(5, col(head(f'Aisi call aaye to {sp("ye karo",Y)}', 72) + stack(row('✓', 'Call kaat do', '#1b2850', '#2A9D8F', '#fff', '#fff'), row('✓', 'Us insaan ke purane number par khud call karo', '#1b2850', '#2A9D8F', '#fff', '#fff'), row('✓', 'Ghar ke kisi dusre member se confirm karo', '#1b2850', '#2A9D8F', '#fff', '#fff'), row('✓', 'Paise bhejne se pehle 10 minute ruko', '#1b2850', '#2A9D8F', '#fff', '#fff'), gap=22), 150, 1070, 44), 'AISE BACHO')
ae(6, col(head(f'Paise chale gaye? {sp("Turant",Y)} ye karo', 70) + stack(row('1', 'Seedha 1930 par call karo', '#1b2850', RD, '#fff', '#fff'), row('2', 'cybercrime.gov.in par report karo', '#1b2850', RD, '#fff', '#fff'), row('3', 'Bank ko batakar card ya UPI block karwao', '#1b2850', RD, '#fff', '#fff'), gap=26) + t('Jitni jaldi report, madad milne ka mauka utna zyada.', 36, LB), 150, 1070, 44), 'PAISE KAT GAYE')
ae(7, col(head(f'Family group mein {sp("bhejo",Y)}', 70) + fam(880) + f'<div style="background:{Y};color:{NAVY};border-radius:32px;padding:28px 34px;font-size:38px;font-weight:800;line-height:1.5">Aapke ghar mein code word tay hua? Haan ya Na, comment karo.</div>'
    + t('Source: cybercrime.gov.in aur 1930 helpline. Sirf shaikshik jaankari, vittiya salah nahi.', 25, '#8d9ac0'), 150, 1080, 34), 'SHARE')
mv('ae', 'p3')

# =================== P4 (10 Dec 23:00) FC : loan statement after repo hike, HI ===================
fc(1, '<div class="abs" style="left:0;top:0;width:1080px;height:900px;background:radial-gradient(circle at 55% 45%,#2f4a55 0%,#0B0B0D 68%)"></div>'
   f'<div class="abs" style="left:150px;top:30px">{face("worry",860)}</div><div class="abs" style="left:0;top:600px;width:1080px;height:750px;background:linear-gradient(rgba(11,11,13,0),#0B0B0D 28%)"></div>'
   f'<div class="abs" style="left:64px;top:70px;background:{Y};color:#0B0B0D;border-radius:40px;padding:10px 30px;font-size:34px;font-weight:800">₹957 हर महीने</div>'
   f'<div class="abs" style="left:64px;top:770px;width:960px;font-size:96px;font-weight:800;line-height:1.28">लोन की दर बदली,<br>{y("EMI")} देखी?</div>'
   '<div class="abs" style="left:64px;top:1186px;width:900px;font-size:34px;font-weight:600;color:#b9b9c0">मम्मी-पापा के होम लोन की statement खोलो</div>')
fcs(2, 'think', 'क्या हुआ', f'RBI ने {y("repo rate")} बढ़ाया', fcard('4 दिसंबर 2026: repo rate 50 bps बढ़ाकर 6%') + fcard('कई floating लोन की दर repo से जुड़ी होती है') + p('हर लोन पर असर एक जैसा या तुरंत नहीं होता।'), 64)
fcs(3, 'worry', 'उदाहरण', f'₹30 लाख, 20 साल: {y("EMI")}', fcard('दर 8.50% पर EMI लगभग ₹26,035') + fcard('दर 9.00% पर EMI लगभग ₹26,992') + p('फ़र्क़ लगभग ₹957 हर महीने। दरें मानी हुई हैं, मान लिया कि पूरा बदलाव लागू हुआ।'), 64)
fcs(4, 'confident', 'जाँच 1', f'दर किससे {y("जुड़ी")} है?', fcard('statement या sanction letter में देखो: repo से जुड़ी है या पुरानी दर से') + fcard('दर बदलने की तारीख़ (reset date) भी वहीं मिलेगी') + p('समझ न आए तो बैंक से पूछो।'), 64)
fcs(5, 'think', 'जाँच 2', f'EMI बढ़ी या {y("tenure")}?', fcard('कई बार EMI वही रहती है और लोन के महीने बढ़ जाते हैं') + fcard('दोनों हालत में कुल ब्याज बढ़ सकता है') + p('statement में बाक़ी महीने ज़रूर देखो।'), 64)
fcs(6, 'smile', 'जाँच 3', f'बैंक से {y("पूछो")}', fcard('नई दर और नई EMI या tenure का लिखित हिसाब') + fcard('थोड़ी रक़म पहले चुकाने के विकल्प और उनकी शर्तें') + p('फ़ैसला अपने हालात देखकर लो।'), 64)
fc(7, col(head(f'ये अपने {y("family group")} में भेजें', 72) + fam() + f'<div style="background:{Y};color:#0B0B0D;border-radius:32px;padding:30px 36px;font-size:40px;font-weight:800;line-height:1.5">घर में किसी का लोन चल रहा है? कमेंट में “हाँ” लिखें।</div>'
   + t(FOOT_EDU + ' दरें और EMI उदाहरण हैं। Source: RBI प्रेस विज्ञप्ति, 4 दिसंबर 2026।', 26, '#8d8d94'), 90, 1140, 38))
mv('fc', 'p4')

# =================== P5 (11 Dec 10:30) PE : deposit insurance DICGC, HI (non-family test) ===================
L5 = 'SOTECHYY · बैंक में पैसा'
pe2(1, pcol(t('पापा ने एक ही बैंक में ₹7 लाख रखे हैं। बैंक पर मुसीबत आए तो कितना सुरक्षित?', 38, '#6b6253', 600) + head(f'बैंक जमा का {mark("बीमा")} कितना होता है?', 90) + t('DICGC की 5 बातें →', 40, '#444'), 40), L5)
pe2(2, pcol(head(f'DICGC {mark("क्या")} है?', 76) + stack(ps('बैंक जमा का बीमा देने वाली संस्था', '✓', 38), ps('RBI से जुड़ी हुई संस्था', '✓', 38), ps('बीमा का प्रीमियम बैंक भरता है', '✓', 38), gap=22) + t('जमाकर्ता को अलग से प्रीमियम नहीं देना पड़ता।', 36, '#444'), 40), L5)
pe2(3, pcol(head(f'कितना {mark("कवर")} मिलता है?', 76) + ps('एक जमाकर्ता, एक बैंक', '₹5 लाख', 38) + t('मूल रक़म और ब्याज, दोनों मिलाकर इस सीमा तक।', 38, '#444')
    + f'<div style="background:#fff;border-left:14px solid {COR};border-radius:22px;padding:28px 36px;font-size:32px;font-weight:600;line-height:1.55">सीमा बढ़ाने की चर्चा की ख़बरें आई हैं, पर पक्का फ़ैसला नहीं। आज की सीमा dicgc.org.in पर देखो।</div>', 34), L5)
pe2(4, pcol(head(f'₹7 लाख एक बैंक में हो तो? {mark("उदाहरण")}', 66) + stack(ps('बीमे के दायरे में (ज़्यादा से ज़्यादा)', '₹5 लाख', 36), ps('सीमा से ऊपर की रक़म', '₹2 लाख', 36), gap=22) + t('यानी सीमा से ऊपर की रक़म पर ये बीमा सुरक्षा नहीं देता। इसलिए रक़म जोड़कर देखना ज़रूरी है।', 36, '#444'), 34), L5)
pe2(5, pcol(head(f'क्या-क्या {mark("आता")} है?', 76) + stack(ps('बचत खाता', '✓', 38), ps('चालू खाता', '✓', 38), ps('FD और RD', '✓', 38), gap=20) + t('ये जमा खाते हैं। म्यूचुअल फंड और शेयर जैसे निवेश इसमें नहीं आते।', 36, '#444'), 34), L5)
pe2(6, pcol(head(f'आप क्या {mark("करें")}', 76) + stack(ps('अपना बैंक बीमित है या नहीं, dicgc.org.in पर देखो', '1', 34), ps('एक बैंक में खाते और FD की रक़म जोड़कर देखो', '2', 34), ps('बड़ी रक़म रखने से पहले ये सीमा याद रखो', '3', 34), gap=20), 34), L5)
pe2(7, pcol(head(f'घर में जिनके नाम FD है, उन्हें {mark("भेजो")}', 62) + fam() + f'<div style="background:{PI};color:#fff;border-radius:32px;padding:30px 36px;font-size:38px;font-weight:700;line-height:1.5">आपके घर की सबसे बड़ी बचत किस रूप में है: बचत खाता, FD या सोना? कमेंट करें।</div>'
    + t('Source: RBI और DICGC (dicgc.org.in)। ' + FOOT_EDU + ' बीमा सीमा बदल सकती है।', 25, '#6b6253'), 28), L5)
mv('pe', 'p5')

# =================== P6 (11 Dec 16:30) BB : monthly money meeting story, HI ===================
bb(1, col(t('महीने के आख़िर में किसी ने पूछा: “पैसे कहाँ गए?”', 44, G, 600) + head(f'घर के ₹40,000 में से {y("₹6,000")} का हिसाब किसी को नहीं पता', 80) + t('15 मिनट की “पैसे की मीटिंग” इसका हल है →', 40, G), 150, 1060, 52))
bb(2, col(t('उदाहरण का हिसाब', 40, Y, 700) + stack(bbrow('महीने का घर ख़र्च', '₹40,000'), bbrow('लिखा हुआ ख़र्च', '₹34,000'), bbrow('बिना हिसाब', '₹6,000'), gap=18) + t('₹6,000 × 12 महीने = ₹72,000 साल में बिना हिसाब के। आँकड़े उदाहरण हैं।', 36, G), 150, 1060, 40))
bb(3, col(head(f'मीटिंग कब और {y("कैसे")}?', 78) + stack(kr('1', 'महीने का आख़िरी रविवार, सिर्फ़ 15 मिनट'), kr('2', 'घर के सब बड़े साथ बैठें'), kr('3', 'चाय के साथ, डाँट-डपट के बिना'), gap=24), 150, 1060, 48))
bb(4, col(head(f'4 सवाल का {y("एजेंडा")}', 78) + stack(kr('1', 'इस महीने कुल कितना ख़र्च हुआ?', fs=38), kr('2', 'सबसे बड़े 3 ख़र्च कौन से थे?', fs=38), kr('3', 'कौन सा ख़र्च चौंकाने वाला था?', fs=38), kr('4', 'अगले महीने कौन सी 1 चीज़ घटानी है?', fs=38), gap=20), 150, 1060, 44))
bb(5, col(head(f'मीटिंग के {y("3 नियम")}', 78) + dk('दोष किसी का नहीं, सिर्फ़ गिनती') + dk('सबकी बात सुनो, बच्चों की भी') + dk('एक कॉपी या फ़ोन नोट में लिखते जाओ'), 150, 1060, 36))
bb(6, col(head(f'इससे {y("क्या")} बदलेगा?', 78) + dk('हर महीने की तस्वीर साफ़ दिखेगी') + dk('छोटे-छोटे leak पकड़ में आएँगे') + dk('अगला बजट बनाना आसान होगा'), 150, 1060, 36))
bb(7, col(head(f'ये अपने {y("family group")} में भेजो', 70) + fam() + YR('आपके घर में पैसे का हिसाब कौन रखता है? कमेंट में बताओ।', 38)
    + t(FOOT_EDU + ' आँकड़े उदाहरण हैं।', 26, '#8d8d94'), 120, 1110, 36))
mv('bb', 'p6')

# =================== P7 (11 Dec 20:30) CH : AI-written bank complaint, HI/MIX ===================
L7 = 'AI से शिकायत · बैंक charge'
ch2(1, head(f'Statement में {sp("₹590",OR)} का अनजान charge दिखा? AI से शिकायत लिखवाओ', 62) + card('बैंक को लिखना मुश्किल लगता है? 2 मिनट में पहला draft तैयार →') + card('मान लो ₹590 का एक charge समझ नहीं आया (उदाहरण)', '#FFF4D1', INK), L7)
ch2(2, head(f'पहले ये {sp("नोट",OR)} करो', 66) + stack(card('charge की तारीख़'), card('statement में charge का नाम, जैसा लिखा है'), card('रक़म'), card('अपना account number AI को मत दो', '#FDE8E6', INK), gap=20), L7)
ch2(3, head(f'ये prompt {sp("copy",OR)} करो', 66) + card('“Mujhe bank ko ek chhoti, vinamra complaint likhni hai. [tarikh] ko mere account se ₹590 ka ‘[charge ka naam]’ charge kata. Is charge ka karan poochho aur sahi na ho to refund maango. Naam aur account number khali chhod do.”', INK, '#fff', 36), L7)
ch2(4, head(f'AI का draft {sp("check",OR)} करो', 66) + card('तारीख़ और रक़म सही लिखी है?') + card('नाम और account number ख़ुद भरो') + card('कोई बात बढ़ा-चढ़ाकर या ग़लत न लिखी हो', '#E7F6F0', INK), L7)
ch2(5, head(f'शिकायत {sp("कहाँ",OR)} भेजें?', 66) + card('बैंक की app, शाखा या official ग्राहक सेवा में') + card('शिकायत की रसीद या reference number ज़रूर लो') + card('अपनी कॉपी सँभालकर रखो', '#FFF4D1', INK), L7)
ch2(6, head(f'जवाब न मिले तो {sp("RBI",OR)}', 66) + card('पहले बैंक को शिकायत देना ज़रूरी है') + card('जवाब से संतुष्ट नहीं हो, या 30 दिन में जवाब न मिला हो, तो cms.rbi.org.in पर RBI ओम्बड्समैन में शिकायत') + card('ये सेवा मुफ़्त है', '#E7F6F0', INK), L7)
ch2(7, head('ये घर में उसे भेजो जो बैंक के charge देखकर परेशान होता है', 52) + fam(860) + card('आख़िरी बार statement में अनजान charge कब देखा था? कमेंट करें।', INK, '#fff', 34), L7, 'Source: RBI Integrated Ombudsman Scheme (rbi.org.in)। ' + FOOT_EDU + ' ₹590 उदाहरण है।')
mv('ch', 'p7')

# =================== P8 (11 Dec 23:00) FC : yearly big expenses divided by 12, HI ===================
fc(1, '<div class="abs" style="left:0;top:0;width:1080px;height:900px;background:radial-gradient(circle at 55% 45%,#4a3a2a 0%,#0B0B0D 68%)"></div>'
   f'<div class="abs" style="left:150px;top:30px">{face("worry",860)}</div><div class="abs" style="left:0;top:600px;width:1080px;height:750px;background:linear-gradient(rgba(11,11,13,0),#0B0B0D 28%)"></div>'
   f'<div class="abs" style="left:64px;top:70px;background:{Y};color:#0B0B0D;border-radius:40px;padding:10px 30px;font-size:34px;font-weight:800">₹90,000 ÷ 12 = ₹7,500</div>'
   f'<div class="abs" style="left:64px;top:770px;width:960px;font-size:96px;font-weight:800;line-height:1.28">साल के बड़े ख़र्च<br>{y("एक साथ")} क्यों चुभते हैं?</div>'
   '<div class="abs" style="left:64px;top:1186px;width:900px;font-size:34px;font-weight:600;color:#b9b9c0">फ़ीस, बीमा, त्योहार: सबको महीनों में बाँट दो</div>')
fcs(2, 'think', 'क़दम 1', f'साल के बड़े ख़र्च {y("लिखो")}', fcard('स्कूल फ़ीस ₹36,000', 42) + fcard('बीमा प्रीमियम ₹18,000', 42) + fcard('त्योहार, शादी के तोहफ़े ₹24,000', 42) + fcard('मरम्मत ₹12,000', 42), 64)
fcs(3, 'confident', 'क़दम 2', f'कुल को {y("12 से भाग")} दो', fcard('₹36,000 + ₹18,000 + ₹24,000 + ₹12,000 = ₹90,000', 40) + fcard('₹90,000 ÷ 12 = ₹7,500 हर महीने') + p('रक़म उदाहरण है, अपने घर के हिसाब से लिखो।'), 64)
fcs(4, 'smile', 'क़दम 3', f'अलग {y("डिब्बा")} बनाओ', fcard('अलग बचत खाता या अलग लिफ़ाफ़ा') + fcard('सैलरी आते ही ₹7,500 वहाँ डालो') + p('रोज़ के ख़र्च वाले खाते से दूर रखो।'), 64)
fcs(5, 'think', 'क़दम 4', f'बिल आए तो {y("यहीं से")} भरो', fcard('फ़ीस या प्रीमियम की तारीख़ आए तो इसी डिब्बे से दो') + fcard('उस महीने की सैलरी पर बोझ नहीं पड़ेगा') + p('उधार या क्रेडिट कार्ड से टालने की नौबत कम आएगी।'), 64)
fcs(6, 'worry', 'ध्यान रखें', f'रक़म {y("कम पड़े")} तो?', fcard('हर 3 महीने में लिस्ट देखो: कोई ख़र्च जुड़ा या बदला?') + fcard('ज़रूरत हो तो अगले महीनों में रक़म बढ़ा लो') + p('शुरुआत छोटी रक़म से भी हो सकती है।'), 64)
fc(7, col(head(f'ये अपने {y("family group")} में भेजें', 72) + fam() + f'<div style="background:{Y};color:#0B0B0D;border-radius:32px;padding:30px 36px;font-size:40px;font-weight:800;line-height:1.5">आपके घर का सबसे बड़ा सालाना ख़र्च कौन सा है? कमेंट करें।</div>'
   + t(FOOT_EDU + ' सारी रक़म उदाहरण हैं।', 26, '#8d8d94'), 90, 1140, 38))
mv('fc', 'p8')

async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        for k, h in S.items():
            await pg.set_content(BASE % h); await pg.wait_for_timeout(300)
            bad = await pg.evaluate('''()=>[...document.querySelectorAll('.chk')].map(c=>{const r=c.getBoundingClientRect();const k=[...c.children].map(x=>x.getBoundingClientRect());const top=Math.min(...k.map(a=>a.top)),bot=Math.max(...k.map(a=>a.bottom));return (top<r.top-2||bot>r.bottom+2||c.scrollWidth>c.clientWidth+2)?[Math.round(r.top-top),Math.round(bot-r.bottom),c.scrollWidth]:null}).filter(Boolean)''')
            if bad: print('OVERFLOW', k, bad)
            await pg.screenshot(path=f'{OUT}/{k}.png')
        await b.close()
asyncio.run(main())
PRE = ['p1', 'p2', 'p3', 'p4', 'p5', 'p6', 'p7', 'p8']
sh = Image.new('RGB', (7 * 300, 4 * 375), '#ff00ff')
for half in (0, 1):
    sh = Image.new('RGB', (7 * 300, 4 * 375), '#ff00ff')
    for r, pre in enumerate(PRE[half * 4:half * 4 + 4]):
        for i in range(N):
            sh.paste(Image.open(f'{OUT}/{pre}_{i+1}.png').convert('RGB').resize((296, 371)), (i * 300 + 2, r * 375 + 2))
    sh.save(f'{OUT}/contact{half+1}.jpg', quality=85)
print('ok', len(S))
