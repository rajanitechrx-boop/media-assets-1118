# render_dec6.py : 6-7 Dec posts. CH (Rs500 note), PE (phone update), BB (winter bill), AE (SIM binding), LG (solar), FC (wrong UPI)
# usage: python3 render_dec6.py <outdir> [repo_root]   (family art is cropped from s/d4fc-7.png)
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

# ================= CH : Rs 500 note, 3 checks (Hindi) =================
INK = '#17202E'; BL = '#2563EB'; OR = '#F97316'; GR = '#0F9D76'
def ch(i, body, src=''):
    S[f'ch_{i}'] = (f'<div style="width:1080px;height:1350px;background:#E9EDF3;color:{INK}"><div class="abs" style="left:40px;top:40px;width:1000px;height:1200px;background:#fff;border-radius:44px"></div>'
        f'<div class="abs" style="left:88px;top:82px;font-size:29px;font-weight:700;color:{BL}">₹500 नोट की जाँच</div><div class="abs" style="right:88px;top:82px;font-size:27px;font-weight:700;color:#98a2b3">{i}/7</div>'
        + col(body, 140, 1010, 34, 88, 904) +
        f'<div class="abs" style="left:88px;top:1168px;width:904px;font-size:22px;line-height:1.5;color:#8a93a3">{src}</div>{dots(i-1,"#c3cad6",BL)}{foot(BL,i==7)}</div>')
def note(hi=()):
    # schematic only: no portrait, emblem or real design; zones highlighted for the check being explained
    def z(k): return OR if k in hi else '#A9B0B8'
    def sw(k): return 12 if k in hi else 5
    return f'''<div><svg width="904" height="420" viewBox="0 0 904 420">
<rect x="6" y="6" width="892" height="408" rx="26" fill="#DDE0E3" stroke="#B9BFC6" stroke-width="6"/>
<g stroke="{z('lines')}" stroke-width="{sw('lines')+3}" stroke-linecap="round">''' + ''.join(f'<path d="M24 {150+j*30} l34 -14 M880 {150+j*30} l-34 -14"/>' for j in range(5)) + f'''</g>
<rect x="96" y="238" width="100" height="120" rx="14" fill="none" stroke="{z('reg')}" stroke-width="{sw('reg')}"/><text x="146" y="312" font-size="38" font-weight="800" fill="#5b626b" text-anchor="middle" font-family="Poppins">500</text>
<circle cx="345" cy="200" r="104" fill="#C9CDD2" stroke="{z('face')}" stroke-width="{sw('face')}"/><text x="345" y="212" font-size="34" font-weight="700" fill="#5b626b" text-anchor="middle" font-family="Poppins">चित्र</text>
<rect x="525" y="26" width="26" height="368" rx="6" fill="{'#2A9D8F' if 'thread' in hi else '#8f979f'}" stroke="{z('thread')}" stroke-width="{sw('thread') if 'thread' in hi else 0}"/>
<ellipse cx="715" cy="165" rx="105" ry="125" fill="#EEF0F2" stroke="{z('wm')}" stroke-width="{sw('wm')}" stroke-dasharray="{'0' if 'wm' in hi else '14 12'}"/><text x="715" y="177" font-size="32" font-weight="600" fill="#9aa1a9" text-anchor="middle" font-family="Poppins">watermark</text>
<rect x="610" y="308" width="232" height="78" rx="14" fill="none" stroke="{z('num')}" stroke-width="{sw('num')}"/><text x="726" y="364" font-size="52" font-weight="800" fill="{'#0F766E' if 'num' in hi else '#5b626b'}" text-anchor="middle" font-family="Poppins">₹500</text>
</svg><div style="font-size:22px;font-weight:600;color:#98a2b3;text-align:center;margin-top:6px">सिर्फ़ समझाने का चित्र, असली नोट का डिज़ाइन नहीं</div></div>'''
SRC5 = 'Source: RBI, paisaboltahai.rbi.org.in (₹500, महात्मा गांधी नई सीरीज़)।'
def card(x, bg='#F2F4F7', fg=INK, fs=36): return f'<div style="background:{bg};color:{fg};border-radius:30px;padding:28px 34px;font-size:{fs}px;font-weight:600;line-height:1.6">{x}</div>'
ch(1, head(f'आपके पर्स का ₹500 {sp("असली",OR)} है?', 78) + note() + t('नोट लेते ही ये 3 जगह जाँच लें', 42, INK, 700))
ch(2, head(f'जाँच 1: {sp("रोशनी",OR)} के सामने रखें', 62) + note(('wm',)) + card('सादी दिखने वाली जगह में गांधी जी का चित्र और “500” का watermark उभरकर दिखना चाहिए'), SRC5)
ch(3, head(f'जाँच 2: नोट को {sp("तिरछा",OR)} करें', 62) + note(('thread', 'num')) + card('Security thread का रंग हरे से नीला होता है<br>नीचे दाईं ओर ₹500 का रंग भी हरे से नीला होता है'), SRC5)
ch(4, head(f'जाँच 3: उँगली से {sp("छूकर",OR)} देखें', 62) + note(('face', 'lines')) + card('गांधी जी का चित्र, अशोक स्तंभ, किनारों की 5 लकीरें और ₹500 वाला गोला उभरी छपाई में होते हैं'), SRC5)
ch(5, head(f'दो और {sp("पहचान",OR)}', 66) + note(('reg',)) + stack(row('1', 'रोशनी में देखने पर “500” की आर-पार (see-through) आकृति पूरी दिखती है', '#F2F4F7', BL, '#fff', INK, 33), row('2', 'नंबर पैनल के अंक छोटे से बड़े होते जाते हैं', '#F2F4F7', BL, '#fff', INK, 33)), SRC5)
ch(6, head(f'शक हो तो {sp("क्या करें",OR)}?', 70) + stack(row('✓', 'नोट आगे किसी को न चलाएँ', '#F2F4F7', GR, '#fff', INK), row('✓', 'बैंक में दिखाकर पक्का करवाएँ', '#F2F4F7', GR, '#fff', INK), row('✓', 'साथ में असली नोट रखकर एक-एक पहचान मिलाएँ', '#F2F4F7', GR, '#fff', INK)) + card('जान-बूझकर नक़ली नोट चलाना अपराध है', '#FDECEC', '#B42318', 38), 'एक पहचान से फ़ैसला न करें, सारी पहचान मिलाकर देखें।')
ch(7, head('घर और दुकान वालों को ये भेजें', 56) + fam(860) + card('Comment करें <b>NOTE</b>: इनमें से कौन-सी पहचान आप पहली बार जान रहे हैं?', INK, '#fff', 34), 'सिर्फ़ शैक्षिक जानकारी, वित्तीय सलाह नहीं। पूरी पहचान RBI की वेबसाइट पर देखें।')

# ================= PE : big phone update (English) =================
PI = '#1b1b1b'; COR = '#B03A2E'; HL = '#FFD35C'
def mark(x): return f'<span style="background:linear-gradient(transparent 60%,{HL} 60%)">{x}</span>'
def pe(i, body):
    S[f'pe_{i}'] = (f'<div style="width:1080px;height:1350px;background:#F4ECDD;color:{PI}"><div class="abs" style="left:72px;top:62px;font-size:26px;font-weight:700;letter-spacing:3px;color:{COR}">SOTECHYY · PHONE CARE</div>'
        f'<div class="abs" style="right:72px;top:62px;font-size:26px;font-weight:700;color:#8a7f6b">{i}/7</div>{body}{dots(i-1,"#d8cdb8",COR)}{foot(COR,i==7)}</div>')
def icon(k, size=170):
    st = f'stroke="{COR}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    g = {'backup': f'<path d="M55 140 C25 140 18 98 52 90 C48 52 108 36 124 72 C158 60 186 98 160 128 C156 136 148 140 140 140" {st}/><path d="M100 176 V100 M74 124 L100 98 L126 124" {st}/>',
         'space': f'<rect x="40" y="30" width="120" height="140" rx="18" {st}/><rect x="56" y="112" width="88" height="42" rx="8" fill="{HL}"/><path d="M62 62 H138 M62 88 H112" {st}/>',
         'power': f'<rect x="30" y="62" width="126" height="76" rx="16" {st}/><path d="M168 86 V114" {st}/><path d="M104 70 L74 106 H96 L84 132 L118 94 H96 Z" fill="{HL}" stroke="{COR}" stroke-width="5" stroke-linejoin="round"/>',
         'wifi': f'<path d="M28 82 C70 42 130 42 172 82 M54 112 C80 86 120 86 146 112 M80 140 C92 128 108 128 120 140" {st}/><circle cx="100" cy="166" r="11" fill="{COR}"/>',
         'stop': f'<path d="M100 28 L180 168 H20 Z" {st}/><path d="M100 82 V122" {st}/><circle cx="100" cy="146" r="7" fill="{COR}"/>'}[k]
    return f'<svg width="{size}" height="{size}" viewBox="0 0 200 200">{g}</svg>'
pe(1, col(f'<div style="font-size:38px;font-weight:600;color:#6b6253">“Update available. Install now?”</div>' + head(f'Big phone update? Do these {mark("4 things")} first', 100)
    + t('Two minutes now can save your photos and a stuck phone later.', 40, '#444')
    + f'<div style="display:flex;justify-content:space-between;border-top:3px solid {PI};border-bottom:3px solid {PI};padding:30px 0">' + ''.join(icon(k, 170) for k in ['backup', 'space', 'power', 'wifi']) + '</div>', 140, 1080, 46))
def step(i, num, ic, title, why, todo):
    pe(i, f'<div class="abs" style="left:72px;top:140px;font-size:230px;font-weight:800;line-height:1.1;color:{COR}">{num}.</div><div class="abs" style="right:90px;top:170px">{icon(ic,230)}</div>'
       + col(head(title, 76) + t(why, 39, '#444') + f'<div style="background:#fff;border-left:14px solid {COR};border-radius:22px;padding:32px 38px"><div style="font-size:28px;font-weight:700;letter-spacing:2px;color:{COR}">DO THIS</div><div style="font-size:39px;font-weight:700;line-height:1.5">{todo}</div></div>', 440, 780, 40))
step(2, 1, 'backup', 'Back up first', 'Updates usually go fine. If one does not, a backup is what saves your photos and chats.', 'Turn on cloud backup or copy photos to a computer. Run a chat backup too.')
step(3, 2, 'space', 'Free up space', 'An update needs room to download and install. A nearly full phone can fail midway.', 'Check the update size on screen, then keep a few GB extra free.')
step(4, 3, 'power', 'Charge the phone', 'A phone that switches off during installation can get stuck.', 'Keep it above 50% and leave it plugged in while it installs.')
step(5, 4, 'wifi', 'Use trusted Wi-Fi', 'Big updates can eat your daily mobile data and take longer on a weak signal.', 'Use home Wi-Fi, and pick a time when you do not need the phone.')
pe(6, f'<div class="abs" style="right:90px;top:150px">{icon("stop",230)}</div>' + col(head(f'Update only from {mark("Settings")}', 76)
    + t('Open Settings, then Software update. The exact menu name differs by phone.', 40, '#444')
    + stack(row('✕', 'No “update” APK files sent on chat', '#fff', COR, '#fff', PI), row('✕', 'No update links in SMS or pop-up ads', '#fff', COR, '#fff', PI), row('✕', 'No OTP to a caller who offers to “update” your phone', '#fff', COR, '#fff', PI)), 395, 840, 28))
pe(7, col(head(f'Who at home presses {mark("Install")} without reading?', 66) + fam()
    + f'<div style="background:{PI};color:#fff;border-radius:32px;padding:32px 38px;font-size:38px;font-weight:700;line-height:1.5">Send this to them. Comment UPDATE if you back up first.</div>'
    + t('General tech tips, for education only. Steps differ by phone; check your brand’s official support page.', 26, '#6b6253'), 140, 1090, 34))

# ================= BB : winter electricity bill (Hinglish) =================
Y = '#FFC93C'
def y(x): return sp(x, Y)
def bb(i, body):
    S[f'bb_{i}'] = f'<div style="width:1080px;height:1350px;background:#0B0B0D;color:#fff"><div class="abs" style="right:72px;top:62px;font-size:26px;font-weight:700;color:#66666e">{i}/7</div>{body}{dots(i-1,"#3a3a3f",Y)}{foot("#8a8a92",i==7)}</div>'
G = '#b9b9c0'
def calc(a, b, c): return f'<div style="background:#1A1A20;border-radius:34px;padding:36px 40px"><div style="font-size:38px;font-weight:600;color:{G};line-height:1.6">{a}</div><div style="font-size:44px;font-weight:700;line-height:1.6">{b}</div><div style="font-size:120px;font-weight:800;line-height:1.3;color:{Y}">{c}</div></div>'
A = '<div style="font-size:26px;font-weight:500;color:#77777f;line-height:1.6">Maana: ₹8 per unit. Aapka rate aur istemaal alag ho sakta hai.</div>'
bb(1, col(t('Papa: “Geyser band kiya?!”', 46, G, 600) + head(f'Sardi ka bijli bill {y("₹2,100")} kaise badh sakta hai?', 100) + t('3 cheezon ka seedha hisaab →', 40, G) + A, 150, 1060, 52))
bb(2, col(t('Pehle ye formula', 40, Y, 700) + head('Bill “unit” mein banta hai', 82) + f'<div style="background:{Y};color:#0B0B0D;border-radius:36px;padding:48px 40px;font-size:56px;font-weight:800;line-height:1.55;text-align:center">Watt × ghante ÷ 1000<br>= unit</div>'
    + t('1000 watt ki cheez 1 ghanta chale = 1 unit. Watt appliance ke label par likha hota hai.', 40, G), 150, 1060, 52))
bb(3, col(t('1 · Geyser', 40, Y, 700) + head('Roz 1 ghanta', 84) + calc('2000 W × 1 ghanta × 30 din', '= 60 unit', '₹480') + t('Har mahine, sirf geyser ka. Thermostat band-chalu kare to kam bhi ho sakta hai.', 36, G) + A, 150, 1060, 38))
bb(4, col(t('2 · Room heater', 40, Y, 700) + head('Roz 3 ghante', 84) + calc('2000 W × 3 ghante × 30 din', '= 180 unit', '₹1,440') + t('Teeno mein sabse bada hissa. Maana ki poori power par chala.', 36, G) + A, 150, 1060, 38))
bb(5, col(t('3 · Paani wali rod', 40, Y, 700) + head('Roz aadha ghanta', 84) + calc('1500 W × 0.5 ghanta × 30 din', '= 22.5 unit', '₹180') + t('Bucket mein haath daalne se pehle switch band karke plug nikaalein.', 36, G) + A, 150, 1060, 38))
def bbrow(a, b): return f'<div style="display:flex;justify-content:space-between;align-items:center;gap:20px;background:#1A1A20;border-radius:30px;padding:34px 36px"><div style="font-size:37px;font-weight:600;line-height:1.5">{a}</div><div style="font-size:52px;font-weight:800;color:{Y};white-space:nowrap">{b}</div></div>'
bb(6, col(head(f'2 chhote badlaav, {y("₹720")} mahine ki bachat', 72) + stack(bbrow('Heater roz 3 ki jagah 2 ghante', '₹480'), bbrow('Geyser roz 1 ghante ki jagah 30 minute', '₹240'), gap=24)
    + t('Aur: kamre ke darwaze-khidki band rakho, aur ek ke baad ek nahao taaki paani dobara garam na karna pade.', 38, G) + A, 150, 1060, 48))
bb(7, col(head(f'Ye ghar ke {y("group")} mein bhejo', 70) + fam() + f'<div style="background:{Y};color:#0B0B0D;border-radius:32px;padding:30px 36px;font-size:40px;font-weight:800;line-height:1.5">Comment BIJLI: aapke ghar sardi mein sabse zyada kya chalta hai?</div>'
    + t('Sirf shaikshik jaankari. Hisaab maane hue numbers par hai; asli bill aapke bijli slab aur istemaal par depend karta hai.', 27, '#8d8d94'), 120, 1110, 36))

# ================= AE : WhatsApp SIM binding (Hinglish) =================
NAVY = '#101a33'; LB = '#b4bddb'; RD = '#FF5A4F'
def ae(i, body, tag):
    S[f'ae_{i}'] = (f'<div style="width:1080px;height:1350px;background:{NAVY};color:#fff"><div class="abs" style="left:72px;top:56px;background:{Y};color:{NAVY};border-radius:60px;padding:10px 32px;font-size:30px;font-weight:800">{tag}</div>'
        f'<div class="abs" style="right:72px;top:66px;font-size:28px;font-weight:700;color:#8d9ac0">{i}/7</div>{body}{dots(i-1,"#2c3a63",Y)}{foot("#8d9ac0",i==7)}</div>')
def sim(size=260, c=Y):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 200 200"><path d="M46 18 H122 L162 58 V182 H46 Z" fill="{c}"/><rect x="70" y="86" width="68" height="68" rx="12" fill="none" stroke="{NAVY}" stroke-width="8"/><path d="M104 86 V154 M70 120 H138" stroke="{NAVY}" stroke-width="7"/></svg>'
def box(x, fs=37): return f'<div style="background:#1b2850;border-radius:30px;padding:28px 34px;font-size:{fs}px;font-weight:600;line-height:1.55">{x}</div>'
ae(1, col(sim(270) + head(f'Number wali SIM phone mein nahi, to {sp("WhatsApp band?",RD)}', 86) + t('Sarkari SIM-binding niyam, 1 January 2027 se. Ghar ka har phone abhi check karo →', 40, LB), 150, 1070, 50), '⚠ DHYAN DO')
ae(2, col(head(f'Niyam kya kehta hai?', 74) + box('Messaging app usi SIM se juda rahe jisse account bana hai') + box('Wo SIM phone mein na ho, to app kaam karna band kar sakta hai') + box(f'App companies ke liye deadline {sp("31 December 2026",Y)}, lagu 1 January 2027 se') + box('WhatsApp, Telegram, Signal jaise apps shamil hain'), 150, 1070, 26), 'NIYAM')
ae(3, col(head(f'Kin logon ko {sp("dikkat",RD)} ho sakti hai?', 68) + stack(row('1', 'WhatsApp wala number kisi doosre phone mein laga hai', '#1b2850', RD, '#fff', '#fff'), row('2', 'Wo SIM band padi hai ya recharge na hone se deactivate ho gayi', '#1b2850', RD, '#fff', '#fff'), row('3', 'Number badal liya, par WhatsApp purane number par hi hai', '#1b2850', RD, '#fff', '#fff'), row('4', 'Computer par WhatsApp Web: baar-baar logout ho sakta hai, QR se dobara jodna padega', '#1b2850', RD, '#fff', '#fff')), 150, 1070, 44), 'CHECK')
ae(4, col(head(f'Aaj ye {sp("3 kaam",Y)} karo', 78) + stack(row('✓', 'WhatsApp > Settings > apni profile mein dekho: kaunsa number hai', '#1b2850', '#2A9D8F', '#fff', '#fff'), row('✓', 'Wahi SIM usi phone mein lagao aur use chalu rakho', '#1b2850', '#2A9D8F', '#fff', '#fff'), row('✓', 'Number badal gaya hai to WhatsApp ke “Change number” option se update karo', '#1b2850', '#2A9D8F', '#fff', '#fff'), gap=26), 150, 1070, 50), 'AAJ KARO')
ae(5, col(head(f'Mummy-papa ka phone {sp("bhi",Y)} dekho', 72) + fam() + box('Poochho: “WhatsApp wala number kaunsa hai, aur wo SIM kis phone mein hai?”', 38), 150, 1070, 44), 'GHAR PAR')
ae(6, col(f'<div style="font-size:190px;font-weight:800;line-height:1;color:{RD}">✕</div>' + head(f'“SIM verify karna hai” call aaye to {sp("OTP mat do",Y)}', 70) + box('Naye niyam ke naam par aaya link ya APK mat kholo. Setting sirf app aur apne phone ke andar check karo.') + box('Thagi ho jaaye to turant 1930 par call karo ya cybercrime.gov.in par report karo'), 150, 1070, 32), '⚠ SAVDHAN')
ae(7, col(head(f'Family group mein {sp("bhejo",Y)}, kisi ka WhatsApp band na ho', 62) + fam(880) + f'<div style="background:{Y};color:{NAVY};border-radius:32px;padding:28px 34px;font-size:38px;font-weight:800;line-height:1.5">Comment SIM: aapke ghar sab ki SIM sahi phone mein hai?</div>'
    + t('Source: DoT SIM-binding directions, news reports (December 2026). Lagu karne ka tareeka ya tareekh badal sakti hai. Sirf shaikshik jaankari.', 25, '#8d9ac0'), 150, 1080, 34), 'SHARE')

# ================= LG : PM Surya Ghar, check before paying (English) =================
NV = '#14213D'
def u(x): return f'<span style="background:linear-gradient(transparent 58%,#FFC93C 58%)">{x}</span>'
def lg(i, body, tag, src=''):
    S[f'lg_{i}'] = (f'<div style="width:1080px;height:1350px;background:#FFF4D1;color:{NV}"><div class="abs" style="left:64px;top:54px;background:{NV};color:#fff;border-radius:40px;padding:10px 30px;font-size:28px;font-weight:700;letter-spacing:1px">{tag}</div>'
        f'<div class="abs" style="right:64px;top:62px;font-size:28px;font-weight:700;color:#8a7a45">{i}/7</div>{body}<div class="abs" style="left:64px;top:1182px;width:952px;font-size:23px;font-weight:500;line-height:1.5;color:#7a6c3c">{src}</div>{dots(i-1,"#e3d49c",NV,64)}{foot(NV,i==7,64)}</div>')
def lcol(b, gap=26): return col(b, 140, 1020, gap, 64, 952)
def num(n, x, fs=35): return row(n, x, '#fff', NV, '#FFC93C', NV, fs)
def sun(size=250):
    rays = ''.join(f'<path d="M100 8 V30" transform="rotate({a} 100 100)" stroke="#F59E0B" stroke-width="10" stroke-linecap="round"/>' for a in range(0, 360, 45))
    return f'<svg width="{size}" height="{size}" viewBox="0 0 200 200">{rays}<circle cx="100" cy="100" r="46" fill="#FFB703"/></svg>'
panel = '<svg width="420" height="250" viewBox="0 0 420 250"><path d="M70 20 H350 L400 190 H20 Z" fill="#1D3F72" stroke="#fff" stroke-width="8"/><path d="M163 20 L147 190 M257 20 L273 190 M52 82 H368 M37 134 H383" stroke="#8FB3E8" stroke-width="5"/><path d="M130 190 V238 M290 190 V238" stroke="#14213D" stroke-width="12"/></svg>'
PS = 'Source: PM Surya Ghar national portal (pmsuryaghar.gov.in), checked 5 December 2026.'
lg(1, lcol(head(f'“Free solar” for an {u("advance fee")}? Check this first', 84) + t('Rooftop solar subsidy: what is real, what is a red flag', 40, '#5b4a1f', 600)
    + f'<div style="display:flex;justify-content:space-between;align-items:center;background:#fff;border-radius:40px;padding:50px 56px">{sun()}{panel}</div>', 44), 'SOLAR CHECK')
def sub(a, b, w, c): return f'<div style="background:#fff;border-radius:30px;padding:26px 32px"><div style="font-size:34px;font-weight:600;color:#5b4a1f">{a}</div><div style="display:flex;align-items:center;gap:22px"><div style="width:{w}px;height:54px;border-radius:14px;background:{c}"></div><div style="font-size:52px;font-weight:800">{b}</div></div></div>'
lg(2, lcol(head(f'The {u("central subsidy")} for homes', 64) + sub('1 kW system', '₹30,000', 215, '#F59E0B') + sub('2 kW system', '₹60,000', 430, '#F59E0B') + sub('3 kW or bigger (maximum)', '₹78,000', 560, '#2A9D8F')
    + t('₹30,000 per kW up to 2 kW, then ₹18,000 for the third kW. Some special states get about 10% more per kW.', 33, '#5b4a1f', 600), 28), 'THE NUMBERS', PS)
lg(3, lcol(head(f'Subsidy is {u("not the full cost")}', 64) + t('It covers a part. You pay the rest, so ask for the total price in writing.', 38, '#5b4a1f', 600)
    + t('Portal’s size guide, by monthly electricity use:', 36, NV, 700) + stack(num('☀', '0 to 150 units: 1 to 2 kW'), num('☀', '150 to 300 units: 2 to 3 kW'), num('☀', 'Above 300 units: more than 3 kW'))), 'BEFORE YOU BUY', PS)
lg(4, lcol(head(f'The {u("official route")}', 66) + stack(num('1', 'Register yourself on pmsuryaghar.gov.in'), num('2', 'Apply with your electricity consumer number'), num('3', 'Choose a vendor registered on the portal'), num('4', 'Installation, then power company inspection'), num('5', 'Subsidy comes to your own bank account'))), 'STEPS', PS)
lg(5, lcol(head(f'{u("Red flags")}: stop here', 70) + stack(row('✕', '“Pay a fee first and we will release your subsidy”', '#fff', '#E63946', '#fff', NV), row('✕', 'Someone asks you for an OTP on a call or at the door', '#fff', '#E63946', '#fff', NV), row('✕', 'A link or APK that is not the official portal', '#fff', '#E63946', '#fff', NV), row('✕', '“Offer ends today, pay the advance now”', '#fff', '#E63946', '#fff', NV), gap=22)), 'RED FLAGS')
lg(6, lcol(head(f'Before you {u("pay anyone")}', 66) + stack(num('✓', 'Find the vendor’s name in the portal’s registered list'), num('✓', 'Get a written quote: size, brand, warranty, total price'), num('✓', 'Pay only to the company named on the quote and keep the receipt'), num('✓', 'Money lost to fraud? Call 1930 or use cybercrime.gov.in'))
    + t('The portal says the scheme runs till 31 March 2027. A deadline is no reason to skip checks.', 34, '#5b4a1f', 600)), 'CHECKLIST', PS)
lg(7, lcol(head(f'Send this to the one who handles the {u("electricity bill")}', 58) + fam(900) + f'<div style="background:{NV};color:#fff;border-radius:32px;padding:30px 36px;font-size:38px;font-weight:700;line-height:1.5">Comment SOLAR: has anyone come to your door with a solar offer?</div>'
    + t('Educational information, not financial advice. Not affiliated with any scheme or vendor. Rules and state top-ups can change; check the official portal.', 25, '#7a6c3c'), 30), 'SHARE')

# ================= FC : money sent to wrong UPI (Hindi) =================
def fc(i, body):
    S[f'fc_{i}'] = f'<div style="width:1080px;height:1350px;background:#0B0B0D;color:#fff">{body}{dots(i-1,"#3a3a3f",Y)}{foot("#8a8a92",i==7)}</div>'
fc(1, '<div class="abs" style="left:0;top:0;width:1080px;height:900px;background:radial-gradient(circle at 55% 45%,#3b2a55 0%,#0B0B0D 68%)"></div>'
   f'<div class="abs" style="left:150px;top:30px">{face("shock",860)}</div><div class="abs" style="left:0;top:600px;width:1080px;height:750px;background:linear-gradient(rgba(11,11,13,0),#0B0B0D 28%)"></div>'
   f'<div class="abs" style="left:64px;top:70px;background:{Y};color:#0B0B0D;border-radius:40px;padding:10px 30px;font-size:34px;font-weight:800">₹5,000 भेजे…</div>'
   f'<div class="abs" style="left:64px;top:770px;width:960px;font-size:100px;font-weight:800;line-height:1.28">ग़लत {y("UPI")} पर<br>चले गए?<br>ये तुरंत करें</div>'
   '<div class="abs" style="left:64px;top:1186px;width:900px;font-size:34px;font-weight:600;color:#b9b9c0">घर के हर UPI वाले को पता होना चाहिए</div>')
def fcs(i, expr, kicker, hd, body, hs=70):
    fc(i, f'<div class="abs" style="right:40px;top:34px">{face(expr,250)}</div><div class="abs" style="left:72px;top:100px;width:660px;font-size:40px;font-weight:700;color:{Y}">{kicker}</div>'
          + col(head(hd, hs) + body, 300, 920, 40))
def fcard(x, fs=40): return f'<div style="background:#1A1A20;border-radius:32px;padding:30px 38px;font-size:{fs}px;font-weight:600;line-height:1.6">{x}</div>'
def p(x): return t(x, 36, '#c4c4cb')
fcs(2, 'think', 'क़दम 1', f'{y("सबूत")} संभालें', fcard('Payment का screenshot लें') + fcard('Transaction ID / UTR नंबर, तारीख़, समय और रक़म लिख लें') + fcard('सामने वाले का नाम और UPI ID भी नोट करें'))
fcs(3, 'worry', 'क़दम 2', f'उसी {y("UPI app")} में शिकायत', fcard('App की history में वही payment खोलें') + fcard('Help या “Raise complaint” दबाएँ और “ग़लत खाते में पैसा गया” वाला विकल्प चुनें') + p('शिकायत नंबर संभालकर रखें।'))
fcs(4, 'confident', 'क़दम 3', f'अपने {y("बैंक")} को बताएँ', fcard('Bank के official app, helpline या branch में शिकायत दर्ज करें और reference नंबर लें') + fcard('सामने वाला जान-पहचान का हो तो आराम से पैसा वापस माँगें') + p('दूसरे के खाते से पैसा वापस आने में उसकी सहमति लग सकती है। वापसी की guarantee नहीं है।'), 64)
fcs(5, 'think', 'क़दम 4', f'हल न हो तो {y("आगे बढ़ें")}', fcard('1. App, फिर बैंक, फिर NPCI (npci.org.in पर UPI शिकायत)', 38) + fcard('2. पहले app/बैंक से शिकायत ज़रूरी। आम तौर पर 30 दिन में जवाब न मिले, या जवाब से संतुष्ट न हों, तो RBI Ombudsman: cms.rbi.org.in', 38) + p('Ombudsman में शिकायत मुफ़्त है, और इसकी भी समय-सीमा होती है। देर न करें।'), 64)
fcs(6, 'shock', 'सावधान', f'“पैसा {y("वापस दिलाएँगे")}” वाली call', fcard('OTP, UPI PIN या card नंबर किसी को न दें') + fcard('पैसा पाने के लिए UPI PIN नहीं डालना पड़ता') + fcard('धोखा देकर पैसा लिया गया हो तो तुरंत 1930 पर call करें') + p('अगली बार: भेजने से पहले screen पर दिख रहा नाम पढ़ें।'), 64)
fc(7, col(head(f'ये अपने {y("family group")} में भेजें', 72) + fam() + f'<div style="background:{Y};color:#0B0B0D;border-radius:32px;padding:30px 36px;font-size:40px;font-weight:800;line-height:1.5">Comment करें UPI: क्या आपसे कभी ग़लत payment हुआ है?</div>'
   + t('Source: NPCI UPI dispute redressal page; RBI Integrated Ombudsman Scheme, 2026. सिर्फ़ शैक्षिक जानकारी, वित्तीय सलाह नहीं।', 26, '#8d8d94'), 90, 1140, 38))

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
sh = Image.new('RGB', (7 * 300, 6 * 375), '#ff00ff')
for r, pre in enumerate(('ch', 'pe', 'bb', 'ae', 'lg', 'fc')):
    for i in range(N):
        sh.paste(Image.open(f'{OUT}/{pre}_{i+1}.png').convert('RGB').resize((296, 371)), (i * 300 + 2, r * 375 + 2))
sh.save(f'{OUT}/contact.jpg', quality=85)
print('ok', len(S))
