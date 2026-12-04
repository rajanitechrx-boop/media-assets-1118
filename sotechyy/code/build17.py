import asyncio, os
from playwright.async_api import async_playwright
from PIL import Image
OUT='/home/claude/learn/samples'
BASE='''<html><head><meta charset="utf-8"><style>
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;font-family:'Poppins',sans-serif;position:relative;overflow:hidden}
.abs{position:absolute}
</style></head><body>%s</body></html>'''
def dots(n,i,col,act):
    s=''.join(f'<div style="width:{26 if j==i else 12}px;height:12px;border-radius:6px;background:{act if j==i else col}"></div>' for j in range(n))
    return f'<div class="abs" style="left:72px;top:1262px;display:flex;gap:10px">{s}</div>'
S={}
# ---- Style 1: BLACK-BOLD (user favourite): near-black, huge white bold, ONE yellow word
def bb(n,i,body): return f'<div style="width:1080px;height:1350px;background:#0B0B0D;color:#fff">{body}{dots(n,i,"#3a3a3f","#FFC93C")}<div class="abs" style="right:72px;top:1250px;font-size:26px;font-weight:600;color:#777">SWIPE →</div></div>'
S['bb1']=bb(5,0,'''<div class="abs" style="left:72px;top:150px;width:936px;font-size:44px;font-weight:600;color:#9a9aa2">सैलरी ₹45,000</div>
<div class="abs" style="left:72px;top:250px;width:936px;font-size:112px;font-weight:800;line-height:1.18;letter-spacing:-1px">फिर भी महीने के आख़िर में <span style="color:#FFC93C">जेब ख़ाली?</span></div>
<div class="abs" style="left:72px;top:1000px;width:936px;font-size:36px;font-weight:500;color:#b9b9c0;line-height:1.5">एक छोटी सी आदत जो हिसाब बदल देती है →</div>''')
S['bb2']=bb(5,1,'''<div class="abs" style="left:72px;top:170px;width:936px;font-size:36px;font-weight:600;color:#FFC93C">पहली बात</div>
<div class="abs" style="left:72px;top:250px;width:936px;font-size:92px;font-weight:800;line-height:1.22">सैलरी आते ही <span style="color:#FFC93C">पहले</span> अपना हिस्सा अलग करो।</div>
<div class="abs" style="left:72px;top:900px;width:936px;font-size:38px;font-weight:500;color:#b9b9c0;line-height:1.55">बचा हुआ खर्च करो, खर्च के बाद बचाना मुश्किल होता है।</div>''')
# ---- Style 2: PAPER-EDITORIAL: cream, big numbered chapters, coral numerals, one highlight bar
def pe(n,i,body): return f'<div style="width:1080px;height:1350px;background:#F4ECDD;color:#1b1b1b"><div class="abs" style="left:72px;top:70px;font-size:24px;font-weight:700;letter-spacing:3px;color:#B03A2E">SOTECHYY · MONEY</div>{body}{dots(n,i,"#d8cdb8","#B03A2E")}<div class="abs" style="right:72px;top:1250px;font-size:26px;font-weight:700;color:#B03A2E">SWIPE →</div></div>'
S['pe1']=pe(6,0,'''<div class="abs" style="left:72px;top:230px;width:936px;font-size:100px;font-weight:800;line-height:1.2">घर का बजट <span style="background:linear-gradient(transparent 58%,#FFD35C 58%)">5 चीज़ों</span> में बँटा है</div>
<div class="abs" style="left:72px;top:900px;width:936px;font-size:40px;font-weight:500;line-height:1.55;color:#444">पहली चीज़ से शुरू करते हैं →</div>''')
S['pe2']=pe(6,1,'''<div class="abs" style="left:72px;top:200px;font-size:300px;font-weight:800;line-height:1;color:#B03A2E">1.</div>
<div class="abs" style="left:72px;top:560px;width:936px;font-size:84px;font-weight:800;line-height:1.22">किराया / EMI</div>
<div class="abs" style="left:72px;top:760px;width:936px;font-size:40px;font-weight:500;line-height:1.6;color:#444">सबसे पहले तय होता है। सैलरी का बड़ा हिस्सा यहीं जाता है।</div>
<div class="abs" style="left:72px;top:1010px;width:936px;border-top:3px solid #1b1b1b;padding-top:18px;font-size:30px;font-weight:600;color:#555">सिर्फ़ शैक्षिक जानकारी, वित्तीय सलाह नहीं</div>''')
# ---- Style 3: ALERT-EXPLAINER (scam warning): deep navy, yellow pill, red X, big warning line
def ae(n,i,body): return f'<div style="width:1080px;height:1350px;background:#101a33;color:#fff">{body}{dots(n,i,"#2c3a63","#FFC93C")}<div class="abs" style="right:72px;top:1250px;font-size:26px;font-weight:600;color:#8d9ac0">SWIPE →</div></div>'
S['ae1']=ae(5,0,'''<div class="abs" style="left:72px;top:150px;background:#FFC93C;color:#101a33;border-radius:60px;padding:14px 38px;font-size:36px;font-weight:800">⚠ सावधान</div>
<div class="abs" style="left:72px;top:290px;width:936px;font-size:100px;font-weight:800;line-height:1.2">"फ्री" स्कीम का <span style="color:#FF5A4F">फ़ॉर्म भरवाने</span> के पैसे माँगें?</div>
<div class="abs" style="left:72px;top:1000px;width:936px;font-size:38px;font-weight:500;color:#b4bddb;line-height:1.5">सरकारी पोर्टल पर आवेदन आम तौर पर फ़्री होता है →</div>''')
S['ae2']=ae(5,1,'''<div class="abs" style="left:72px;top:170px;font-size:300px;font-weight:800;line-height:1;color:#FF5A4F">✕</div>
<div class="abs" style="left:72px;top:520px;width:936px;font-size:88px;font-weight:800;line-height:1.22">एजेंट को <span style="color:#FFC93C">फ़ीस</span> देने से पहले रुको</div>
<div class="abs" style="left:72px;top:900px;width:936px;font-size:38px;font-weight:500;color:#b4bddb;line-height:1.55">पहले आधिकारिक वेबसाइट या नज़दीकी CSC/बैंक से पुष्टि करो।</div>
<div class="abs" style="left:72px;top:1130px;width:936px;font-size:28px;font-weight:600;color:#8d9ac0">नमूना डिज़ाइन · असली नियम और तारीख़ें पोस्ट से पहले जाँचे जाएँगे</div>''')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        for k,h in S.items():
            await pg.set_content(BASE%h); await pg.wait_for_timeout(400)
            await pg.screenshot(path=f'{OUT}/{k}.png')
        await b.close()
asyncio.run(main())
ks=list(S); sh=Image.new('RGB',(6*360,480),'white')
for i,k in enumerate(ks):
    im=Image.open(f'{OUT}/{k}.png'); im.thumbnail((356,476)); sh.paste(im,(i*360+2,2))
sh.save(f'{OUT}/contact.jpg',quality=82)
