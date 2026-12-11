# render_dec13.py : 12 Dec 13:30 asset-class map cheat-sheet (am, 8 slides, no face) + 13 Dec 13:30 PH try 3 first SIP from phone (ps, 9 slides, FACELESS cover, A/B vs d12sim)
# usage: python3 render_dec13.py <outdir> [repo_root]   (helpers copied from render_dec12.py)
import asyncio, base64, io, os, sys
from playwright.async_api import async_playwright
from PIL import Image

OUT = sys.argv[1]; REPO = sys.argv[2] if len(sys.argv) > 2 else '.'
os.makedirs(OUT, exist_ok=True)

def b64(path, fmt):
    b = io.BytesIO(); Image.open(os.path.join(REPO, path)).convert('RGBA' if fmt == 'PNG' else 'RGB').save(b, fmt, **({} if fmt == 'PNG' else {'quality': 92}))
    return f'data:image/{fmt.lower()};base64,' + base64.b64encode(b.getvalue()).decode()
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

def ph(i, body, pre='ps'): S[f'{pre}_{i}'] = f'<div style="width:1080px;height:1350px;background:{BG}">{body}{foot()}</div>'
def lrow(num, tag, c, bg):
    return f'<div style="border-radius:16px;padding:12px 14px;background:{bg};display:flex;justify-content:space-between;align-items:center"><div style="font-size:23px;font-weight:700;color:{INK}">{num}</div><div style="font-size:19px;font-weight:700;color:{c}">{tag}</div></div>'
def dont(a, b):
    return (f'<div style="background:#FFF1F0;border-left:12px solid {RED};border-radius:26px;padding:20px 28px;display:flex;gap:22px;align-items:flex-start">{cross(RED, 46)}<div>'
            f'<div style="font-size:34px;font-weight:800;color:{RED};line-height:1.35">{a}</div><div style="display:flex;gap:12px;align-items:center;margin-top:8px">{tick(GRN, 30)}<div style="font-size:29px;font-weight:600;color:{INK};line-height:1.4">{b}</div></div></div></div>')
def cta(body, pre, i, n, top=360):
    S[f'{pre}_{i}'] = (f'<div style="width:1080px;height:1350px;background:{TEAL}">{pill(i, n)}'
        f'<div class="abs" style="left:50px;top:{top}px;width:980px;background:#fff;border-radius:46px;padding:56px 56px;box-shadow:0 20px 50px rgba(0,0,0,.25)">{body}</div>'
        f'<div class="abs" style="left:60px;top:1288px;font-size:24px;font-weight:700;color:#bfe3df">@sotechyy</div></div>')

# =================== A (12 Dec 13:30) asset-class map cheat sheet, 8 slides, prefix am ===================
NA = 8
def am(i, body): ph(i, pill(i, NA) + body, 'am')
def rd(k, s=30):
    return ''.join(f'<span style="display:inline-block;width:{s}px;height:{s}px;border-radius:50%;margin-right:8px;background:{(RED if k == 3 else "#E0A526" if k == 2 else GRN) if j < k else "#d5dae2"}"></span>' for j in range(3))
def opt(name, k, a, b, c=None, w=960):
    extra = f'<div style="font-size:34px;font-weight:500;line-height:1.45;color:#475467;margin-top:6px">{c}</div>' if c else ''
    return (f'<div style="background:#fff;border:2px solid #dfe3ea;border-radius:30px;padding:32px 36px;width:{w}px"><div style="display:flex;justify-content:space-between;align-items:center"><div style="font-size:50px;font-weight:800;color:{INK}">{name}</div><div>{rd(k)}</div></div>'
            f'<div style="font-size:37px;font-weight:600;line-height:1.45;color:{INK};margin-top:14px"><span style="color:{TEAL}">निकासी:</span> {a}</div>'
            f'<div style="font-size:37px;font-weight:600;line-height:1.45;color:{INK};margin-top:4px"><span style="color:{TEAL}">ध्यान दें:</span> {b}</div>{extra}</div>')
def body(x, top=330, h=740, gap=24): return f'<div class="col chk" style="left:60px;top:{top}px;width:960px;height:{h}px;gap:{gap}px">{x}</div>'
names = [('बचत खाता', 1), ('FD', 1), ('PPF', 1), ('NPS', 2), ('म्यूचुअल फ़ंड', 3), ('सोना', 2)]
grid = ''.join(f'<div style="background:#fff;border:2px solid #dfe3ea;border-radius:26px;padding:22px 28px;height:176px;display:flex;flex-direction:column;justify-content:center;gap:12px"><div style="font-size:42px;font-weight:800;color:{INK}">{n}</div><div>{rd(k, 34)}</div></div>' for n, k in names)
am(1, f'<div class="abs" style="left:60px;top:70px;background:{TEAL};color:#fff;border-radius:14px;padding:6px 24px;font-size:28px;font-weight:800">चीट शीट · सेव करें</div>'
   f'<div class="abs" style="left:60px;top:150px;font-size:98px;font-weight:800;line-height:1.14;color:{INK}">पैसा रखने की<br>{mark("6 जगहें")}<br>एक नज़र में</div>'
   f'<div class="abs" style="left:60px;top:560px;width:960px;display:grid;grid-template-columns:1fr 1fr;gap:22px">{grid}</div>'
   f'<div class="abs" style="left:60px;top:1160px;width:960px;font-size:30px;font-weight:600;color:#475467;line-height:1.5">निशान = जोखिम का मोटा अंदाज़ा ({rd(1, 22)}कम {rd(3, 22)}ज़्यादा)<br><span style="color:{TEAL};font-weight:800">Swipe →</span></div>')
am(2, title('पहले', 'दो सवाल पूछो') +
   body(f'<div style="background:#fff;border:2px solid #dfe3ea;border-radius:30px;padding:28px 34px"><div style="font-size:42px;font-weight:800;color:{INK}">1. पैसा कब चाहिए?</div><div style="font-size:32px;font-weight:500;color:#475467;margin-top:8px;line-height:1.5">6 महीने में, 3 साल में या 10 साल बाद?</div></div>'
        f'<div style="background:#fff;border:2px solid #dfe3ea;border-radius:30px;padding:28px 34px"><div style="font-size:42px;font-weight:800;color:{INK}">2. उतार-चढ़ाव कितना सह सकते हैं?</div><div style="font-size:32px;font-weight:500;color:#475467;margin-top:8px;line-height:1.5">दाम गिरे तो नींद उड़ेगी या नहीं?</div></div>'
        f'<div style="background:{SOFT};border-radius:30px;padding:26px 34px;font-size:32px;font-weight:700;color:{INK};line-height:1.9">{rd(1)} कम जोखिम &nbsp; {rd(2)} मध्यम &nbsp; {rd(3)} ज़्यादा<br><span style="font-size:26px;font-weight:500;color:#475467">निशान मोटा अंदाज़ा हैं, सलाह नहीं।</span></div>', 300, 760, 24) +
   tipbox('कम समय का पैसा आम तौर पर कम उतार-चढ़ाव वाली जगह रखा जाता है।', '🧭'))
am(3, title('बचत खाता', 'और FD') +
   body(opt('बचत खाता', 1, 'कभी भी', 'ब्याज कम होता है', 'बैंक जमा पर बीमा (DICGC): प्रति जमाकर्ता, प्रति बैंक ₹5 लाख तक') + opt('FD', 1, 'तय अवधि पर', 'समय से पहले तोड़ने पर कटौती हो सकती है', 'ब्याज दर बैंक के हिसाब से अलग'), 290, 790, 26) +
   tipbox('बीमा की सीमा एक बैंक की सारी जमा पर मिलाकर लगती है। dicgc.org.in देखें।', '🏦'))
am(4, title('PPF', 'और NPS') +
   body(opt('PPF', 1, '15 साल की अवधि', 'सरकार दर तय करती है, वह बदल सकती है') + opt('NPS', 2, 'रिटायरमेंट के लिए, बीच में सीमित निकासी', 'रिटर्न बाज़ार से जुड़ा, मिश्रण पर निर्भर'), 290, 790, 26) +
   tipbox('नियम बदलते रहते हैं। योजना की आधिकारिक साइट पर देखें।', '📋'))
am(5, title('म्यूचुअल', 'फ़ंड') +
   body(opt('इक्विटी फ़ंड', 3, 'कभी भी, पर दाम ऊपर-नीचे', 'लंबी अवधि के लिए सोचा जाता है', 'ELSS नाम के फ़ंड में 3 साल का लॉक-इन') + opt('डेट फ़ंड', 2, 'कभी भी, पर दाम बदल सकता है', 'डेट फ़ंड भी बिना जोखिम नहीं', None), 290, 790, 26) +
   tipbox('म्यूचुअल फ़ंड निवेश बाज़ार जोखिमों के अधीन हैं। रिटर्न की गारंटी नहीं।', '⚠️', bg='#FDE8E8', bd='#F0B4B4'))
am(6, title('सोना और', 'ये चेतावनी', RED) +
   body(opt('सोना', 2, 'बेचकर, भाव उस दिन का', 'ब्याज नहीं मिलता, गहनों में मेकिंग चार्ज', None)
        + f'<div style="background:#FFF1F0;border-left:12px solid {RED};border-radius:26px;padding:26px 32px"><div style="font-size:38px;font-weight:800;color:{RED};line-height:1.4">"पैसा दुगुना" या "पक्का रिटर्न" का वादा सुनें तो रुकिए</div><div style="font-size:30px;font-weight:600;color:{INK};margin-top:10px;line-height:1.5">कोई निवेश पक्के रिटर्न की गारंटी नहीं देता। SEBI रजिस्ट्रेशन जाँचें।</div></div>', 290, 790, 26) +
   tipbox('शक हो तो साइबर हेल्पलाइन 1930 पर बताएँ।', '☎️'))
def crow(n, k, t_):
    return f'<div style="display:flex;align-items:center;background:#fff;border:2px solid #dfe3ea;border-radius:24px;padding:16px 26px;gap:20px"><div style="width:270px;font-size:36px;font-weight:800;color:{INK}">{n}</div><div style="width:150px">{rd(k, 26)}</div><div style="font-size:29px;font-weight:600;color:#475467;line-height:1.35">{t_}</div></div>'
am(7, title('एक नज़र', 'में सब कुछ') +
   body(crow('बचत खाता', 1, 'कभी भी') + crow('FD', 1, 'तय अवधि पर') + crow('PPF', 1, '15 साल की अवधि') + crow('NPS', 2, 'रिटायरमेंट के लिए') + crow('म्यूचुअल फ़ंड', 3, 'लंबी अवधि (इक्विटी)') + crow('सोना', 2, 'भाव बदलता रहता है'), 270, 800, 18) +
   tipbox('निशान मोटा अंदाज़ा हैं, सलाह नहीं। अपना लक्ष्य और समय देखकर तय करें।', '💾'))
cta(f'<div style="font-size:58px;font-weight:800;line-height:1.3;color:{INK}">ये चीट शीट अपने {mark("family group")} में भेजें।</div>'
    f'<div style="font-size:38px;font-weight:700;color:{TEAL};margin-top:20px;line-height:1.45">आपका पैसा अभी सबसे ज़्यादा कहाँ रखा है? कमेंट में बताएँ।</div>'
    f'<div style="font-size:23px;line-height:1.55;color:{MUTE};margin-top:26px">{EDU}। निशान मोटा अंदाज़ा हैं। नियम और दरें बदल सकती हैं, आधिकारिक साइट देखें। म्यूचुअल फ़ंड निवेश बाज़ार जोखिमों के अधीन हैं।</div>', 'am', 8, NA)

# =================== B (13 Dec 13:30) PH try 3: first SIP from phone, FACELESS cover, 9 slides, prefix ps ===================
NB = 9
def ps_(i, body): ph(i, pill(i, NB) + body, 'ps')
def pleft(body, top=340, w=500, gap=22, h=740): return left(body, top, w, gap, h)
fund = f'<div style="border:2px solid #E2E6EC;border-radius:16px;padding:12px 14px"><div style="font-size:19px;color:{MUTE}">फ़ंड</div><div style="font-size:23px;font-weight:700;color:{INK}">उदाहरण फ़ंड (Direct)</div></div>'
def field(l, v): return f'<div style="border:2px solid #E2E6EC;border-radius:16px;padding:10px 14px;display:flex;justify-content:space-between;align-items:center"><div style="font-size:20px;color:{MUTE}">{l}</div><div style="font-size:25px;font-weight:800;color:{INK}">{v}</div></div>'
bars = ''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:10px;justify-content:flex-end;height:330px"><div style="font-size:26px;font-weight:800;color:{TEAL}">₹500</div><div style="width:120px;height:{h_}px;border-radius:18px 18px 8px 8px;background:{c_}"></div><div style="font-size:24px;font-weight:700;color:{INK}">{l}</div></div>' for h_, c_, l in ((90, '#9ad1d2', 'महीना 1'), (170, '#4fb0b2', 'महीना 2'), (250, TEAL, 'महीना 3')))
ps_(1, f'<div class="abs" style="left:60px;top:80px;background:{TEAL};color:#fff;border-radius:14px;padding:6px 24px;font-size:28px;font-weight:800">स्टेप-बाय-स्टेप गाइड</div>'
    f'<div class="abs" style="left:60px;top:160px;font-size:104px;font-weight:800;line-height:1.14;color:{INK}">पहली SIP,<br>{mark("अपने फ़ोन से")}</div>'
    f'<div class="abs" style="left:60px;top:470px;font-size:36px;font-weight:600;color:#475467;line-height:1.5">5 स्टेप, सिर्फ़ फ़ोन से<br><span style="color:{MUTE};font-size:30px">बाद के लिए सेव करें</span> &nbsp; <span style="color:{TEAL};font-weight:800">Swipe →</span></div>' +
    phone(560, 380, 440, 880, appbar('SIP शुरू करें') + fund + field('रक़म', '₹500') + field('तारीख़', 'हर महीने 5') + btn('SIP शुरू करें') + f'<div style="text-align:center;font-size:23px;font-weight:700;color:{GRN}">SIP शुरू हो गई ✓</div>'))
ps_(2, title('SIP क्या है?', 'आसान भाषा में') +
    pleft(f'<div style="background:{SOFT};border-radius:22px;padding:18px 24px;font-size:30px;font-weight:700;color:{TEAL};line-height:1.45">SIP = हर महीने तय रक़म अपने आप निवेश</div>'
          + checkrow('बड़ी रक़म एक साथ नहीं चाहिए') + checkrow('ये बचत की आदत बनाती है') + checkrow('छोटी रक़म से शुरू हो सकती है (फ़ंड के हिसाब से)'), 290, 520, 24, 760) +
    f'<div class="abs" style="left:620px;top:310px;width:400px;display:flex;gap:26px;justify-content:center;align-items:flex-end">{bars}</div>'
    f'<div class="abs" style="left:620px;top:690px;width:400px;text-align:center;font-size:24px;color:{MUTE}">उदाहरण: हर महीने ₹500</div>'
    + tipbox('बाज़ार ऊपर-नीचे होता है, रिटर्न की गारंटी नहीं।', '⚠️', bg='#FDE8E8', bd='#F0B4B4'))
ps_(3, title('पहली SIP', 'अपने फ़ोन से') + stepchip('स्टेप 1', 'KYC पूरा करें') +
    pleft(tx('आपको चाहिए:', 32) + checkrow('PAN कार्ड') + checkrow('आधार (मोबाइल से जुड़ा)') + checkrow('बैंक खाता') + checkrow('चालू मोबाइल (OTP)'), 340, 520, 20, 740) +
    phone(620, 320, 400, 770, appbar('KYC पूरा करें') + tile('PAN ✓', True) + tile('आधार ✓', True) + tile('बैंक खाता ✓', True) + btn('वेरिफ़ाई करें', TEAL) + f'<div style="text-align:center;font-size:21px;font-weight:700;color:{GRN}">KYC पूरा ✓</div>') +
    tipbox('KYC आम तौर पर एक बार का काम है। OTP किसी और को न बताएँ।', '🔒', bg='#FDE8E8', bd='#F0B4B4'))
ps_(4, title('पहली SIP', 'अपने फ़ोन से') + stepchip('स्टेप 2', 'सही ऐप चुनें') +
    pleft(checkrow('फ़ंड कंपनी (AMC) का अपना ऐप या साइट') + checkrow('SEBI से रजिस्टर्ड प्लैटफ़ॉर्म') + tx('रजिस्ट्रेशन sebi.gov.in पर जाँच सकते हैं।', 29, '#475467') + checkrow('अनजान लिंक या ग्रुप से नहीं', cross()), 340, 520, 24, 740) +
    phone(620, 320, 400, 770, appbar('ऐप चुनें') + tile('SEBI रजिस्टर्ड ऐप ✓', True) + tile('फ़ंड कंपनी का अपना ऐप') + f'<div style="border-radius:18px;padding:16px 18px;font-size:22px;font-weight:700;background:#FDE8E8;border:3px solid {RED};color:{RED}">"पक्का फ़ायदा" वाला अनजान लिंक ✗</div>') +
    tipbox('सोशल मीडिया या ग्रुप के "पक्के फ़ायदे" वाले लिंक से पैसा न लगाएँ।', '⚠️', bg='#FDE8E8', bd='#F0B4B4'))
def card2(h, c, l1, l2, bd):
    return f'<div style="flex:1;background:#fff;border:4px solid {bd};border-radius:34px;padding:30px 28px"><div style="font-size:44px;font-weight:800;color:{c}">{h}</div><div style="font-size:31px;font-weight:600;color:{INK};line-height:1.5;margin-top:14px">{l1}</div><div style="font-size:31px;font-weight:600;color:#475467;line-height:1.5;margin-top:12px">{l2}</div></div>'
ps_(5, title('पहली SIP', 'अपने फ़ोन से') + stepchip('स्टेप 3', 'Direct या Regular?') +
    f'<div class="abs chk" style="left:60px;top:340px;width:960px;height:560px;display:flex;gap:24px">{card2("Direct", TEAL, "फ़ंड कंपनी से सीधे", "कमीशन नहीं कटता, ख़र्च (expense ratio) कम", TEAL)}{card2("Regular", "#B7791F", "डिस्ट्रीब्यूटर के ज़रिए", "कमीशन शामिल, ख़र्च ज़्यादा", "#E0A526")}</div>'
    f'<div class="abs" style="left:60px;top:930px;width:960px;font-size:34px;font-weight:600;color:{INK};line-height:1.5">ख़र्च का छोटा फ़र्क भी सालों में रिटर्न पर असर डालता है। प्लान चुनते समय <b style="color:{TEAL}">Direct/Regular</b> ज़रूर देखें।</div>'
    + tipbox('ये सलाह नहीं है। अपनी ज़रूरत के हिसाब से ख़ुद तय करें।', '💡'))
ps_(6, title('पहली SIP', 'अपने फ़ोन से') + stepchip('स्टेप 4', 'रक़म और तारीख़') +
    pleft(checkrow('रक़म: जो हर महीने आराम से निकल सके (उदाहरण ₹500)') + checkrow('तारीख़: सैलरी के बाद की (उदाहरण: 5 तारीख़)') + checkrow('फ़ंड: अपने लक्ष्य और जोखिम के हिसाब से'), 340, 520, 26, 740) +
    phone(620, 320, 400, 770, appbar('SIP सेट करें') + fund + field('रक़म', '₹500') + field('तारीख़', 'हर महीने 5') + field('अवधि', 'जारी रहेगी') + btn('आगे बढ़ें', TEAL)) +
    tipbox('पहले इमरजेंसी के लिए अलग पैसा रखें, फिर SIP शुरू करें।', '🛟'))
ps_(7, title('पहली SIP', 'अपने फ़ोन से') + stepchip('स्टेप 5', 'AutoPay चालू करें') +
    pleft(checkrow('बैंक से हर महीने अपने आप कटने की अनुमति (मैंडेट) दें') + checkrow('तारीख़ से पहले खाते में पैसा रखें') + checkrow('मैंडेट की सीमा ध्यान से पढ़ें'), 340, 520, 26, 740) +
    phone(620, 320, 400, 770, appbar('AutoPay सेट करें') + tile('बैंक: आपका बैंक') + tile('हर महीने की सीमा देखें', True) + btn('मंज़ूर करें') + f'<div style="text-align:center;font-size:23px;font-weight:800;color:{GRN};margin-top:12px">SIP शुरू हो गई ✓</div>') +
    tipbox('खाते में पैसा न हो तो उस महीने की किस्त फ़ेल हो सकती है।', '👀'))
ps_(8, title('ये ग़लतियाँ', 'मत करना', RED) +
    left(dont('पक्के रिटर्न का वादा मत मानो', 'म्यूचुअल फ़ंड में रिटर्न की गारंटी नहीं होती')
         + dont('अनजान ऐप या ग्रुप में पैसा मत डालो', 'SEBI रजिस्ट्रेशन पहले जाँचो')
         + dont('OTP या PIN किसी को न दो', 'सिर्फ़ अपने ऐप में डालो')
         + dont('इमरजेंसी का पैसा SIP में न लगाओ', 'पहले अलग इमरजेंसी डिब्बा बनाओ')
         + f'<div style="background:{INK};color:#fff;border-radius:26px;padding:24px;text-align:center;font-size:38px;font-weight:800">छोटी शुरुआत, पूरी जानकारी के साथ</div>', 280, 960, 20, 960))
cta(f'<div style="font-size:58px;font-weight:800;line-height:1.3;color:{INK}">अपनी पहली SIP का {mark("दिन तय करें")}।</div>'
    f'<div style="font-size:37px;font-weight:700;color:{TEAL};margin-top:20px;line-height:1.45">ये family group में भेजें। आपने पहली SIP कब शुरू की थी? कमेंट में बताएँ।</div>'
    f'<div style="font-size:23px;line-height:1.55;color:{MUTE};margin-top:26px">{EDU}। नमूना स्क्रीन, असली ऐप की स्क्रीन अलग हो सकती है। रक़म उदाहरण है। म्यूचुअल फ़ंड निवेश बाज़ार जोखिमों के अधीन हैं।</div>', 'ps', 9, NB)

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
for pre, n in (('am', NA), ('ps', NB)):
    sh_ = Image.new('RGB', (n * 300, 375), '#ff00ff')
    for i in range(n): sh_.paste(Image.open(f'{OUT}/{pre}_{i+1}.png').convert('RGB').resize((296, 371)), (i * 300 + 2, 2))
    sh_.save(f'{OUT}/contact_{pre}.jpg', quality=85)
print('ok', len(S))
