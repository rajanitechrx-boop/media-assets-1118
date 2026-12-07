# render_dec8.py : 8-9 Dec posts (BB emergency fund, PE gold bill, AE AI privacy, FC pocket money; BB subscriptions, CH shagun, AE bank-call scam, FC bill calendar)
# usage: python3 render_dec8.py <outdir> [repo_root]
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

# =================== P1 (8 Dec 10:30) BB : emergency fund story, HI ===================
bb(1, col(t('मम्मी: “कुछ बचत है न?”', 46, G, 600) + head(f'महीने का ख़र्च {y("₹25,000")} है। नौकरी रुकी तो घर कितने दिन चलेगा?', 84) + t('Emergency fund का सीधा हिसाब →', 40, G), 150, 1060, 52))
bb(2, col(t('पहले ये समझो', 40, Y, 700) + head('Emergency fund क्या है?', 80) + YR('अचानक आए ख़र्च के लिए अलग रखा पैसा', 48) + t('नौकरी रुकना, अस्पताल, घर या गाड़ी की बड़ी मरम्मत। घूमने या शौक के लिए नहीं।', 38, G), 150, 1060, 48))
bb(3, col(t('क़दम 1 · ज़रूरी ख़र्च जोड़ो', 40, Y, 700) + stack(bbrow('किराया / EMI', '₹8,000'), bbrow('राशन', '₹7,000'), bbrow('बिजली, पानी, फ़ोन', '₹2,500'), bbrow('स्कूल फ़ीस, दवाई', '₹5,000'), bbrow('आना-जाना', '₹2,500'), gap=12)
    + f'<div style="font-size:52px;font-weight:800;color:{Y}">कुल = ₹25,000 हर महीने</div>' + t('उदाहरण के आँकड़े हैं। अपने घर के लिखकर देखो।', 28, '#77777f'), 150, 1060, 30))
bb(4, col(t('क़दम 2 · कितने महीने का?', 40, Y, 700) + head('3 से 6 महीने का ख़र्च', 76) + calc('₹25,000 × 3 महीने', '= तीन महीने का सहारा', '₹75,000') + bbrow('₹25,000 × 6 महीने', '₹1,50,000')
    + t('3 से 6 महीने एक आम अंदाज़ा है। नौकरी जितनी अनिश्चित, उतना ज़्यादा।', 34, G), 150, 1060, 32))
bb(5, col(t('क़दम 3 · छोटे से शुरू करो', 40, Y, 700) + head('इतना एक साथ नहीं हो सकता?', 70) + stack(bbrow('₹2,500 हर महीने → 1 महीने का (₹25,000)', '10 महीने'), bbrow('₹5,000 हर महीने → 3 महीने का (₹75,000)', '15 महीने'), gap=22)
    + t('सैलरी आते ही पहले ये रक़म अलग कर दो।', 38, G), 150, 1060, 44))
bb(6, col(head(f'पैसा कहाँ {y("रखें")}?', 76) + stack(kr('1', 'ऐसी जगह जहाँ से ज़रूरत पर तुरंत निकल सके, जैसे बचत खाता'), kr('2', 'जहाँ पैसा घटने का डर हो, वहाँ नहीं'), kr('3', 'रोज़ के खाते से अलग रखो, वरना ख़र्च हो जाएगा'), gap=22), 150, 1060, 48))
bb(7, col(head(f'ये ghar के {y("group")} में भेजो', 70) + fam() + YR('आपके घर में सबसे बड़ा अचानक ख़र्च कौन सा आया था? कमेंट में बताओ।', 38)
    + t(FOOT_EDU + ' 3 से 6 महीने एक आम अंदाज़ा है, आपके हालात अलग हो सकते हैं।', 26, '#8d8d94'), 120, 1110, 36))
mv('bb', 'p1')

# =================== P2 (8 Dec 16:30) PE : gold bill, HI ===================
L2 = 'SOTECHYY · गहने का बिल'
pe2(1, pcol(t('सोने की दुकान पर बिल मिला, पर समझ नहीं आया?', 38, '#6b6253', 600) + head(f'सोने के गहने का बिल {mark("4 चीज़ों")} से पढ़ें', 92) + t('शादी का सीज़न है। ख़रीदने से पहले ये देख लें।', 40, '#444')
    + f'<div style="background:#fff;border-radius:30px;padding:32px 38px;font-size:40px;font-weight:700;border-left:14px solid {COR};line-height:1.5">उदाहरण: 5 ग्राम का गहना, सारा हिसाब जोड़कर <span style="color:{COR}">₹56,650</span></div>', 40), L2)
pe2(2, pcol(head(f'1. {mark("शुद्धता")} का निशान', 76) + t('सोने के गहने पर ये तीन निशान होने चाहिए:', 38, '#444') + stack(ps('BIS का लोगो', '✓', 38), ps('शुद्धता, जैसे 22K916', '✓', 38), ps('6 अंक-अक्षर की HUID संख्या', '✓', 38), gap=22), 40), L2)
pe2(3, pcol(head(f'2. HUID {mark("चेक")} करो', 76) + stack(ps('BIS Care app खोलें', '1', 38), ps('“Verify HUID” दबाएँ', '2', 38), ps('गहने पर लिखी HUID डालें', '3', 38), gap=20)
    + f'<div style="background:#fff;border-left:14px solid {COR};border-radius:22px;padding:28px 36px;font-size:34px;font-weight:600;line-height:1.55">सरकारी घोषणा के अनुसार 31 मार्च 2023 के बाद बिना HUID का हॉलमार्क वाला सोने का गहना बेचना मना है।</div>', 32), L2)
pe2(4, pcol(head(f'3. बिल में सब कुछ {mark("अलग-अलग")} लिखा हो', 66) + stack(ps('सोने का वज़न और भाव', 'g', 36), ps('शुद्धता (जैसे 22K)', '✓', 36), ps('मेकिंग चार्ज', '₹', 36), ps('GST', '%', 36), gap=20) + t('नग या पत्थर हों तो उनका वज़न और दाम भी अलग लिखा हो।', 34, '#444'), 34), L2)
pe2(5, pcol(head(f'उदाहरण का {mark("हिसाब")}', 74) + stack(ps('सोना: 5 ग्राम × ₹10,000', '₹50,000', 33), ps('मेकिंग चार्ज: 10%', '₹5,000', 33), ps('GST 3% (₹55,000 पर)', '₹1,650', 33), ps('बिल का कुल', '₹56,650', 33), gap=20)
    + t('सोने का भाव और मेकिंग चार्ज मान लिए गए हैं। आज का भाव दुकान से पूछो।', 30, '#6b6253'), 34), L2)
pe2(6, pcol(head(f'दुकान पर पूछो {mark("ये 3 बातें")}', 70) + stack(ps('मेकिंग चार्ज कितना, % में या प्रति ग्राम?', '1', 34), ps('पुराना सोना दें तो उसका हिसाब अलग लिखा हो', '2', 34), ps('बदली या वापसी की शर्त बिल पर लिखी हो', '3', 34), gap=20)
    + t('मेकिंग चार्ज हर दुकान में अलग होता है, दो-तीन जगह तुलना कर लो।', 34, '#444'), 34), L2)
pe2(7, pcol(head(f'घर में जिसे गहने लेने हैं, उसे {mark("भेजो")}', 62) + fam() + f'<div style="background:{PI};color:#fff;border-radius:32px;padding:30px 36px;font-size:38px;font-weight:700;line-height:1.5">आख़िरी बार सोने का बिल ध्यान से कब पढ़ा था? कमेंट में बताओ।</div>'
    + t('Source: BIS (हॉलमार्क, HUID, BIS Care), PIB, Invest India GST FAQ। ' + FOOT_EDU + ' भाव और मेकिंग चार्ज बदलते रहते हैं।', 25, '#6b6253'), 28), L2)
mv('pe', 'p2')

# =================== P3 (8 Dec 20:30) AE : AI privacy, MIX ===================
ae(1, col(f'<div style="font-size:170px;line-height:1">🤖</div>' + head(f'AI se budget banao, par ye {sp("4 cheezein",RD)} kabhi mat bhejo', 82) + t('Free AI chatbot se paisa sambhalna aasaan hai. Bas privacy ka dhyan rakho →', 40, LB), 150, 1070, 46), '⚠ DHYAN DO')
ae(2, col(head('AI se kya kara sakte ho?', 74) + box('Mahine ke kharchon ki list aur simple budget banwao') + box('Bill ya EMI ka matlab aasaan Hindi mein samjhao') + box('“Salary ₹30,000 hai, kaise baantu?” jaisa hisaab poochho') + box('Bachat ka plan banwao, phir khud calculator se check karo'), 150, 1070, 28), 'KAAM KI BAAT')
ae(3, col(head(f'Ye 4 cheezein {sp("kabhi nahi",RD)}', 74) + stack(row('✕', 'Aadhaar, PAN ya passport ka number', '#1b2850', RD, '#fff', '#fff'), row('✕', 'OTP, UPI PIN, ATM PIN, card number ya CVV', '#1b2850', RD, '#fff', '#fff'), row('✕', 'Bank account number aur password', '#1b2850', RD, '#fff', '#fff'), row('✕', 'ID, cheque ya passbook ki photo', '#1b2850', RD, '#fff', '#fff'), gap=24), 150, 1070, 44), 'MAT BHEJO')
ae(4, col(head(f'Safe tarika: pehle {sp("chhupao",Y)}', 74) + box('Naam, number aur account detail hata do') + box('“Rahul, salary ₹30,000” jaise example likho, asli details nahi') + box('Gol-matol (round) figures kaafi hote hain'), 150, 1070, 34), 'SAFE TARIKA')
ae(5, col(head(f'Ek aasaan {sp("prompt",Y)}, copy karo', 74) + f'<div style="background:#fff;color:{NAVY};border-radius:30px;padding:32px 38px;font-size:36px;font-weight:600;line-height:1.6">“Meri monthly income ₹30,000 hai. Kharche: kiraya ₹8,000, rashan ₹7,000, bijli-phone ₹2,000, baaki ₹5,000. 50/30/20 rule se simple budget banao.”</div>' + t('Isme koi personal detail nahi hai, aur kaam poora ho jata hai.', 36, LB), 150, 1070, 38), 'COPY KARO')
ae(6, col(head(f'AI ka jawab {sp("check",Y)} karo', 74) + box('AI galat bhi ho sakta hai. Numbers khud calculator se jaanch lo') + box('Loan ya investment jaise bade faisle se pehle official source ya expert se confirm karo') + box('Kisi ne “AI tool” ke naam par link ya APK bheja, to mat kholo'), 150, 1070, 34), 'DHYAN')
ae(7, col(head(f'Mummy-papa ko {sp("bhejo",Y)}, wo bhi AI use karte hain', 62) + fam(880) + f'<div style="background:{Y};color:{NAVY};border-radius:32px;padding:28px 34px;font-size:38px;font-weight:800;line-height:1.5">AI se aap sabse pehle kya poochte ho? Comment mein batao.</div>'
    + t('General jaankari. ' + 'Sirf shaikshik, vittiya salah nahi.', 25, '#8d9ac0'), 150, 1080, 32), 'SHARE')
mv('ae', 'p3')

# =================== P4 (8 Dec 23:00) FC : pocket money story, HI ===================
fc(1, '<div class="abs" style="left:0;top:0;width:1080px;height:900px;background:radial-gradient(circle at 55% 45%,#2f4a55 0%,#0B0B0D 68%)"></div>'
   f'<div class="abs" style="left:150px;top:30px">{face("smile",860)}</div><div class="abs" style="left:0;top:600px;width:1080px;height:750px;background:linear-gradient(rgba(11,11,13,0),#0B0B0D 28%)"></div>'
   f'<div class="abs" style="left:64px;top:70px;background:{Y};color:#0B0B0D;border-radius:40px;padding:10px 30px;font-size:34px;font-weight:800">₹500 पॉकेट मनी</div>'
   f'<div class="abs" style="left:64px;top:770px;width:960px;font-size:100px;font-weight:800;line-height:1.28">बच्चे के ₹500 के<br>{y("3 डिब्बे")}</div>'
   '<div class="abs" style="left:64px;top:1186px;width:900px;font-size:34px;font-weight:600;color:#b9b9c0">पैसे की पहली समझ घर से ही आती है</div>')
fcs(2, 'think', 'डिब्बा 1', f'{y("ख़र्च")} का डिब्बा: ₹300', fcard('जो अभी चाहिए: कैंटीन, स्टेशनरी, छोटी चीज़ें') + fcard('इसी में से बच्चा ख़ुद चुनकर ख़र्च करे') + p('ग़लत चुनाव भी सीखने का हिस्सा है।'), 64)
fcs(3, 'confident', 'डिब्बा 2', f'{y("बचत")} का डिब्बा: ₹150', fcard('जो बड़ी चीज़ चाहिए, उसके लिए जोड़ना: साइकिल, किताबें') + fcard('हर महीने ₹150 × 12 = ₹1,800 साल में') + p('लक्ष्य पूरा हो तो साथ जाकर वही चीज़ ख़रीदो।'), 64)
fcs(4, 'smile', 'डिब्बा 3', f'{y("देने")} का डिब्बा: ₹50', fcard('किसी की मदद या छोटा दान, बच्चा ख़ुद तय करे') + fcard('हर महीने ₹50 × 12 = ₹600 साल में') + p('देने की आदत भी बचत जितनी ज़रूरी है।'), 64)
fcs(5, 'think', 'कैसे करें', f'{y("तीन")} आसान नियम', fcard('बच्चा ख़ुद रक़म डिब्बों में बाँटे') + fcard('हफ़्ते में एक बार साथ बैठकर डिब्बे देखो') + fcard('रक़म अपने घर और बच्चे की उम्र के हिसाब से रखो'), 64)
fcs(6, 'worry', 'ध्यान रखें', f'पैसा {y("इनाम या सज़ा")} न बने', fcard('“नंबर कम आए, पॉकेट मनी बंद” से पैसे का डर बनता है') + fcard('बच्चे के सामने पैसे पर झगड़ा कम करें') + p('पैसे की बात आसान और खुली रखो।'), 64)
fc(7, col(head(f'ये अपने {y("family group")} में भेजें', 72) + fam() + f'<div style="background:{Y};color:#0B0B0D;border-radius:32px;padding:30px 36px;font-size:40px;font-weight:800;line-height:1.5">आपको बचपन में कितनी पॉकेट मनी मिलती थी? कमेंट करें।</div>'
   + t(FOOT_EDU + ' रक़म उदाहरण है, अपने हिसाब से तय करें।', 26, '#8d8d94'), 90, 1140, 38))
mv('fc', 'p4')

# =================== P5 (9 Dec 10:30) BB : subscriptions, NON-family test, HI ===================
bb(1, col(t('फ़ोन में “free trial” कब बंद की थी?', 46, G, 600) + head(f'हर महीने कटते {y("₹1,146")} की चार subscription', 88) + t('साल में कितना जाता है? →', 40, G), 150, 1060, 52))
bb(2, col(t('मान लो ये 4 चल रही हैं', 40, Y, 700) + stack(bbrow('वीडियो ऐप', '₹499'), bbrow('म्यूज़िक ऐप', '₹149'), bbrow('क्लाउड स्टोरेज', '₹199'), bbrow('एक और ऐप', '₹299'), gap=18) + t('कीमतें मानी हुई हैं, असली कीमत ऐप के हिसाब से अलग होगी।', 28, '#77777f'), 150, 1060, 34))
bb(3, col(t('साल का हिसाब', 40, Y, 700) + calc('₹1,146 × 12 महीने', '= साल भर में', '₹13,752') + t('इतने में 4 भूली हुई चीज़ें हर साल चलती रहती हैं।', 38, G), 150, 1060, 48))
bb(4, col(head(f'{y("3 क़दम")} में ऑडिट', 78) + stack(kr('1', 'सारी चालू subscription की लिस्ट बनाओ'), kr('2', 'पूछो: पिछले 30 दिन में कितनी बार इस्तेमाल की?'), kr('3', 'जो काम की नहीं, आज ही बंद करो'), gap=24), 150, 1060, 48))
bb(5, col(head(f'लिस्ट कहाँ {y("मिलेगी")}?', 78) + stack(kr('1', 'UPI app में AutoPay जैसा सेक्शन (नाम app के हिसाब से बदलता है)', fs=38), kr('2', 'Play Store / App Store की Subscriptions', fs=38), kr('3', 'बैंक और कार्ड का स्टेटमेंट', fs=38), gap=24), 150, 1060, 48))
bb(6, col(head(f'Free trial का {y("नियम")}', 78) + dk('trial शुरू करते ही फ़ोन में alarm लगा दो') + dk('बंद करने की तारीख़ से 1 दिन पहले का reminder') + dk('जो सच में चाहिए, वही paid रखो'), 150, 1060, 36))
bb(7, col(head(f'उस दोस्त को {y("भेजो")} जो कहता है “पैसे कहाँ गए”', 64) + YR('आपकी सबसे बेकार subscription कौन सी थी? कमेंट में बताओ।', 42)
    + t(FOOT_EDU + ' उदाहरण में कीमतें मानी हुई हैं।', 26, '#8d8d94'), 150, 1060, 48))
mv('bb', 'p5')

# =================== P6 (9 Dec 16:30) CH : shagun budget, HI ===================
L6 = 'शादी का सीज़न · शगुन बजट'
ch2(1, head(f'शादी का सीज़न: {sp("₹50,000",OR)} में सारे शगुन कैसे निपटाएँ?', 74) + bar('क़रीबी परिवार', '₹20,000', 560, BL) + bar('रिश्तेदार', '₹15,000', 420, OR) + bar('दोस्त', '₹10,000', 280, GR) + bar('ऑफ़िस / पड़ोस', '₹5,000', 140, '#7A5AF8'), L6)
ch2(2, head(f'क़दम 1: इस सीज़न की {sp("शादियाँ गिनो",OR)}', 62) + stack(card('1 क़रीबी परिवार'), card('2 रिश्तेदार'), card('2 दोस्त'), card('1 ऑफ़िस / पड़ोस'), card('कुल 6 शादियाँ (उदाहरण)', INK, '#fff')), L6)
ch2(3, head(f'क़दम 2: कुल बजट {sp("4 लिफ़ाफ़ों",OR)} में बाँटो', 62) + bar('क़रीबी परिवार 40%', '₹20,000', 560, BL) + bar('रिश्तेदार 30%', '₹15,000', 420, OR) + bar('दोस्त 20%', '₹10,000', 280, GR) + bar('ऑफ़िस / पड़ोस 10%', '₹5,000', 140, '#7A5AF8'), L6)
ch2(4, head(f'क़दम 3: हर शादी के {sp("हिस्से",OR)}', 62) + stack(card('क़रीबी परिवार: ₹20,000 ÷ 1 = <b>₹20,000</b>'), card('रिश्तेदार: ₹15,000 ÷ 2 = <b>₹7,500</b>'), card('दोस्त: ₹10,000 ÷ 2 = <b>₹5,000</b>'), card('ऑफ़िस / पड़ोस: ₹5,000 ÷ 1 = <b>₹5,000</b>'), card('जोड़: ₹20,000 + ₹15,000 + ₹10,000 + ₹5,000 = <b>₹50,000</b>', INK, '#fff', 34), gap=18), L6)
ch2(5, head(f'शगुन के साथ {sp("और ख़र्च",OR)} भी जोड़ो', 62) + card('कपड़े, आना-जाना, ठहरना, छोटा तोहफ़ा') + card('इनके लिए अलग रक़म लिखो, ताकि शगुन का बजट न टूटे') + card('अपने घर का बजट देखकर रक़म तय करो। ₹50,000 सिर्फ़ उदाहरण है।', '#FFF4D1', INK), L6)
ch2(6, head(f'{sp("उधार",OR)} लेकर शगुन नहीं', 66) + card('उधार या क्रेडिट कार्ड से शगुन दोगे तो आगे ब्याज और EMI का बोझ बढ़ सकता है') + card('रिश्ते निभाने के लिए बजट के अंदर रहना भी एक तरीक़ा है') + card('पहले पैसा अलग रखो, फिर शादी में जाओ', '#E7F6F0', INK), L6)
ch2(7, head('शादी का कार्ड आते ही ये घर में किसे भेजोगे?', 56) + fam(860) + card('Comment करें <b>SHAGUN</b>: आप इस सीज़न में कितनी शादियों में जा रहे हैं?', INK, '#fff', 34), L6, FOOT_EDU + ' रक़म और शादियों की गिनती उदाहरण है।')
mv('ch', 'p6')

# =================== P7 (9 Dec 20:30) AE : fake bank call, HI/MIX ===================
ae(1, col(f'<div style="font-size:170px;line-height:1">📞</div>' + head(f'“Bank se bol raha hoon, KYC update karna hai”: call aaye to {sp("kya karein?",RD)}', 74) + t('Ghar ke har bade-chhote ko ye jaan lena chahiye →', 40, LB), 150, 1070, 44), '⚠ SAVDHAN')
ae(2, col(head(f'Aisi call ka {sp("pattern",RD)}', 74) + box('Naam ya bank ki kuch details pehle se bata dete hain') + box('Jaldi ka dabaav: “abhi nahi kiya to account band ho jayega”') + box('Link ya APK bhejte hain, ya OTP maangte hain'), 150, 1070, 34), 'PEHCHAAN')
ae(3, col(head(f'Ye {sp("kabhi nahi",RD)} dena', 76) + stack(row('✕', 'OTP', '#1b2850', RD, '#fff', '#fff'), row('✕', 'UPI PIN ya ATM PIN', '#1b2850', RD, '#fff', '#fff'), row('✕', 'Card number, CVV, expiry', '#1b2850', RD, '#fff', '#fff'), row('✕', 'Screen share ya remote app ka access', '#1b2850', RD, '#fff', '#fff'), gap=24), 150, 1070, 44), 'MAT DO')
ae(4, col(head(f'Call par {sp("ye karo",Y)}', 78) + stack(row('✓', 'Call kaat do', '#1b2850', '#2A9D8F', '#fff', '#fff'), row('✓', 'Bank ke official app ya card ke peeche ke number se khud call karo', '#1b2850', '#2A9D8F', '#fff', '#fff'), row('✓', 'Bheja gaya link ya APK mat kholo', '#1b2850', '#2A9D8F', '#fff', '#fff'), gap=26), 150, 1070, 46), 'AISE BACHO')
ae(5, col(head(f'Paise kat gaye? {sp("Turant",Y)} ye karo', 70) + stack(row('1', 'Seedha 1930 par call karo', '#1b2850', RD, '#fff', '#fff'), row('2', 'cybercrime.gov.in par report karo', '#1b2850', RD, '#fff', '#fff'), row('3', 'Bank ko batakar card ya UPI block karwao', '#1b2850', RD, '#fff', '#fff'), gap=26) + t('Jitni jaldi report, madad milne ka mauka utna zyada.', 36, LB), 150, 1070, 44), 'PAISE KAT GAYE')
ae(6, col(head(f'Mummy-papa ko ye {sp("line",Y)} yaad dilao', 66) + fam() + box('“Bank ya sarkari office call par OTP ya PIN nahi maangta.”', 38), 150, 1070, 44), 'GHAR PAR')
ae(7, col(head(f'Family group mein {sp("bhejo",Y)}', 70) + fam(880) + f'<div style="background:{Y};color:{NAVY};border-radius:32px;padding:28px 34px;font-size:38px;font-weight:800;line-height:1.5">Aisi call kabhi aayi? Comment mein ek line mein batao.</div>'
    + t('Source: cybercrime.gov.in aur 1930 helpline (Gruh Mantralaya). Sirf shaikshik jaankari.', 25, '#8d9ac0'), 150, 1080, 34), 'SHARE')
mv('ae', 'p7')

# =================== P8 (9 Dec 23:00) FC : bill calendar story, HI ===================
fc(1, '<div class="abs" style="left:0;top:0;width:1080px;height:900px;background:radial-gradient(circle at 55% 45%,#4a3a2a 0%,#0B0B0D 68%)"></div>'
   f'<div class="abs" style="left:150px;top:30px">{face("worry",860)}</div><div class="abs" style="left:0;top:600px;width:1080px;height:750px;background:linear-gradient(rgba(11,11,13,0),#0B0B0D 28%)"></div>'
   f'<div class="abs" style="left:64px;top:70px;background:{Y};color:#0B0B0D;border-radius:40px;padding:10px 30px;font-size:34px;font-weight:800">₹400 × 12 = ₹4,800</div>'
   f'<div class="abs" style="left:64px;top:770px;width:960px;font-size:96px;font-weight:800;line-height:1.28">हर महीने {y("late fee")}<br>कहाँ जाती है?</div>'
   '<div class="abs" style="left:64px;top:1186px;width:900px;font-size:34px;font-weight:600;color:#b9b9c0">मम्मी की दीवार वाली तारीख़ें काम आएँगी</div>')
fcs(2, 'think', 'क़दम 1', f'सारे bill की {y("तारीख़ें")} लिखो', fcard('बिजली, फ़ोन-नेट, EMI, क्रेडिट कार्ड, स्कूल फ़ीस') + fcard('हर bill के आगे उसकी आख़िरी तारीख़') + p('एक कॉपी या दीवार वाले कैलेंडर में लिख लो।'), 64)
fcs(3, 'confident', 'क़दम 2', f'फ़ोन में {y("2 reminder")}', fcard('आख़िरी तारीख़ से 3 दिन पहले') + fcard('आख़िरी तारीख़ से 1 दिन पहले') + p('दो बार याद आने से चूक कम होती है।'), 64)
fcs(4, 'think', 'क़दम 3', f'सैलरी आते ही {y("अलग")} करो', fcard('ज़रूरी bills की रक़म पहले दिन अलग खाते में') + fcard('बाक़ी पैसे से ख़र्च चलाओ') + p('बिल का पैसा ख़र्च हो गया, तो ही देरी होती है।'), 64)
fcs(5, 'smile', 'क़दम 4', f'जहाँ ठीक हो, {y("auto-pay")}', fcard('EMI या fixed bill पर auto-pay सोच सकते हैं') + fcard('पर खाते में हमेशा काफ़ी पैसा रखना होगा') + p('पैसा कम पड़ा तो charge लग सकता है।'), 64)
fcs(6, 'worry', 'देर का असर', f'देर होने पर {y("क्या होता है")}', fcard('late fee या penalty लग सकती है') + fcard('क्रेडिट कार्ड पर ब्याज भी जुड़ सकता है') + fcard('क्रेडिट रिपोर्ट पर असर पड़ सकता है') + p('नियम हर कंपनी के अलग होते हैं, अपना bill देखो।'), 64)
fc(7, col(head(f'ये अपने {y("family group")} में भेजें', 72) + fam() + f'<div style="background:{Y};color:#0B0B0D;border-radius:32px;padding:30px 36px;font-size:40px;font-weight:800;line-height:1.5">आपके घर में bill की तारीख़ें कौन याद रखता है? कमेंट करें।</div>'
   + t(FOOT_EDU + ' ₹400 की late fee एक उदाहरण है।', 26, '#8d8d94'), 90, 1140, 38))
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
