# render_e13.py : E13 series "Salary budget reveal" (style RV: dark card, gold labels, rows un-blur one slide at a time). No face.
# rv1 = V1 Rs15,000 fresher, Tier 2, room share, Hinglish, savings LAST ("2027 se pehle")   -> Sat 12 Dec extra post
# rv2 = V2 Rs25,000 metro single, Hindi, savings FIRST ("pehle apne aap ko pay karo")        -> Sun 13 Dec extra post
# usage: python3 sotechyy/code/render_e13.py <outdir>   (10 slides each; writes rv1_1..10.png, rv2_1..10.png + contact sheets)
import asyncio, os, sys
from playwright.async_api import async_playwright
from PIL import Image

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
BASE = '''<html><head><meta charset="utf-8"><style>*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;font-family:'Poppins',sans-serif;position:relative;overflow:hidden;background:#0E0E10}
.abs{position:absolute}.col{position:absolute;display:flex;flex-direction:column}</style></head><body>%s</body></html>'''
BG = '#0E0E10'; GOLD = '#E2B857'; WHT = '#FFFFFF'; MUTE = '#8D8D96'; GRN = '#3DDC97'; CARD = '#18181C'
EDU = 'सिर्फ़ शैक्षिक जानकारी, वित्तीय सलाह नहीं'
S = {}

def inr(x): return '₹' + f'{x:,}'
def brand(small=False):
    d = 56 if small else 64
    return (f'<div class="abs" style="left:56px;top:48px;display:flex;align-items:center;gap:16px">'
            f'<div style="width:{d}px;height:{d}px;border-radius:50%;background:{GOLD};color:#0E0E10;display:flex;align-items:center;justify-content:center;font-size:34px;font-weight:800">s</div>'
            f'<div><div style="font-size:30px;font-weight:700;color:{WHT};line-height:1.1">sotechyy</div><div style="font-size:21px;font-weight:500;color:{MUTE}">पैसे की समझ</div></div></div>')
def counter(i, n): return f'<div class="abs" style="right:56px;top:58px;font-size:26px;font-weight:700;color:{MUTE}">{i}/{n}</div>'
def foot(note): return f'<div class="abs" style="left:56px;top:1292px;font-size:22px;font-weight:500;color:{MUTE}">{note}</div>'
def swipe(t='Swipe'): return f'<div class="abs" style="right:56px;top:1276px;background:{GOLD};color:#0E0E10;border-radius:30px;padding:8px 28px;font-size:26px;font-weight:800">{t} →</div>'

def row(r, state, h=96):
    lab, sub, amt, kind = r
    col = GRN if kind == 'save' else GOLD
    st = 'filter:blur(9px);opacity:.55;' if state == 'hide' else ''
    hl = f'background:rgba(226,184,87,.16);border-left:8px solid {col};' if state == 'now' else 'border-left:8px solid transparent;'
    return (f'<div style="height:{h}px;display:flex;align-items:center;justify-content:space-between;padding:0 24px;border-radius:18px;{hl}{st}">'
            f'<div><div style="font-size:38px;font-weight:700;color:{col};line-height:1.2">{lab}</div><div style="font-size:23px;font-weight:500;color:{MUTE}">{sub}</div></div>'
            f'<div style="font-size:46px;font-weight:800;color:{WHT}">{inr(amt)}</div></div>')

def progress(used, total, label):
    pct = used * 100 // total
    return (f'<div class="abs" style="left:56px;top:1150px;width:968px"><div style="display:flex;justify-content:space-between;font-size:27px;font-weight:600;color:{WHT};margin-bottom:12px"><div>{label}</div><div style="color:{GOLD}">{inr(used)} / {inr(total)}</div></div>'
            f'<div style="height:18px;border-radius:9px;background:#2a2a30"><div style="width:{pct}%;height:18px;border-radius:9px;background:{GOLD}"></div></div></div>')

def build(pre, cfg):
    rows = cfg['rows']; N = len(rows); n = N + 2; tot = cfg['total']
    # cover
    S[f'{pre}_1'] = (f'<div style="width:1080px;height:1350px;background:{BG}">{brand()}{counter(1, n)}'
        f'<div class="abs" style="left:56px;top:168px;width:968px;font-size:{cfg["h1"]}px;font-weight:800;line-height:1.25;color:{WHT}">{cfg["cover1"]}<span style="color:{GOLD}">{cfg["cover_gold"]}</span>{cfg["cover2"]}</div>'
        f'<div class="abs" style="left:56px;top:{cfg["subtop"]}px;width:968px;font-size:32px;font-weight:500;line-height:1.5;color:{MUTE}">{cfg["cover_sub"]}</div>'
        f'<div class="col chk" style="left:56px;top:640px;width:968px;height:620px;gap:0;overflow:hidden">' + ''.join(row(r, 'hide', 76) for r in rows[:8]) + '</div>'
        f'{swipe("Swipe")}{foot(cfg["foot"])}</div>')
    # reveal slides
    for k in range(1, N + 1):
        used = sum(r[2] for r in rows[:k])
        body = ''.join(row(r, 'show' if j < k - 1 else ('now' if j == k - 1 else 'hide')) for j, r in enumerate(rows))
        S[f'{pre}_{k+1}'] = (f'<div style="width:1080px;height:1350px;background:{BG}">{brand(True)}{counter(k+1, n)}'
            f'<div class="abs" style="left:56px;top:150px;width:968px;font-size:34px;font-weight:700;color:{WHT}">{cfg["tag"]}</div>'
            f'<div class="abs" style="left:56px;top:206px;width:968px;font-size:27px;font-weight:500;color:{MUTE}">{cfg["tag2"].format(k=k, N=N)}</div>'
            f'<div class="col chk" style="left:44px;top:296px;width:992px;height:{N*96}px">{body}</div>'
            f'{progress(used, tot, cfg["plabel"])}{swipe()}{foot(cfg["foot"])}</div>')
    # final
    g = cfg['groups']
    cards = ''.join(
        f'<div style="background:{CARD};border-radius:26px;padding:24px 34px;display:flex;align-items:center;justify-content:space-between;border-left:10px solid {c}">'
        f'<div><div style="font-size:36px;font-weight:700;color:{WHT}">{nm}</div><div style="font-size:24px;font-weight:500;color:{MUTE}">{ds}</div></div>'
        f'<div style="text-align:right"><div style="font-size:50px;font-weight:800;color:{c}">{inr(a)}</div><div style="font-size:26px;font-weight:600;color:{MUTE}">{p}%</div></div></div>'
        for nm, ds, a, p, c in g)
    S[f'{pre}_{n}'] = (f'<div style="width:1080px;height:1350px;background:{BG}">{brand(True)}{counter(n, n)}'
        f'<div class="abs" style="left:56px;top:158px;width:968px;font-size:64px;font-weight:800;line-height:1.28;color:{WHT}">{cfg["final1"]}<span style="color:{GOLD}">{inr(tot)}</span>{cfg["final2"]}</div>'
        f'<div class="col chk" style="left:56px;top:372px;width:968px;height:560px;gap:22px">{cards}</div>'
        f'<div class="abs" style="left:56px;top:956px;width:968px;background:{GOLD};color:#0E0E10;border-radius:30px;padding:26px 34px;font-size:33px;font-weight:700;line-height:1.5">{cfg["cta"]}</div>'
        f'<div class="abs" style="left:56px;top:1166px;width:968px;font-size:24px;font-weight:500;line-height:1.6;color:{MUTE}">{cfg["disc"]}</div></div>')
    return n

# ---- V1: Rs15,000, Tier 2, room share, Hinglish, savings LAST ----
V1 = dict(
    total=15000, h1=82, subtop=520,
    cover1='₹15,000 salary? ', cover_gold='2027 se pehle', cover2=' aise sambhalo',
    cover_sub='Pehli job, Tier 2 sheher, room share. Har slide par ek aur kharcha khulta hai. Aakhir mein dekhna bachat kitni bani.',
    foot='Ek udaharan. Sheher aur jeevanshaili ke hisaab se badalta hai',
    tag='₹15,000 salary, Tier 2 sheher, room share', tag2='Kharcha {k} / {N}. Neeche ke kharche abhi blur hain',
    plabel='Ab tak banta hua',
    rows=[('Room share', 'Kiraya, apna hissa', 3500, 'need'), ('Khana', 'Mess, tiffin ya ghar ka saaman', 3500, 'need'),
          ('Aana-jaana', 'Bus, auto, metro', 1500, 'need'), ('Bijli, paani, recharge', 'Mobile aur internet bhi', 1200, 'need'),
          ('Chhote kharche', 'Dawai, saaman, kapde', 1300, 'want'), ('Ghoomna-phirna', 'Dost, film, bahar ka khana', 800, 'want'),
          ('Emergency fund', 'Alag account mein, har mahine', 1200, 'save'), ('Bachat / SIP', 'Salary aate hi auto-debit', 2000, 'save')],
    final1='Kul ', final2=': kahan gaya?',
    groups=[('Zaroorat', 'Room, khana, aana-jaana, bijli-recharge', 9700, 65, GOLD), ('Chhote kharche', 'Shopping, dawai, ghoomna', 2100, 14, '#7FB2FF'), ('Bachat', 'Emergency fund + SIP', 3200, 21, GRN)],
    cta='Ye us dost ko bhejo jiski pehli salary aayi hai. Comment mein apni salary likho, agla budget usi ka banayenge.',
    disc='Ye ek udaharan hai, aapke sheher, kiraye aur jeevanshaili ke hisaab se alag hoga. Bachat ke liye SIP market jokhim ke adheen hai. Sirf shaikshik jaankari, vittiya salah nahi.')
# ---- V2: Rs25,000, metro single, Hindi, savings FIRST ----
V2 = dict(
    total=25000, h1=78, subtop=430,
    cover1='₹25,000 की salary? ', cover_gold='पहले अपने आप को पे करो', cover2='',
    cover_sub='मेट्रो शहर, अकेले रहने वाले के लिए एक उदाहरण। इस बार बचत सबसे पहले खुलेगी, ख़र्चे बाद में।',
    foot='एक उदाहरण। शहर और जीवनशैली के हिसाब से बदलता है',
    tag='₹25,000 salary, मेट्रो शहर, अकेले', tag2='ख़र्चा {k} / {N}। नीचे के ख़र्चे अभी blur हैं',
    plabel='अब तक बँटा हुआ',
    rows=[('बचत / SIP', 'Salary आते ही auto-debit', 3500, 'save'), ('इमरजेंसी फ़ंड', 'अलग खाते में, हर महीने', 1500, 'save'),
          ('किराया', 'शेयर फ़्लैट या कमरा', 9000, 'need'), ('खाना', 'मेस, tiffin या घर का सामान', 4500, 'need'),
          ('आना-जाना', 'मेट्रो, बस, ऑटो', 2000, 'need'), ('बिजली, वाई-फ़ाई, रिचार्ज', 'सब मिलाकर', 1500, 'need'),
          ('छोटे ख़र्चे', 'दवाई, सामान, कपड़े', 1500, 'want'), ('घूमना-फिरना', 'दोस्त, फ़िल्म, बाहर खाना', 1500, 'want')],
    final1='कुल ', final2=': कहाँ गया?',
    groups=[('बचत', 'SIP + इमरजेंसी फ़ंड, सबसे पहले', 5000, 20, GRN), ('ज़रूरत', 'किराया, खाना, आना-जाना, बिजली-रिचार्ज', 17000, 68, GOLD), ('छोटे ख़र्चे', 'सामान, दवाई, घूमना', 3000, 12, '#7FB2FF')],
    cta='ये उस दोस्त को भेजें जिसकी salary आते ही उड़ जाती है। कमेंट में बताएँ: आप बचत पहले रखते हैं या आख़िर में?',
    disc='ये एक उदाहरण है, आपके शहर, किराए और जीवनशैली के हिसाब से अलग होगा। SIP बाज़ार जोखिमों के अधीन है। सिर्फ़ शैक्षिक जानकारी, वित्तीय सलाह नहीं।')
for cfg in (V1, V2): assert sum(r[2] for r in cfg['rows']) == cfg['total'] and sum(g[2] for g in cfg['groups']) == cfg['total'], 'budget does not add up'
N1 = build('rv1', V1); N2 = build('rv2', V2)

async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        for k, h in S.items():
            await pg.set_content(BASE % h); await pg.wait_for_timeout(300)
            bad = await pg.evaluate('''()=>[...document.querySelectorAll('.chk')].map(c=>{const r=c.getBoundingClientRect();const k=[...c.children].map(x=>x.getBoundingClientRect());const top=Math.min(...k.map(a=>a.top)),bot=Math.max(...k.map(a=>a.bottom));return (top<r.top-2||bot>r.bottom+2||c.scrollWidth>c.clientWidth+2)?[Math.round(top-r.top),Math.round(bot-r.bottom),c.scrollWidth,c.clientWidth]:null}).filter(Boolean)''')
            if bad: print('OVERFLOW', k, bad)
            await pg.screenshot(path=f'{OUT}/{k}.png')
        await b.close()
asyncio.run(main())
for pre, n in (('rv1', N1), ('rv2', N2)):
    sh_ = Image.new('RGB', (n * 300, 375), '#ff00ff')
    for i in range(n): sh_.paste(Image.open(f'{OUT}/{pre}_{i+1}.png').convert('RGB').resize((296, 371)), (i * 300 + 2, 2))
    sh_.save(f'{OUT}/contact_{pre}.jpg', quality=85)
print('ok', len(S))
