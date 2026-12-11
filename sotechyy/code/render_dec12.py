# render_dec12.py : first face posts (12 Dec). PH = phone-mockup how-to (Sanchar Saathi SIM check, 8 slides); SP = face cutout on solid colour (shagun Rs51,000 split, 7 slides)
# usage: python3 render_dec12.py <outdir> [repo_root]   (needs playwright + google-chrome; faces/ edited copies only, never raw photos)
import asyncio, base64, io, os, sys
from playwright.async_api import async_playwright
from PIL import Image

OUT = sys.argv[1]; REPO = sys.argv[2] if len(sys.argv) > 2 else '.'
os.makedirs(OUT, exist_ok=True)

def b64(path, fmt):
    b = io.BytesIO(); Image.open(os.path.join(REPO, path)).convert('RGBA' if fmt == 'PNG' else 'RGB').save(b, fmt, **({} if fmt == 'PNG' else {'quality': 92}))
    return f'data:image/{fmt.lower()};base64,' + base64.b64encode(b.getvalue()).decode()
F_COVER = b64('faces/web/face_02_close_black.jpg', 'JPEG')     # serious/trust: PH cover
F_CTA = b64('faces/web/face_08_close_bindi.jpg', 'JPEG')       # warm: PH last slide
F_SP = b64('faces/cutouts/face_08_close_bindi.png', 'PNG')     # SP cover cutout

BASE = '''<html><head><meta charset="utf-8"><style>*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;font-family:'Poppins',sans-serif;position:relative;overflow:hidden}
.abs{position:absolute}.col{position:absolute;display:flex;flex-direction:column}</style></head><body>%s</body></html>'''
S = {}
BG = '#FBF6EE'; INK = '#14213D'; TEAL = '#0F8B8D'; YEL = '#FFD35C'; RED = '#D64545'; GRN = '#1F9D6B'; MUTE = '#7b8494'; SOFT = '#E3F1F0'
EDU = 'सिर्फ़ शैक्षिक जानकारी, वित्तीय सलाह नहीं'

def tick(c=GRN, s=40):
    return f'<svg width="{s}" height="{s}" viewBox="0 0 40 40"><circle cx="20" cy="20" r="19" fill="{c}"/><path d="M11 21 l6 6 12-14" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def cross(c=RED, s=40):
    return f'<svg width="{s}" height="{s}" viewBox="0 0 40 40"><circle cx="20" cy="20" r="19" fill="{c}"/><path d="M13 13 l14 14 M27 13 l-14 14" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/></svg>'
def mark(x): return f'<span style="background:linear-gradient(transparent 58%,{YEL} 58%)">{x}</span>'

# ---------- PH helpers ----------
def pill(i, n, dark=True):
    return f'<div class="abs" style="right:56px;top:52px;background:{INK};color:#fff;border-radius:30px;padding:8px 22px;font-size:26px;font-weight:700">{i}/{n}</div>'
def foot(left='@sotechyy', right=EDU, c=MUTE):
    return f'<div class="abs" style="left:60px;top:1288px;font-size:24px;font-weight:600;color:{c}">{left}</div><div class="abs" style="right:60px;top:1288px;font-size:22px;font-weight:500;color:{c}">{right}</div>'
def title(l1, l2, c2=TEAL):
    return (f'<div class="abs" style="left:60px;top:58px;font-size:62px;font-weight:800;line-height:1.28;color:{INK}">{l1}<br><span style="color:{c2}">{l2}</span>'
            f'<div style="width:92px;height:7px;border-radius:4px;background:{c2};margin-top:14px"></div></div>')
def stepchip(a, b):
    return (f'<div class="abs" style="left:60px;top:262px;display:flex;align-items:center;gap:18px"><div style="background:{TEAL};color:#fff;border-radius:16px;padding:6px 24px;font-size:30px;font-weight:800">{a}</div>'
            f'<div style="font-size:38px;font-weight:800;color:{INK}">{b}</div></div>')
def tipbox(x, icon='💡', top=1104, h=140, bg='#FFF3C4', bd='#F2D77A'):
    return (f'<div class="abs" style="left:60px;top:{top}px;width:960px;height:{h}px;background:{bg};border:2px solid {bd};border-radius:30px;padding:22px 34px;display:flex;align-items:center;gap:22px">'
            f'<div style="font-size:42px">{icon}</div><div style="font-size:31px;font-weight:600;line-height:1.5;color:{INK}">{x}</div></div>')
def phone(left, top, w, h, inner, note='नमूना स्क्रीन, असली स्क्रीन अलग हो सकती है'):
    return (f'<div class="abs" style="left:{left}px;top:{top}px;width:{w}px;height:{h}px;border-radius:58px;background:{INK};padding:14px;box-shadow:0 18px 40px rgba(20,33,61,.25)">'
            f'<div style="width:100%;height:100%;border-radius:46px;background:#fff;overflow:hidden;position:relative">'
            f'<div style="position:absolute;top:12px;left:50%;transform:translateX(-50%);width:120px;height:26px;border-radius:14px;background:{INK}"></div>'
            f'<div style="padding:60px 22px 18px;height:100%;display:flex;flex-direction:column;gap:14px">{inner}</div>'
            f'<div style="position:absolute;bottom:12px;left:0;width:100%;text-align:center;font-size:17px;color:{MUTE}">{note}</div></div></div>')
def appbar(x): return f'<div style="background:{TEAL};color:#fff;border-radius:18px;padding:12px 16px;font-size:23px;font-weight:700;text-align:center">{x}</div>'
def btn(x, c=GRN): return f'<div style="background:{c};color:#fff;border-radius:18px;padding:16px;font-size:26px;font-weight:700;text-align:center">{x}</div>'
def tile(x, hi=False):
    return f'<div style="border-radius:18px;padding:16px 18px;font-size:23px;font-weight:{700 if hi else 500};line-height:1.35;background:{"#FFF3C4" if hi else "#F1F3F6"};border:{"3px solid "+RED if hi else "2px solid #E2E6EC"};color:{INK if hi else MUTE}">{x}</div>'
def left(body, top=340, w=500, gap=22, h=740):
    return f'<div class="col chk" style="left:60px;top:{top}px;width:{w}px;height:{h}px;gap:{gap}px">{body}</div>'
def tx(x, fs=33, c=INK, w=500): return f'<div style="font-size:{fs}px;font-weight:{w};line-height:1.5;color:{c}">{x}</div>'
def checkrow(x, ic=None):
    return f'<div style="display:flex;gap:18px;align-items:flex-start">{ic or tick()}<div style="font-size:32px;font-weight:600;line-height:1.45;color:{INK}">{x}</div></div>'
def ph(i, body): S[f'ph_{i}'] = f'<div style="width:1080px;height:1350px;background:{BG}">{body}{foot()}</div>'
def photo_slide(i, img, card, top=770, h=500, n=8):
    S[f'ph_{i}'] = (f'<div style="width:1080px;height:1350px;background:#333"><img src="{img}" style="position:absolute;left:0;top:0;width:1080px;height:1350px;object-fit:cover">'
        f'<div class="abs" style="left:50px;top:{top}px;width:980px;min-height:{h}px;background:#fff;border-radius:46px;padding:44px 52px;box-shadow:0 20px 50px rgba(0,0,0,.35)">{card}</div>{pill(i, n)}</div>')

N = 8
# 1 cover
photo_slide(1, F_COVER,
    f'<div style="display:inline-block;background:{TEAL};color:#fff;border-radius:14px;padding:6px 24px;font-size:27px;font-weight:800">सेफ़्टी गाइड</div>'
    f'<div style="font-size:66px;font-weight:800;line-height:1.28;color:{INK};margin-top:18px">आपके आधार पर<br>{mark("कितने SIM")} चल रहे हैं?</div>'
    f'<div style="font-size:34px;font-weight:500;color:#475467;margin-top:14px">4 आसान स्टेप, सिर्फ़ फ़ोन से</div>'
    f'<div style="display:flex;justify-content:space-between;margin-top:30px;font-size:28px;font-weight:700"><span style="color:{MUTE}">बाद के लिए सेव करें</span><span style="color:{TEAL}">Swipe →</span></div>', 780, 470)

# 2 what / limit
sims = ''.join(f'<div style="width:118px;height:150px;border-radius:18px 36px 18px 18px;background:{RED if k in (3, 7) else TEAL};display:flex;align-items:center;justify-content:center;color:#fff;font-size:56px;font-weight:800">{"?" if k in (3, 7) else "✓"}</div>' for k in range(9))
ph(2, pill(2, N) + title('एक नाम पर', 'कितने SIM?') +
   left(f'<div style="background:{SOFT};border-radius:22px;padding:18px 24px;font-size:29px;font-weight:700;color:{TEAL};line-height:1.45">Sanchar Saathi = दूरसंचार विभाग (DoT) का पोर्टल</div>'
        + tx(f'एक व्यक्ति के नाम पर ज़्यादा से ज़्यादा <b style="color:{TEAL}">9</b> मोबाइल कनेक्शन हो सकते हैं।', 36)
        + tx('J&K, असम और पूर्वोत्तर राज्यों में यह सीमा 6 है।', 30, '#475467'), 270, 560, 24, 430) +
   f'<div class="abs" style="left:640px;top:300px;width:380px;display:grid;grid-template-columns:repeat(3,1fr);gap:14px">{sims}</div>'
   f'<div class="abs" style="left:640px;top:800px;width:380px;text-align:center;font-size:24px;color:{MUTE}">उदाहरण: लाल = शायद आपने लिया ही नहीं</div>'
   + f'<div class="abs" style="left:60px;top:720px;width:540px;background:#fff;border:2px solid #dfe3ea;border-radius:30px;padding:26px 30px;display:flex;gap:22px;align-items:center">{tick()}<div style="font-size:32px;font-weight:700;line-height:1.45;color:{INK}">अनजान नंबर मिले तो रिपोर्ट कर सकते हैं</div></div>'
   + tipbox('आपके नाम पर चल रहा हर नंबर आपकी ज़िम्मेदारी है। एक बार जाँच लें।', '🔎'))

# 3 step 1
ph(3, pill(3, N) + title('SIM चेक करें', 'अपने फ़ोन से') + stepchip('स्टेप 1', 'पोर्टल खोलें') +
   left(tx('फ़ोन के ब्राउज़र में ख़ुद टाइप करें:', 32)
        + f'<div style="background:#fff;border:3px solid {TEAL};border-radius:20px;padding:16px 20px;font-size:31px;font-weight:700;color:{TEAL};font-family:monospace">sancharsaathi.gov.in</div>'
        + tx('या सरकारी Sanchar Saathi ऐप इस्तेमाल करें।', 31, '#475467')
        + f'<div style="background:#fff;border:2px solid #dfe3ea;border-radius:26px;padding:22px 26px"><div style="font-size:29px;font-weight:800;color:{INK};margin-bottom:10px">आपको चाहिए</div>{checkrow("चालू मोबाइल नंबर (OTP आएगा)")}</div>', 340, 520, 22, 740) +
   phone(620, 320, 400, 770,
        appbar('Sanchar Saathi') + tile('खोया / चोरी हुआ फ़ोन ब्लॉक करें') + tile('Know Mobile Connections in Your Name', True) + tile('संदिग्ध कॉल / मैसेज की रिपोर्ट') + tile('फ़ोन असली है या नहीं जाँचें')) +
   tipbox('सिर्फ़ .gov.in वाली साइट खोलें। SMS या WhatsApp के लिंक से नहीं।', '⚠️'))

# 4 step 2
otp = ''.join(f'<div style="width:46px;height:58px;border-radius:12px;border:3px solid {TEAL};background:#F6FBFB;display:flex;align-items:center;justify-content:center;font-size:28px;font-weight:800;color:{INK}">{"•" if k < 3 else ""}</div>' for k in range(6))
ph(4, pill(4, N) + title('SIM चेक करें', 'अपने फ़ोन से') + stepchip('स्टेप 2', 'नंबर डालें, OTP से लॉगिन') +
   left(f'<div style="background:{SOFT};border-radius:22px;padding:18px 24px;font-size:28px;font-weight:700;color:{TEAL};line-height:1.45">OTP = SMS में आने वाला एक बार का कोड</div>'
        + checkrow('अपना 10 अंकों का नंबर डालें') + checkrow('कैप्चा भरें') + checkrow('SMS में आया OTP डालें'), 340, 520, 26, 740) +
   phone(620, 320, 400, 770,
        appbar('Know Mobile Connections') + tx('मोबाइल नंबर', 21, MUTE, 600) + f'<div style="border:3px solid {TEAL};border-radius:16px;padding:12px 16px;font-size:28px;font-weight:700;color:{INK}">98••• ••210</div>'
        + f'<div style="border:2px dashed #c3cad6;border-radius:16px;padding:14px;text-align:center;font-size:24px;color:{MUTE}">कैप्चा</div>' + btn('OTP भेजें')
        + tx('OTP डालें', 21, MUTE, 600) + f'<div style="display:flex;gap:8px;justify-content:center">{otp}</div>' + btn('लॉगिन', TEAL)) +
   tipbox('OTP सिर्फ़ इसी पोर्टल पर डालें। किसी कॉल करने वाले को कभी न बताएँ।', '🔒', bg='#FDE8E8', bd='#F0B4B4'))

# 5 step 3
def lrow(num, tag, c, bg):
    return f'<div style="border-radius:16px;padding:12px 14px;background:{bg};display:flex;justify-content:space-between;align-items:center"><div style="font-size:23px;font-weight:700;color:{INK}">{num}</div><div style="font-size:19px;font-weight:700;color:{c}">{tag}</div></div>'
ph(5, pill(5, N) + title('SIM चेक करें', 'अपने फ़ोन से') + stepchip('स्टेप 3', 'अपनी लिस्ट देखें') +
   left(tx('आपके नाम पर चल रहे सारे नंबर लिस्ट में दिखेंगे।', 34)
        + checkrow('जो आपका है: ठीक है') + checkrow('जो घर का है: ठीक है') + checkrow('जो पहचान में नहीं आया: ध्यान दें', cross()), 340, 520, 24, 740) +
   phone(620, 320, 400, 770,
        appbar('आपके नाम के कनेक्शन') + lrow('98••• ••210', 'मेरा नंबर', GRN, '#E6F6EE') + lrow('97••• ••544', 'घर का नंबर', GRN, '#E6F6EE')
        + lrow('70••• ••918', 'पहचान नहीं', RED, '#FDE8E8') + lrow('63••• ••077', 'पुराना', '#B7791F', '#FFF3C4') + btn('रिपोर्ट', RED)) +
   tipbox('नंबर आधे छिपे दिखते हैं। आख़िरी अंक देखकर पहचानें।', '👀'))

# 6 step 4
ph(6, pill(6, N) + title('SIM चेक करें', 'अपने फ़ोन से') + stepchip('स्टेप 4', 'ग़लत नंबर रिपोर्ट करें') +
   left(f'<div style="background:#fff;border:3px solid {RED};border-radius:26px;padding:20px 26px"><div style="font-size:27px;font-weight:800;color:{RED}">This is not my number</div>{tx("मैंने यह नंबर लिया ही नहीं", 30)}</div>'
        f'<div style="background:#fff;border:3px solid #B7791F;border-radius:26px;padding:20px 26px"><div style="font-size:27px;font-weight:800;color:#B7791F">Not required</div>{tx("मेरा है, पर अब ज़रूरत नहीं", 30)}</div>'
        + tx('फिर Report दबाएँ। टेलीकॉम कंपनी नंबर की दोबारा जाँच करती है।', 30, '#475467'), 340, 520, 22, 740) +
   phone(620, 320, 400, 770,
        appbar('नंबर चुनें') + lrow('70••• ••918', 'पहचान नहीं', RED, '#FDE8E8')
        + f'<div style="border:2px solid {RED};border-radius:16px;padding:12px 14px;font-size:22px;font-weight:700;color:{INK}">◉ This is not my number</div><div style="border:2px solid #dfe3ea;border-radius:16px;padding:12px 14px;font-size:22px;color:{MUTE}">○ Not required</div>'
        + btn('Report', RED) + f'<div style="text-align:center;font-size:21px;font-weight:700;color:{GRN}">रिपोर्ट भेज दी गई ✓</div>') +
   tipbox('जिस नंबर पर बैंक या UPI चलता है, उसे "Not required" न चुनें। वह बंद हो सकता है।', '⚠️', bg='#FDE8E8', bd='#F0B4B4'))

# 7 don'ts (red variant)
def dont(a, b):
    return (f'<div style="background:#FFF1F0;border-left:12px solid {RED};border-radius:26px;padding:20px 28px;display:flex;gap:22px;align-items:flex-start">{cross(RED, 46)}<div>'
            f'<div style="font-size:34px;font-weight:800;color:{RED};line-height:1.35">{a}</div><div style="display:flex;gap:12px;align-items:center;margin-top:8px">{tick(GRN, 30)}<div style="font-size:29px;font-weight:600;color:{INK};line-height:1.4">{b}</div></div></div></div>')
ph(7, pill(7, N) + title('ये ग़लतियाँ', 'मत करना', RED) +
   left(dont('OTP किसी को न बताएँ', 'OTP सिर्फ़ sancharsaathi.gov.in पर डालें')
        + dont('SMS के लिंक से न खोलें', 'ब्राउज़र में ख़ुद एड्रेस टाइप करें')
        + dont('चालू नंबर रिपोर्ट न करें', 'बैंक और UPI वाला नंबर पहले जाँच लें')
        + dont('घबराएँ नहीं', 'अनजान नंबर दिखे तो बस रिपोर्ट करें')
        + f'<div style="background:{INK};color:#fff;border-radius:26px;padding:24px;text-align:center;font-size:38px;font-weight:800">जाँचना आपके हाथ में है</div>', 280, 960, 20, 960))

# 8 CTA photo
photo_slide(8, F_CTA,
    f'<div style="font-size:56px;font-weight:800;line-height:1.3;color:{INK}">अपने और घर के बड़ों के नंबर {mark("आज ही चेक करें")}।</div>'
    f'<div style="font-size:35px;font-weight:700;color:{TEAL};margin-top:18px">ये family group में भेजें। आपके नाम पर कितने निकले? कमेंट में बताएँ।</div>'
    f'<div style="font-size:21px;line-height:1.5;color:{MUTE};margin-top:20px">जानकारी Sanchar Saathi पोर्टल (दूरसंचार विभाग) के अनुसार। हम सरकार से जुड़े नहीं हैं। {EDU}। नमूना स्क्रीन, असली स्क्रीन अलग हो सकती है।</div>', 700, 560)

# ---------- SP post (shagun) ----------
TB = '#0B4F4A'; SY = '#FFD35C'; CRM = '#F4EBD9'
def sp(i, body, n=7):
    S[f'sp_{i}'] = (f'<div style="width:1080px;height:1350px;background:{TB};color:#fff">{body}<div class="abs" style="right:60px;top:52px;font-size:26px;font-weight:700;color:#8fc4bf">{i}/{n}</div>'
        f'<div class="abs" style="left:60px;top:1288px;font-size:24px;font-weight:700;color:#8fc4bf">@sotechyy</div><div class="abs" style="right:60px;top:1288px;font-size:26px;font-weight:700;color:{SY}">{"" if i == n else "SWIPE →"}</div></div>')
def spcol(body, top=170, h=1060, gap=30): return f'<div class="col chk" style="left:60px;top:{top}px;width:960px;height:{h}px;gap:{gap}px;justify-content:center">{body}</div>'
def sh(x, fs=70): return f'<div style="font-size:{fs}px;font-weight:800;line-height:1.28">{x}</div>'
def y(x): return f'<span style="color:{SY}">{x}</span>'
def scard(x, fs=44): return f'<div style="background:#12665F;border-radius:30px;padding:30px 36px;font-size:{fs}px;font-weight:600;line-height:1.55">{x}</div>'
def amt(a, b, c):
    return (f'<div style="display:flex;align-items:center;gap:26px;background:#12665F;border-radius:30px;padding:28px 34px"><div style="flex:none;background:{SY};color:{TB};border-radius:22px;padding:14px 22px;font-size:46px;font-weight:800">{a}</div>'
            f'<div><div style="font-size:44px;font-weight:800">{b}</div><div style="font-size:32px;font-weight:500;color:#bfe3df;line-height:1.4">{c}</div></div></div>')
NOTE = 'सारी रक़म उदाहरण हैं।'
# cover: headline on top, face cutout anchored bottom
sp(1, f'<div class="abs" style="left:0;top:0;width:1080px;height:1350px;overflow:hidden"><img src="{F_SP}" style="position:absolute;left:170px;top:400px;width:1000px"></div>'
      f'<div class="abs" style="left:60px;top:96px;width:960px;font-size:96px;font-weight:800;line-height:1.15">शगुन के<br>{y("₹51,000")} आए।<br>अब?</div>'
      f'<div class="abs" style="left:0;top:1230px;width:1080px;height:120px;background:linear-gradient(rgba(11,79,74,0),{TB} 70%)"></div>')
sp(2, spcol(sh(f'₹51,000 के {y("3 डिब्बे")}', 72) + amt('₹21,000', 'इमरजेंसी डिब्बा', 'अलग बचत खाते में') + amt('₹15,000', 'बीमा का डिब्बा', 'पहला प्रीमियम (उदाहरण)') + amt('₹15,000', 'आगे का डिब्बा', 'छोटी SIP की शुरुआत')
            + f'<div style="font-size:30px;color:#8fc4bf">एक उदाहरण बँटवारा। आपकी ज़रूरत अलग हो सकती है।</div>'))
sp(3, spcol(f'<div style="color:{SY};font-size:40px;font-weight:700">डिब्बा 1</div>' + sh(f'इमरजेंसी: {y("₹21,000")}') + scard('नौकरी या सेहत की मुश्किल आए तो सबसे पहले यही काम आता है।') + scard('इसे ख़र्च वाले खाते से अलग रखें, ताकि हाथ न लगे।')))
sp(4, spcol(f'<div style="color:{SY};font-size:40px;font-weight:700">डिब्बा 2</div>' + sh(f'बीमा: {y("₹15,000")}') + scard('हेल्थ कवर शादी के बाद की ज़रूरी चीज़ों में से एक है।') + scard('असली प्रीमियम उम्र, शहर और प्लान पर निर्भर है। ₹15,000 सिर्फ़ उदाहरण है।', 38)))
sp(5, spcol(f'<div style="color:{SY};font-size:40px;font-weight:700">डिब्बा 3</div>' + sh(f'आगे के लिए: {y("₹15,000")}') + scard('छोटा शुरू करें, जैसे ₹500 या ₹1,000 महीना की SIP।') + scard('बाज़ार ऊपर-नीचे होता है, रिटर्न की गारंटी नहीं। म्यूचुअल फ़ंड निवेश बाज़ार जोखिमों के अधीन हैं।', 37)))
sp(6, spcol(sh(f'ये {y("मत करना")}', 74) + scard('सारा शगुन एक ही दिन में ख़र्च न करें।') + scard('"पैसा दुगुना" वाली स्कीम में न लगाएँ।') + scard('सारी बचत एक ही जगह न रखें।')))
sp(7, spcol(sh(f'ये अपने {y("family group")} में भेजें', 70) + f'<div style="background:{SY};color:{TB};border-radius:34px;padding:34px 40px;font-size:42px;font-weight:800;line-height:1.45">आपके घर में शगुन का पैसा कहाँ जाता है? कमेंट में बताएँ।</div>'
            + f'<div style="font-size:29px;color:#bfe3df;line-height:1.6">{EDU}। {NOTE} म्यूचुअल फ़ंड निवेश बाज़ार जोखिमों के अधीन हैं।</div>'))

async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        for k, h in S.items():
            await pg.set_content(BASE % h); await pg.wait_for_timeout(300)
            bad = await pg.evaluate('''()=>[...document.querySelectorAll('.chk')].map(c=>{const r=c.getBoundingClientRect();const k=[...c.children].map(x=>x.getBoundingClientRect());const top=Math.min(...k.map(a=>a.top)),bot=Math.max(...k.map(a=>a.bottom));return (top<r.top-2||bot>r.bottom+2)?[Math.round(top-r.top),Math.round(bot-r.bottom)]:null}).filter(Boolean)''')
            if bad: print('OVERFLOW', k, bad)
            await pg.screenshot(path=f'{OUT}/{k}.png')
        await b.close()
asyncio.run(main())
for pre, n in (('ph', 8), ('sp', 7)):
    sh_ = Image.new('RGB', (n * 300, 375), '#ff00ff')
    for i in range(n): sh_.paste(Image.open(f'{OUT}/{pre}_{i+1}.png').convert('RGB').resize((296, 371)), (i * 300 + 2, 2))
    sh_.save(f'{OUT}/contact_{pre}.jpg', quality=85)
print('ok', len(S))
