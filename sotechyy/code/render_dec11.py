# render_dec11.py (helpers from render_dec10.py + SP from render_dec12.py): 12-13 Dec posts. BB chai Rs167 (E2 try 3), AE digital arrest, SP face_54 work-hours, PE AI expense prompt, SP face_38 nominee, FC old phone resale.
# base was: 10-11 Dec posts (BB SIP cost of delay, CH city vs city, AE AI voice scam, FC loan statement; PE deposit insurance, BB money meeting, CH AI bank complaint, FC yearly expenses)
# usage: python3 render_dec11.py <outdir> [repo_root]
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
# ---------- face cutouts + SP helper (from render_dec12.py, parametrised) ----------
def b64f(path, fmt='PNG'):
    b = io.BytesIO(); Image.open(os.path.join(REPO, path)).convert('RGBA').save(b, fmt)
    return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()
F54 = b64f('faces/cutouts/face_54_close_pinkfloral.png')
def b64j(path):
    b = io.BytesIO(); Image.open(os.path.join(REPO, path)).convert('RGB').save(b, 'JPEG', quality=92)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
F38 = b64j('faces/web/face_38_close_green.jpg')   # photo cover (cutout had background remnants)
def spx(pre, i, body, bg, mute, acc, n=7):
    S[f'{pre}_{i}'] = (f'<div style="width:1080px;height:1350px;background:{bg};color:#fff">{body}<div class="abs" style="right:60px;top:52px;font-size:26px;font-weight:700;color:{mute}">{i}/{n}</div>'
        f'<div class="abs" style="left:60px;top:1288px;font-size:24px;font-weight:700;color:{mute}">@sotechyy</div><div class="abs" style="right:60px;top:1288px;font-size:26px;font-weight:700;color:{acc}">{"" if i == n else "SWIPE →"}</div></div>')
def spcol(body, top=170, h=1060, gap=30): return f'<div class="col chk" style="left:60px;top:{top}px;width:960px;height:{h}px;gap:{gap}px">{body}</div>'
def scard(x, cbg, fs=44): return f'<div style="background:{cbg};border-radius:30px;padding:30px 36px;font-size:{fs}px;font-weight:600;line-height:1.55">{x}</div>'
def samt(a, b, c, cbg, acc, ink, sub, fs=46):
    return (f'<div style="display:flex;align-items:center;gap:26px;background:{cbg};border-radius:30px;padding:28px 34px"><div style="flex:none;background:{acc};color:{ink};border-radius:22px;padding:14px 22px;font-size:{fs}px;font-weight:800">{a}</div>'
            f'<div><div style="font-size:42px;font-weight:800">{b}</div><div style="font-size:31px;font-weight:500;color:{sub};line-height:1.4">{c}</div></div></div>')
def cover_sp(pre, face, bg, hl, acc):
    spx(pre, 1, f'<div class="abs" style="left:0;top:0;width:1080px;height:1350px;overflow:hidden"><img src="{face}" style="position:absolute;left:170px;top:400px;width:1000px"></div>'
        f'<div class="abs" style="left:60px;top:96px;width:960px;font-size:92px;font-weight:800;line-height:1.15">{hl}</div>'
        f'<div class="abs" style="left:0;top:1230px;width:1080px;height:120px;background:linear-gradient(rgba(0,0,0,0),{bg} 70%)"></div>', bg, '#fff', acc)

# =================== Q1 (12 Dec 20:30) BB : Rs167 a day, E2 try 3, HI ===================
bb(1, col(t('रोज़ की चाय, नाश्ता, छोटी डिलीवरी: ₹167', 44, G, 600) + head(f'₹167 रोज़ = लगभग ₹5,000 महीना। इसे उड़ाएँ या {y("20 साल")} लगाएँ?', 76) + t('गणित देखो, उदाहरण के साथ →', 40, G), 150, 1060, 52))
bb(2, col(t('पहले हिसाब लगाओ (उदाहरण)', 40, Y, 700) + stack(bbrow('रोज़ का छोटा ख़र्च', '₹167'), bbrow('महीने का (30 दिन)', '≈ ₹5,000'), bbrow('साल का', '≈ ₹60,000'), gap=16)
    + t('₹167 × 30 = ₹5,010, गिनती आसान रखने के लिए ₹5,000 माना है।', 30, '#77777f'), 150, 1060, 40))
bb(3, col(t('अगर ये ₹5,000 हर महीने SIP में जाएँ (उदाहरण)', 40, Y, 700) + calc('₹5,000 × 240 महीने = ₹12,00,000 लगाए', '20 साल बाद लगभग', '₹49.5 लाख') + t('12% सालाना सिर्फ़ गणित समझाने के लिए मान लिया है। असली रिटर्न घट-बढ़ सकते हैं, कोई गारंटी नहीं।', 30, '#77777f'), 150, 1060, 44))
bb(4, col(t('आधा कर दो: रोज़ ₹83', 40, Y, 700) + calc('₹2,500 × 240 महीने = ₹6,00,000 लगाए', '20 साल बाद लगभग', '₹24.7 लाख') + t('यानी चाय पूरी बंद नहीं करनी, सिर्फ़ आधा हिस्सा मोड़ना है।', 36, G), 150, 1060, 48))
bb(5, col(head(f'तीन छोटे {y("रास्ते")}', 76) + stack(bbrow('रोज़ ₹167, महीना ₹5,000', '₹49.5 लाख'), bbrow('रोज़ ₹83, महीना ₹2,500', '₹24.7 लाख'), bbrow('रोज़ ₹42, महीना ₹1,250', '₹12.4 लाख'), gap=18)
    + t('सब 20 साल, मानी हुई 12% पर। छोटी शुरुआत भी गिनती में आती है।', 34, G), 150, 1060, 40))
bb(6, col(head(f'शुरू करने से पहले {y("3 बातें")}', 76) + stack(kr('1', 'पहले emergency fund बनाओ'), kr('2', 'जितना आराम से निकल सके, उतनी ही रक़म से शुरू करो'), kr('3', 'अपनी ज़रूरत और जोखिम देखकर तय करो, ज़रूरत हो तो SEBI-registered सलाहकार से पूछो', fs=37), gap=22), 150, 1060, 48))
bb(7, col(head(f'ये अपने {y("family group")} में भेजो', 70) + fam() + YR('आपके घर का कौन सा रोज़ का छोटा ख़र्च चुपचाप बड़ा बन जाता है? कमेंट में बताओ।', 38)
    + t(FOOT_EDU + ' म्यूचुअल फंड निवेश बाज़ार जोखिम के अधीन हैं। 12% और सारी रक़म सिर्फ़ उदाहरण हैं।', 26, '#8d8d94'), 120, 1110, 36))
mv('bb', 'q1')

# =================== Q2 (12 Dec 23:00) AE : digital arrest, MIX ===================
ae(1, col(f'<div style="font-size:170px;line-height:1">📹</div>' + head(f'Video call par “police”: “Aap par case hai, ghar se mat hilo, bail ke liye {sp("₹40,000",RD)} bharo.” Asli ya thagi?', 68) + t('Pehle ye jaan lo →', 40, LB), 150, 1070, 40), '⚠ SAVDHAN')
ae(2, col(head(f'“Digital arrest” ka {sp("pattern",RD)}', 70) + box('SMS ya video call par khud ko CBI, police, customs ya ED ka afsar batate hain') + box('Kehte hain aap ya ghar ka koi drugs ya money laundering jaise case mein pakda gaya') + box('Camera on rakhne aur ghar se na hilne ko kehte hain, phir bail ke naam par online paise maangte hain', 40), 150, 1070, 30), 'PEHCHAAN')
ae(3, col(head(f'Sach ye hai: video call par {sp("arrest nahi",Y)} hota', 68) + box('I4C (Indian Cyber Crime Coordination Centre) ki advisory ke mutabik CBI, police, customs, ED ya judge aapko video call par arrest nahi karte') + box('Advisory ka message: “Don’t panic, stay alert”') + t('Source: I4C advisory, PTI report, Oct 2024', 28, '#8d9ac0'), 150, 1070, 34), 'SACH')
ae(4, col(head(f'Aisi call par ye {sp("mat karo",RD)}', 72) + stack(row('✕', 'Paise ya “bail” ke naam par ek bhi rupaya mat bhejo', '#1b2850', RD, '#fff', '#fff'), row('✕', 'Camera on rakhkar ghar mein mat baithe raho', '#1b2850', RD, '#fff', '#fff'), row('✕', 'OTP, PIN ya bank details mat batao', '#1b2850', RD, '#fff', '#fff'), gap=24), 150, 1070, 44), 'GALTI MAT KARO')
ae(5, col(head(f'Aisi call aaye to {sp("ye karo",Y)}', 72) + stack(row('✓', 'Call kaat do, ghabrao mat', '#1b2850', '#2A9D8F', '#fff', '#fff'), row('✓', 'Ghar ke kisi bade ya dost ko turant batao', '#1b2850', '#2A9D8F', '#fff', '#fff'), row('✓', 'Khud apne local police station se pata karo, call ke number se nahi', '#1b2850', '#2A9D8F', '#fff', '#fff'), gap=24), 150, 1070, 44), 'AISE BACHO')
ae(6, col(head(f'Paise chale gaye? {sp("Turant",Y)} ye karo', 70) + stack(row('1', 'Seedha 1930 par call karo', '#1b2850', RD, '#fff', '#fff'), row('2', 'cybercrime.gov.in par report karo', '#1b2850', RD, '#fff', '#fff'), row('3', 'Bank ko batakar card ya UPI block karwao', '#1b2850', RD, '#fff', '#fff'), gap=26) + t('Jitni jaldi report, madad milne ka mauka utna zyada.', 36, LB), 150, 1070, 44), 'PAISE KAT GAYE')
ae(7, col(head(f'Ye apne {sp("family group",Y)} mein bhejo', 66) + fam() + f'<div style="background:{Y};color:{NAVY};border-radius:32px;padding:30px 36px;font-size:40px;font-weight:800;line-height:1.5">Khaaskar mummy-papa ko. Kya aapke ghar mein kisi ko aisi call aayi hai? Comment mein batao.</div>'
    + t(FOOT_EDU + ' ₹40,000 sirf ek udaharan hai. Jaankari I4C advisory (PTI report, Oct 2024) ke anusaar.', 26, '#8d9ac0'), 120, 1110, 30), 'SHARE KARO')
mv('ae', 'q2')

# =================== Q3 (13 Dec 10:30) SP face_54 : work-hours price check, HI ===================
B3, C3, M3, A3, SB3 = '#3A1F6E', '#4D2C8C', '#b9a6e3', '#FFD35C', '#d6c9f2'
def s3(i, body): spx('s3', i, body, B3, M3, A3)
def y3(x): return f'<span style="color:{A3}">{x}</span>'
cover_sp('s3', F54, B3, f'₹12,000 का फ़ोन<br>आपके {y3("कितने घंटे")}<br>का है?', A3)
s3(2, spcol(head(f'कीमत नहीं, {y3("घंटे")} गिनो', 72) + scard('घंटे = कीमत ÷ एक घंटे की कमाई', C3) + scard('उदाहरण: महीने ₹24,000 कमाई, रोज़ 8 घंटे, 25 दिन = 200 घंटे। यानी एक घंटे के ₹120।', C3, 40) + f'<div style="font-size:30px;color:{M3}">सारे आँकड़े उदाहरण हैं। अपनी कमाई से ख़ुद गिनें।</div>'))
s3(3, spcol(f'<div style="color:{A3};font-size:40px;font-weight:700">उदाहरण A · ₹120 घंटा</div>' + head(f'₹12,000 का फ़ोन = {y3("100 घंटे")}', 66) + scard('100 घंटे यानी 8-घंटे के लगभग 12.5 दिन की पूरी मेहनत।', C3) + scard('सोचो: क्या ये फ़ोन इतने दिन की मेहनत के लायक है?', C3)))
s3(4, spcol(f'<div style="color:{A3};font-size:40px;font-weight:700">उदाहरण B · ₹300 घंटा</div>' + head(f'वही फ़ोन = {y3("40 घंटे")}', 70) + scard('महीने ₹60,000 कमाई मानें तो 8-घंटे के 5 दिन।', C3) + scard('कीमत वही है, पर आपके लिए उसका वज़न अलग है।', C3)))
s3(5, spcol(head(f'छोटे ख़र्च भी {y3("गिनो")}', 70) + samt('₹250', 'एक डिलीवरी ऑर्डर', 'उदाहरण A में लगभग 2 घंटे, B में लगभग 50 मिनट', C3, A3, B3, SB3) + samt('₹5,000', 'महीने के छोटे ऑर्डर', 'उदाहरण A में लगभग 42 घंटे, B में लगभग 17 घंटे', C3, A3, B3, SB3) + f'<div style="font-size:30px;color:{M3}">42 घंटे = 120 की दर से ₹5,000 ÷ ₹120, 17 घंटे = ₹5,000 ÷ ₹300।</div>'))
s3(6, spcol(head(f'ख़रीदने से पहले {y3("3 सवाल")}', 70) + scard('1. इसके लिए मैं कितने घंटे काम करूँगा/करूँगी?', C3) + scard('2. 24 घंटे रुककर भी क्या मुझे ये चाहिए?', C3) + scard('3. EMI है तो कुल रक़म जोड़ी, सिर्फ़ किस्त नहीं?', C3)))
s3(7, spcol(head(f'ये अपने {y3("family group")} में भेजें', 70) + f'<div style="background:{A3};color:{B3};border-radius:34px;padding:34px 40px;font-size:42px;font-weight:800;line-height:1.45">आपकी आख़िरी बड़ी ख़रीद कितने घंटे की कमाई थी? कमेंट में बताएँ।</div>'
            + f'<div style="font-size:29px;color:{SB3};line-height:1.6">{FOOT_EDU}। सारी रक़म और कमाई उदाहरण हैं।</div>'))

# =================== Q4 (13 Dec 16:30) PE : AI expense sheet prompt, MIX ===================
def pcard(x, fs=40, bg='#fff'): return f'<div style="background:{bg};border-radius:26px;padding:26px 32px;font-size:{fs}px;font-weight:600;line-height:1.5">{x}</div>'
def pbox(x, fs=33): return f'<div style="background:{PI};color:#F4ECDD;border-radius:26px;padding:28px 32px;font-size:{fs}px;font-weight:500;line-height:1.6">{x}</div>'
LB4 = 'AI SE HISAAB'
pe2(1, pcol(head(f'Mahine ke end mein poochte ho “paisa gaya kahan?” {sp("AI",COR)} 5 minute mein bata sakta hai', 66) + t('Bas ye 4 steps →', 40), 28), LB4)
pe2(2, pcol(t('STEP 1', 36, COR, 800) + head('Sirf zaroori lines copy karo', 66) + pcard('Bank ya UPI SMS ya statement se: tareekh, rakam, kahan kharch hua') + pcard('Poora mahina ek hi baar mein paste karo'), 34), LB4)
pe2(3, pcol(t('STEP 2 · PRIVACY', 36, COR, 800) + head(f'Paste karne se pehle {sp("hata do",COR)}', 62) + stack(row('✕', 'Account number, card number', '#fff', COR, '#fff', PI, 38), row('✕', 'OTP, PIN, password', '#fff', COR, '#fff', PI, 38), row('✕', 'Poora naam, pata, phone number', '#fff', COR, '#fff', PI, 38), gap=18), 30), LB4)
pe2(4, pcol(t('STEP 3 · PROMPT', 36, COR, 800) + head('Ye prompt AI ko do', 62) + pbox('“Neeche meri kharcha list hai. Inhe categories mein baanto: khana, kiraya, bill, aana-jaana, shopping, EMI, baaki. Har category ka total aur top 3 bade kharche batao. Aakhir mein 2 jagah batao jahan kharcha kam ho sakta hai.”') + t('Phir apni list us ke neeche paste karo.', 32), 28), LB4)
pe2(5, pcol(t('STEP 4 · NATIJA PADHO', 36, COR, 800) + head('Aisa jawab mil sakta hai', 62) + ps('Kiraya', '₹12,000', 34) + ps('Khana', '₹9,000', 34) + ps('Shopping', '₹5,000', 34) + ps('Bill + aana-jaana', '₹7,000', 34) + ps('EMI + baaki', '₹5,000', 34) + t('Udaharan: mahine ka kul ₹38,000. Sab rakam assumed example hain.', 27), 18), LB4)
pe2(6, pcol(head(f'AI se pehle ye {sp("check",COR)} karo', 68) + stack(row('1', 'Total khud calculator se milao, AI ginti mein galti kar sakta hai', '#fff', COR, '#fff', PI, 36), row('2', 'Galat category dikhe to AI ko theek karwao', '#fff', COR, '#fff', PI, 36), row('3', 'AI ki salah sirf idea hai, financial advice nahi', '#fff', COR, '#fff', PI, 36), gap=20), 30), LB4)
pe2(7, pcol(head(f'Ye us dost ko bhejo jo kehta hai “{sp("salary kahan jaati hai",COR)}”', 58) + fam(860) + YR('Aapki sabse badi category kaunsi nikalti hai? Comment mein batao.', 38) + t(FOOT_EDU + ' Sab rakam udaharan hain.', 26, '#8a7f6b'), 28), LB4)
mv('pe', 'q4')

# =================== Q5 (13 Dec 20:30) SP face_38 : bank nominee rule, HI ===================
B5, C5, M5, A5, SB5 = '#7A1F3D', '#942A4E', '#e3a9bd', '#FFD35C', '#f3cfdb'
def s5(i, body): spx('s5', i, body, B5, M5, A5)
def y5(x): return f'<span style="color:{A5}">{x}</span>'
spx('s5', 1, f'<img src="{F38}" style="position:absolute;left:0;top:380px;width:1080px;height:970px;object-fit:cover;object-position:50% 0">'
    f'<div class="abs" style="left:0;top:380px;width:1080px;height:140px;background:linear-gradient({B5} 10%,rgba(122,31,61,0))"></div>'
    f'<div class="abs" style="left:60px;top:96px;width:960px;font-size:92px;font-weight:800;line-height:1.15">मम्मी-पापा के<br>बैंक खाते में<br>{y5("nominee")} है?</div>'
    f'<div class="abs" style="left:0;top:1230px;width:1080px;height:120px;background:linear-gradient(rgba(0,0,0,0),{B5} 70%)"></div>', B5, '#fff', A5)
s5(2, spcol(head(f'nominee क्यों {y5("ज़रूरी")}', 72) + scard('खाताधारक न रहें, तो पैसा किसे मिलेगा, ये सवाल घर पर अचानक आ सकता है।', C5, 42) + scard('खाते में नाम दर्ज हो तो बैंक के पास साफ़ नाम होता है।', C5, 42) + f'<div style="font-size:29px;color:{M5};line-height:1.5">वसीयत और क़ानूनी वारिस के नियम अलग होते हैं। ज़रूरत हो तो बैंक या वकील से पूछें।</div>'))
s5(3, spcol(f'<div style="color:{A5};font-size:40px;font-weight:700">नया नियम · 1 नवंबर 2025 से</div>' + head(f'जमा खाते में {y5("4 तक")} nominee', 70) + scard('वित्त मंत्रालय (PIB) के अनुसार ग्राहक एक खाते में 4 लोगों तक को nominee बना सकते हैं।', C5, 42) + scard('दो तरीक़े हैं: साथ-साथ या क्रम से।', C5)))
s5(4, spcol(f'<div style="color:{A5};font-size:40px;font-weight:700">तरीक़ा 1 · साथ-साथ</div>' + head(f'हर किसी का {y5("हिस्सा")}', 70) + scard('हर nominee का हिस्सा (%) लिखना होता है, कुल 100%।', C5) + samt('उदाहरण', 'माँ 50%, भाई 25%, बहन 25%', 'कुल = 100%', C5, A5, B5, SB5, 30) + f'<div style="font-size:29px;color:{M5}">ये सिर्फ़ उदाहरण है, सलाह नहीं।</div>'))
s5(5, spcol(f'<div style="color:{A5};font-size:40px;font-weight:700">तरीक़ा 2 · क्रम से</div>' + head(f'पहले नहीं रहे तभी {y5("अगला")}', 64) + scard('nominee की क्रम-सूची बनती है। अगला nominee तब आता है जब ऊपर वाला न रहे।', C5, 42) + scard('लॉकर और सेफ़-कस्टडी में सिर्फ़ क्रम वाला तरीक़ा चलता है (PIB)।', C5, 42)))
s5(6, spcol(head(f'आज के {y5("3 काम")}', 74) + scard('1. माता-पिता के हर खाते में देखें: nominee का नाम है या नहीं?', C5, 41) + scard('2. नाम और रिश्ता सही लिखा है, ये मिलाएँ।', C5, 41) + scard('3. बदलाव की प्रक्रिया हर बैंक की अलग हो सकती है, बैंक से पूछें।', C5, 41)))
s5(7, spcol(head(f'ये अपने {y5("family group")} में भेजें', 70) + f'<div style="background:{A5};color:{B5};border-radius:34px;padding:34px 40px;font-size:42px;font-weight:800;line-height:1.45">आपके घर में nominee किसने चेक करवाया है? कमेंट में बताएँ।</div>'
            + f'<div style="font-size:27px;color:{SB5};line-height:1.6">जानकारी PIB, वित्त मंत्रालय (23 अक्टूबर 2025) के अनुसार। हम सरकार से जुड़े नहीं हैं। {FOOT_EDU}, क़ानूनी सलाह भी नहीं। बैंक की प्रक्रिया अलग हो सकती है।</div>'))

# =================== Q6 (13 Dec 23:00) FC : sell old phone safely, HI ===================
fcs(1, 'worry', 'पुराना फ़ोन ₹6,000 में बिक रहा है?', f'बेचने से पहले ये {y("6 काम")} ज़रूर करो', t('वरना UPI, फ़ोटो, चैट सब आगे जा सकते हैं →', 38, G), 70)
fcs(2, 'shock', 'ख़तरा कहाँ है?', f'फ़ोन में सिर्फ़ फ़ोन नहीं, {y("आपकी ज़िंदगी")} है', fcard('बैंक और UPI ऐप, फ़ोटो, WhatsApp चैट, सेव्ड पासवर्ड...') + fcard('सही से reset न किया तो ये नए मालिक के हाथ लग सकते हैं।'), 62)
fcs(3, 'think', 'काम 1 और 2', f'{y("बैकअप")} लो, फिर ऐप से logout', stack(kr('1', 'फ़ोटो, contacts और WhatsApp चैट का बैकअप लो', fs=38), kr('2', 'बैंक और UPI ऐप से logout करो, फिर ऐप हटा दो', fs=38), gap=20), 66)
fcs(4, 'confident', 'काम 3 और 4', f'अकाउंट {y("हटाओ")}, SIM निकालो', stack(kr('3', 'Google या Apple अकाउंट से sign-out करो, Find My Device बंद करो', fs=37), kr('4', 'SIM और SD कार्ड निकाल लो', fs=38), gap=20), 66)
fcs(5, 'smile', 'काम 5 और 6', f'{y("Factory reset")} करके देखो', stack(kr('5', 'Settings में Factory reset चुनो (नाम फ़ोन के हिसाब से अलग हो सकता है)', fs=36), kr('6', 'reset के बाद फ़ोन चालू करके देखो, सेटअप स्क्रीन आई?', fs=38), gap=20), 66)
fcs(6, 'think', 'बेचने के बाद', f'एक बार {y("दोबारा देखो")}', fcard('Google या Apple अकाउंट के Devices में पुराना फ़ोन हटा है या नहीं देखो') + fcard('बैंक SMS अलर्ट अब सिर्फ़ आपके नए फ़ोन पर आ रहे हैं, ये चेक करो') + fcard('कोई शक हो तो पासवर्ड बदल लो', 40), 66)
fc(7, col(head(f'ये अपने {y("family group")} में भेजो', 70) + f'<div style="align-self:center">{face("smile", 360)}</div>' + YR('आपने आख़िरी फ़ोन बेचने से पहले reset किया था? कमेंट में बताओ।', 38)
    + t(FOOT_EDU + ' Settings के नाम फ़ोन मॉडल के हिसाब से अलग हो सकते हैं। ₹6,000 सिर्फ़ उदाहरण है।', 26, '#8d8d94'), 120, 1110, 30))
mv('fc', 'q6')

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
PRE = ['q1', 'q2', 's3', 'q4', 's5', 'q6']
sh = Image.new('RGB', (7 * 300, 3 * 375), '#ff00ff')
for half in (0, 1):
    sh = Image.new('RGB', (7 * 300, 3 * 375), '#ff00ff')
    for r, pre in enumerate(PRE[half * 3:half * 3 + 3]):
        for i in range(N):
            sh.paste(Image.open(f'{OUT}/{pre}_{i+1}.png').convert('RGB').resize((296, 371)), (i * 300 + 2, r * 375 + 2))
    sh.save(f'{OUT}/contact{half+1}.jpg', quality=85)
print('ok', len(S))
