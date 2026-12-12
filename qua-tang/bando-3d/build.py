from bando4 import bando,CSSB
N='#13254D';G='#176B50';Y='#DDB877';R='#A6492F';P='#FBF7EC';C='#F3EAD3'
def im(n): return f'i/{n}.jpg'
TORN='polygon(0 3%,4% 0,9% 2%,15% 0,22% 3%,30% 1%,38% 3%,46% 0,55% 2%,63% 0,71% 3%,80% 1%,88% 3%,95% 0,100% 2%,99% 12%,100% 24%,98% 37%,100% 50%,99% 63%,100% 76%,98% 88%,100% 97%,94% 100%,87% 98%,79% 100%,70% 97%,61% 100%,52% 98%,43% 100%,34% 97%,25% 100%,16% 98%,8% 100%,0 97%,2% 85%,0 72%,1% 58%,0 45%,2% 32%,0 18%)'
def stamp(txt1,txt2,size=210,col=R,rot=-12,style=''):
    return f'''<svg class="stamp" style="width:{size}px;height:{size}px;transform:rotate({rot}deg);{style}" viewBox="-100 -100 200 200">
<circle r="94" fill="none" stroke="{col}" stroke-width="4"/><circle r="84" fill="none" stroke="{col}" stroke-width="1.5" stroke-dasharray="3 4"/><circle r="52" fill="none" stroke="{col}" stroke-width="1.5"/>
<path id="st{size}{rot}" d="M-68,0 A68,68 0 1,1 68,0" fill="none"/><path id="sb{size}{rot}" d="M-70,8 A70,70 0 0,0 70,8" fill="none"/>
<g fill="{col}" font-family="Be Vietnam Pro" font-weight="700" font-size="15" letter-spacing="3"><text><textPath href="#st{size}{rot}" startOffset="50%" text-anchor="middle">{txt1}</textPath></text>
<text font-size="13"><textPath href="#sb{size}{rot}" startOffset="50%" text-anchor="middle" dominant-baseline="hanging">{txt2}</textPath></text></g>
<path d="M-34,14 L-14,-22 L0,-4 L12,-18 L34,14 Z" fill="none" stroke="{col}" stroke-width="3" stroke-linejoin="round"/><path d="M-40,22 H40" stroke="{col}" stroke-width="3"/><circle cx="22" cy="-26" r="6" fill="none" stroke="{col}" stroke-width="2.5"/></svg>'''
def plane(d,w=1920,h=1080,col='#fff',px=0,py=0,rot=0):
    return f'''<svg class="abs" style="left:0;top:0" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><path d="{d}" fill="none" stroke="{col}" stroke-width="3.5" stroke-dasharray="4 13" stroke-linecap="round"/>
<g transform="translate({px},{py}) rotate({rot}) scale(2.6)" fill="{col}"><path d="M0,-12 L3,-3 L13,3 L13,6 L3,3 L2,10 L5,13 L5,15 L0,13 L-5,15 L-5,13 L-2,10 L-3,3 L-13,6 L-13,3 L-3,-3 Z"/></g></svg>'''
def num(n,s=54,bg=R): return f'<span class="num" style="width:{s}px;height:{s}px;font-size:{int(s*.52)}px;background:{bg}">{n}</span>'
def foot(n,dark=False):
    return f'<div class="foot{" dk" if dark else ""}"><span>TRIP XIN CHÀO · CẨM NANG SA PA</span><span>{n:02d} / 12</span></div><div class="band"></div>'
def tag(t,bg=N): return f'<span class="tag" style="background:{bg}">{t}</span>'
def note(title,items,style='',rot=0,bg='#FFFDF6'):
    li=''.join(f'<li>{x}</li>' for x in items)
    return f'<div class="note" style="transform:rotate({rot}deg);{style}"><div class="pin"></div><div class="nin" style="background:{bg}"><h4>{title}</h4><ul>{li}</ul></div></div>'
def pol(n,cap,style,rot=0): return f'<div class="pol" style="transform:rotate({rot}deg);{style}"><img src="{im(n)}"><p>{cap}</p></div>'
def rp(n,style,rot=0,extra=''): return f'<div class="rp" style="transform:rotate({rot}deg);{style}"><img src="{im(n)}">{extra}</div>'

# ---------- 1 BIA
p1=f'''<section class="pg" style="background:{N}">
<img class="bg" src="{im('mua')}"><div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(19,37,77,.72) 0,rgba(19,37,77,.15) 45%,rgba(19,37,77,.0) 60%,rgba(19,37,77,.82) 100%)"></div>
{plane('M120,300 C420,120 700,420 980,250 S1380,90 1480,150',px=1488,py=156,rot=115)}
<div class="abs kick" style="left:110px;top:92px;color:#fff">QUÀ TẶNG TỪ TRIP XIN CHÀO &nbsp;·&nbsp; CẨM NANG TỰ ĐI 3 NGÀY 2 ĐÊM</div>
<div class="abs" style="left:96px;top:150px;font-family:Anton;font-size:470px;line-height:1;color:#fff;letter-spacing:10px;text-shadow:0 10px 40px rgba(0,0,0,.35)">SA PA</div>
<div class="abs script" style="left:250px;top:585px;font-size:128px;color:{Y};transform:rotate(-5deg);text-shadow:0 4px 18px rgba(0,0,0,.45)">nơi gặp gỡ đất trời</div>
{stamp('TRIP XIN CHÀO','LÀO CAI · VIỆT NAM',230,'#fff',12,'position:absolute;right:110px;top:80px;opacity:.92')}
<div class="abs" style="left:110px;bottom:84px;display:flex;gap:18px">
{''.join(f'<div class="chip"><b>{a}</b><span>{b}</span></div>' for a,b in [('01','Bản đồ minh hoạ'),('08','Điểm phải đến'),('12','Góc chụp đẹp'),('03','Ngày lịch trình'),('−10%','Voucher tặng kèm')])}
</div>
{rp('fansipan-3','position:absolute;right:110px;bottom:250px;width:300px;height:210px',5)}{rp('thi-tran-1','position:absolute;right:380px;bottom:220px;width:220px;height:270px',-6)}
<div class="band"></div></section>'''

# ---------- 2 BAN DO
PTS=[ # so, ten, gio, img, x,y,w, label dx,dy, trang
 (1,'Nhà thờ đá','30–45 phút','nhatho',710,380,180,(165,225),'tr. 3'),
 (2,'Hồ Sa Pa','30–60 phút','ho',700,150,330,(250,70),'tr. 3'),
 (3,'Núi Hàm Rồng','1,5–2 giờ','hamrong',930,300,290,(120,200),'tr. 3'),
 (4,'Bản Cát Cát','2–3 giờ','catcat',400,560,300,(40,210),'tr. 5'),
 (5,'Đỉnh Fansipan','4–5 giờ','moc',110,580,150,(-40,270),'tr. 4'),
 (6,'Thác Bạc','45 phút','thac',395,95,200,(140,190),'tr. 7'),
 (7,'Đèo Ô Quy Hồ','1–1,5 giờ','deo',40,120,330,(70,205),'tr. 7'),
 (8,'Lao Chải – Tả Van','nửa ngày','ruong',880,640,330,(40,290),'tr. 6'),
]
trees=''
import random;random.seed(7)
for _ in range(70):
    x=random.randint(20,1260);y=random.randint(20,960);s=random.uniform(.7,1.5);o=random.uniform(.25,.5)
    trees+=f'<g transform="translate({x},{y}) scale({s})" opacity="{o:.2f}"><ellipse cx="0" cy="-12" rx="9" ry="13" fill="#6FA37A"/><ellipse cx="-5" cy="-8" rx="6" ry="8" fill="#8CB98F"/><rect x="-1" y="0" width="2" height="7" fill="#8A6B4A"/></g>'
cont=''
for cx,cy,rx,ry in [(160,640,150,110),(160,640,230,180),(160,640,310,250),(180,240,170,90),(180,240,260,150),(1040,330,120,80),(1040,330,200,140),(950,820,200,120),(950,820,300,190)]:
    cont+=f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="#C9B88E" stroke-width="1.5" opacity=".45"/>'
MAPSVG=f'''<svg class="abs" style="left:0;top:0" width="1280" height="980" viewBox="0 0 1280 980">{cont}{trees}
<path d="M560,640 C660,700 760,720 860,790 S1080,900 1280,930" fill="none" stroke="#9CCBDD" stroke-width="16" stroke-linecap="round" opacity=".7"/>
<path d="M560,640 C660,700 760,720 860,790 S1080,900 1280,930" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="2 14" opacity=".8"/>
<g fill="none" stroke-linecap="round" stroke-linejoin="round">
<path d="M1280,90 C1150,130 1020,200 930,260 S820,400 800,470" stroke="#fff" stroke-width="20"/><path d="M1280,90 C1150,130 1020,200 930,260 S820,400 800,470" stroke="#E2C48F" stroke-width="12"/>
<path d="M800,470 C740,400 640,330 560,280 S380,270 200,330" stroke="#fff" stroke-width="20"/><path d="M800,470 C740,400 640,330 560,280 S380,270 200,330 L-10,360" stroke="#E2C48F" stroke-width="12"/>
<path d="M800,470 C860,560 900,640 980,720 S1100,820 1160,860" stroke="#fff" stroke-width="16"/><path d="M800,470 C860,560 900,640 980,720 S1100,820 1160,860" stroke="#E2C48F" stroke-width="9"/>
<path d="M800,470 C720,520 640,560 560,640" stroke="{R}" stroke-width="4" stroke-dasharray="3 11"/>
<path d="M800,470 C860,420 930,410 1010,420" stroke="{R}" stroke-width="4" stroke-dasharray="3 11"/>
<path d="M800,470 C810,380 820,320 850,270" stroke="{R}" stroke-width="4" stroke-dasharray="3 11"/>
<path d="M640,520 L240,640" stroke="{N}" stroke-width="3"/><path d="M640,520 L240,640" stroke="{N}" stroke-width="9" stroke-dasharray="2 46" />
</g>
<g transform="translate(640,520)"><rect x="-26" y="-14" width="52" height="28" rx="6" fill="{N}"/><rect x="-18" y="-7" width="36" height="14" rx="3" fill="#fff"/></g>
<g transform="translate(120,500) scale(.8)"><circle r="54" fill="#fff" stroke="{N}" stroke-width="2.5"/><path d="M0,-42 L10,0 L0,42 L-10,0 Z" fill="{N}"/><path d="M0,-42 L10,0 L-10,0 Z" fill="{R}"/></g>
</svg>'''
lm=''
for n,t,g,f,x,y,w,(dx,dy),tr in PTS:
    lm+=f'<img class="abs lmk" src="m/{f}.png" style="left:{x}px;top:{y}px;width:{w}px;{"-webkit-mask-image:linear-gradient(#000 72%,transparent);mask-image:linear-gradient(#000 72%,transparent)" if f in ("moc","nhatho") else ""}">'
lm+='<img class="abs lmk" src="m/cabin.png" style="left:400px;top:520px;width:74px"><img class="abs lmk" src="m/phat.png" style="left:262px;top:690px;width:92px">'
lab=''
for n,t,g,f,x,y,w,(dx,dy),tr in PTS:
    lab+=f'<div class="lab" style="left:{x+dx}px;top:{y+dy}px">{num(n,46)}<div><b>{t}</b><i>◷ {g}</i></div></div>'
CHK=[(1,'Nhà thờ đá',['Chụp mặt tiền lúc sáng sớm','Tối cuối tuần xem chợ tình']),(2,'Hồ Sa Pa',['Đi bộ một vòng hồ','Chụp bóng núi in mặt nước']),(3,'Núi Hàm Rồng',['Sân Mây nhìn toàn thị trấn','Vườn hoa, vườn đá']),(4,'Bản Cát Cát',['Cối giã gạo bằng nước','Thác Tiên Sa']),
(5,'Đỉnh Fansipan',['Chạm cột mốc 3.143 m','Săn biển mây buổi sáng']),(6,'Thác Bạc',['Leo bậc lên cầu ngắm thác','Ăn cá hồi, trứng nướng ven đường']),(7,'Đèo Ô Quy Hồ',['Cổng Trời ngắm hoàng hôn','Nhìn dải đèo vắt ngang núi']),(8,'Lao Chải – Tả Van',['Đi bộ giữa ruộng bậc thang','Ăn bữa cơm trong bản'])]
chk=''.join(f'<div class="ck">{num(n,40)}<div><b>{t}</b>{"".join(f"<span>☐ {x}</span>" for x in it)}</div></div>' for n,t,it in CHK)
p2=f'''<section class="pg">
<div class="abs" style="left:40px;top:50px;width:1280px;height:980px">{MAPSVG}{lm}{lab}
<div class="abs mlab" style="left:1050px;top:70px;transform:rotate(-24deg)">→ Lào Cai · 35 km</div><div class="abs mlab" style="left:6px;top:400px;transform:rotate(-8deg)">← đi Lai Châu</div>
<div class="abs mlab" style="left:640px;top:735px;color:#4E90A8;transform:rotate(22deg)">suối Mường Hoa</div><div class="abs mlab" style="left:250px;top:588px;transform:rotate(-17deg);color:{N}">cáp treo</div>
<div class="abs mlab" style="left:590px;top:468px;color:{N};font-weight:700;font-style:normal">Ga cáp treo</div>
<div class="abs mlab" style="left:540px;top:400px;color:{N};font-weight:700;font-style:normal;font-size:22px;letter-spacing:2px">THỊ TRẤN SA PA</div>
</div>
<div class="abs" style="right:0;top:0;width:590px;height:1080px;background:{N};color:#fff;padding:58px 50px 0 54px">
<div class="kick" style="color:{Y}">SA PA · LÀO CAI</div>
<div style="font-family:Anton;font-size:104px;line-height:1.05;letter-spacing:3px;margin-top:6px">BẢN ĐỒ</div>
<div class="script" style="font-size:62px;color:{Y};margin-top:-14px">8 điểm phải đến</div>
<div class="cks">{chk}</div>
<div style="font-size:17px;opacity:.7;margin-top:14px">Bản đồ vẽ minh hoạ, không theo tỉ lệ, không dùng để dẫn đường.</div>
</div>

<div class="band"></div></section>'''

# ---------- 3 THI TRAN
def cap(n,t,s): return f'<div class="cap">{num(n,44)}<div><b>{t}</b><i>{s}</i></div></div>'
p3=f'''<section class="pg">
<div class="abs" style="left:0;bottom:0;width:1920px;height:520px;background:{N};clip-path:polygon(0 38%,18% 20%,36% 34%,55% 12%,74% 30%,100% 8%,100% 100%,0 100%)"></div>
<div class="abs" style="left:100px;top:76px">{tag('ĐIỂM 1 · 2 · 3')}<h1 class="h1" style="margin-top:12px;font-size:100px">Thị trấn<br>trong sương</h1><div class="script" style="font-size:58px;color:{R}">đi bộ là tới</div></div>
<div class="abs facts" style="left:760px;top:96px">
<div><b>1.500–1.600 m</b><span>Độ cao thị trấn so với mực nước biển</span></div><div><b>Tháng 9–11 · 3–5</b><span>Trời trong, dễ đi, dễ chụp</span></div><div><b>Sáng sớm</b><span>Sương còn, người chưa đông</span></div></div>
{rp('ck2-nhatho','position:absolute;left:100px;top:480px;width:400px;height:470px',-4,cap(1,'Nhà thờ đá','Đứng chéo góc sân, lấy trọn tháp chuông'))}
{rp('ho-sa-pa-2','position:absolute;left:540px;top:400px;width:560px;height:370px',3,cap(2,'Hồ Sa Pa','Bờ phía đông, lúc mặt nước lặng'))}
{rp('ham-rong-4','position:absolute;left:1130px;top:430px;width:400px;height:500px',-3,cap(3,'Núi Hàm Rồng','Sân Mây: ngồi nghiêng, lấy nền mây'))}
{rp('ck2-chodem','position:absolute;left:1560px;top:400px;width:300px;height:400px',5,cap('★','Chợ đêm','Đồ nướng, thổ cẩm, từ chập tối'))}
<div class="abs tip" style="left:560px;top:820px;width:540px">Ba điểm này nằm gần nhau. Một buổi chiều đi bộ là đủ, không cần thuê xe.</div>
{foot(3,True)}</section>'''

# ---------- 4 FANSIPAN
p4=f'''<section class="pg">
<img class="abs" src="{im('fansipan-3')}" style="left:0;top:0;width:1060px;height:1080px;object-fit:cover;clip-path:polygon(0 0,100% 0,84% 100%,0 100%)">
<div class="abs" style="left:60px;top:60px">{tag('ĐIỂM 5',R)}</div>
<div class="abs" style="left:1090px;top:70px;width:780px">
<div class="kick" style="color:{G}">NÓC NHÀ ĐÔNG DƯƠNG</div>
<div style="display:flex;align-items:flex-end;gap:26px"><div style="font-family:Anton;font-size:200px;line-height:1.05;color:{N}">3.143<span style="font-size:90px"> M</span></div>
<svg width="150" height="170" viewBox="0 0 150 170" style="margin-bottom:26px"><path d="M75,10 L145,165 L5,165 Z" fill="{N}"/><path d="M75,10 L98,62 L84,54 L75,70 L64,52 L52,62 Z" fill="#fff"/><path d="M75,10 V-0" stroke="{R}" stroke-width="4"/><rect x="75" y="0" width="26" height="16" fill="{R}"/></svg></div>
<h1 class="h1" style="font-size:84px;margin-top:-6px">Fansipan</h1>
</div>
<div class="abs" style="left:1020px;top:500px;display:flex;gap:18px;align-items:center">
{rp('ck2-cotmoc','width:250px;height:230px',-3)}{rp('ck2-thap','width:190px;height:250px',3)}</div>
<div class="abs" style="left:1500px;top:400px;width:370px">{note('Góc chụp',['Cột mốc inox: xếp hàng trước 9 giờ','Cột cờ: đứng thấp, lấy trời','Đại tượng Phật: chụp từ bậc dưới'],rot=3)}</div>
<div class="abs row3" style="left:1000px;top:800px;width:860px">
<div><b>Lạnh hơn 8–10°C</b><span>so với thị trấn. Mang áo gió, găng tay.</span></div>
<div><b>Xem trời trước</b><span>Mù kín thì không thấy gì. Hỏi quầy vé trước khi mua.</span></div>
<div><b>~600 bậc cuối</b><span>từ ga trên lên đỉnh. Có tàu leo núi nếu mỏi.</span></div>
<div><b>~850.000đ</b><span>vé cáp treo khứ hồi, giá tham khảo.</span></div></div>
{foot(4)}</section>'''

# ---------- 5 CAT CAT
def dia(n,style): return f'<div class="dia" style="{style}"><img src="{im(n)}"></div>'
p5=f'''<section class="pg" style="background:{C}">
<img class="abs" src="{im('cat-cat-1')}" style="right:0;top:0;width:1180px;height:1080px;object-fit:cover;clip-path:polygon(26% 0,100% 0,100% 100%,0 100%)">
<div class="abs" style="left:560px;top:0;width:150px;height:1080px;background:{Y};clip-path:polygon(88% 0,100% 0,12% 100%,0 100%);opacity:.9"></div>
<div class="abs" style="left:100px;top:80px;width:600px">{tag('ĐIỂM 4',G)}<h1 class="h1" style="margin-top:14px">Bản<br>Cát Cát</h1><div class="script" style="font-size:54px;color:{R};white-space:nowrap">bản H'Mông dưới chân núi</div></div>
<div class="abs col" style="left:100px;top:500px;width:470px">
<div><b>2 km</b><span>từ trung tâm. Đi bộ hoặc xe ôm.</span></div><div><b>2–3 giờ</b><span>đi hết một vòng bản.</span></div><div><b>Bậc đá dốc</b><span>xuống thì dễ, lúc về phải leo ngược. Đi giày đế bám.</span></div><div><b>Có vé cổng</b><span>hỏi giá tại quầy trước khi vào.</span></div></div>
{dia('cat-cat-0','left:700px;top:560px;width:300px;height:300px')}{dia('cat-cat-2','left:900px;top:740px;width:240px;height:240px')}
<div class="abs" style="right:90px;top:90px;width:380px">{note('Góc chụp',['Cối giã gạo chạy bằng nước','Cầu treo qua suối','Thác Tiên Sa, đứng trên cầu'],rot=-3)}</div>
{foot(5)}</section>'''

# ---------- 6 MUONG HOA
p6=f'''<section class="pg">
<img class="abs" src="m/ruong-big.png" style="left:-60px;top:-40px;width:1150px;height:1150px">
<div class="abs" style="left:1080px;top:76px;width:760px">{tag('ĐIỂM 8',G)}<h1 class="h1" style="margin-top:14px;font-size:104px">Lao Chải<br>– Tả Van</h1><div class="script" style="font-size:66px;color:{R}">thung lũng Mường Hoa</div></div>
{pol('ck2-rungthieng','Rừng trong bản','position:absolute;left:1090px;top:480px;width:250px',-5)}{pol('ck2-ruongdeck','Ngồi ngắm ruộng','position:absolute;left:1340px;top:450px;width:250px',3)}{pol('ta-van-4','Bản Tả Van','position:absolute;left:1590px;top:490px;width:250px',-2)}
<div class="abs row3" style="left:1090px;top:820px;width:760px;grid-template-columns:repeat(3,1fr)">
<div><b>Cuối tháng 8–9</b><span>lúa chín vàng. Tháng 5–6 là mùa nước đổ.</span></div><div><b>8–12 km</b><span>đi bộ. Nên có người bản địa dẫn đường.</span></div><div><b>Sau mưa trơn</b><span>mang giày bám, áo mưa mỏng.</span></div></div>
<div class="abs" style="left:70px;top:630px;width:400px">{note('Góc chụp',['Đứng trên bờ ruộng cao, chụp xuống','Lấy người nhỏ giữa ruộng lớn','Nắng xiên 7–8 giờ và 16–17 giờ'],rot=-3)}</div>
{foot(6)}</section>'''

# ---------- 7 O QUY HO + THAC BAC
p7=f'''<section class="pg" style="background:{N}">
<img class="bg" src="{im('o-quy-ho-1')}"><div class="abs" style="inset:0;background:linear-gradient(90deg,rgba(19,37,77,.55) 0,rgba(19,37,77,0) 55%)"></div>
<div class="abs" style="left:100px;top:84px;color:#fff">{tag('ĐIỂM 6 · 7',R)}<div style="font-family:Anton;font-size:170px;line-height:1.15;letter-spacing:4px;margin-top:26px;text-shadow:0 6px 30px rgba(0,0,0,.35)">Ô QUY HỒ</div><div class="script" style="font-size:96px;color:{Y};margin-top:-24px;text-shadow:0 3px 14px rgba(0,0,0,.4)">đèo mây &amp; Thác Bạc</div></div>
{rp('thac-bac-4','position:absolute;left:100px;top:560px;width:300px;height:400px',-4,cap(6,'Thác Bạc','Cầu sắt giữa thác'))}{rp('o-quy-ho-5','position:absolute;left:440px;top:620px;width:460px;height:310px',3,cap(7,'Cổng Trời','Hoàng hôn 16:30–17:30'))}
<div class="abs frame" style="right:90px;top:120px;width:640px">
<h3>Trước khi đi</h3>
<div class="fr"><b>12 km</b><span>Thác Bạc cách thị trấn. Đèo Ô Quy Hồ xa hơn chút, khoảng 15 km.</span></div>
<div class="fr"><b>Một buổi chiều</b><span>Ghé thác trước, lên đèo sau để kịp hoàng hôn.</span></div>
<div class="fr"><b>Sương dày</b><span>Đường đèo cua gắt. Đi xe máy thì chậm, bật đèn, về trước khi tối.</span></div>
<div class="fr"><b>Trời mù</b><span>Không thấy đèo, không thấy mây. Xem dự báo rồi hãy đi.</span></div>
<div class="fr"><b>Rất gió</b><span>Mang áo khoác kể cả mùa hè.</span></div></div>
{foot(7,True)}</section>'''

# ---------- 8 GOC CHUP
GC=[('thi-tran-2','Nhà thờ đá','Sáng sớm, ít người'),('fansipan-0','Đỉnh Fansipan','Bình minh trên mây'),('ga-cap-treo-0','Cabin cáp treo','Ngồi sát cửa kính'),('cat-cat-2','Lối vào Cát Cát','Chụp dọc, lấy bậc đá'),('lao-chai-4','Ruộng Lao Chải','Nắng xiên buổi chiều'),('thac-bac-1','Thác Bạc','Quay lưng, nhìn thác'),
('ho-sa-pa-5','Thị trấn từ trên cao','Sau mưa, mây vờn'),('o-quy-ho-2','Đèo Ô Quy Hồ','Giờ vàng trước hoàng hôn'),('ham-rong-1','Núi Hàm Rồng','Tia nắng xuyên mây'),('ta-van-1','Tả Van','Đứng cao, lấy khúc suối'),('cho-dem-2','Chợ đêm','Chụp từ tầng hai'),('luu-tru-5','Homestay view ruộng','Mở cửa ban công')]
gc=''.join(f'<div class="gc"><img src="{im(a)}"><div><b>{i+1:02d} · {b}</b><i>{c}</i></div></div>' for i,(a,b,c) in enumerate(GC))
p8=f'''<section class="pg" style="background:{N}">
<div class="abs" style="left:80px;top:70px;width:400px;color:#fff"><div class="kick" style="color:{Y}">LƯU LẠI MÀ CHỤP</div><div style="font-family:Anton;font-size:150px;line-height:1.02;letter-spacing:3px;margin-top:8px">12<br>GÓC<br>CHỤP</div><div class="script" style="font-size:70px;color:{Y}">đẹp nhất Sa Pa</div>
<p style="font-size:24px;line-height:1.5;opacity:.85;margin-top:26px">Giờ đẹp nhất trong ngày: 6–8 giờ sáng và 16–17:30 chiều.</p></div>
<div class="abs gcs" style="left:500px;top:60px;width:1360px;height:940px">{gc}</div>
{foot(8,True)}</section>'''

# ---------- 9 LICH TRINH
LT=[('NGÀY 1','Làm quen thị trấn','thi-tran-0',N,[('Sáng','Đến Sa Pa, gửi đồ, ăn sáng'),('Chiều','Đi bộ xuống bản Cát Cát'),('Tối','Nhà thờ đá, chợ đêm, đồ nướng')]),
('NGÀY 2','Chạm nóc nhà Đông Dương','ga-cap-treo-4',R,[('Sáng','Cáp treo lên đỉnh Fansipan'),('Chiều','Núi Hàm Rồng, dạo hồ Sa Pa'),('Tối','Lẩu cá hồi, nghỉ sớm')]),
('NGÀY 3','Ruộng bậc thang & đèo mây','lao-chai-1',G,[('Sáng','Trekking Lao Chải – Tả Van'),('Trưa','Ăn cơm trong bản'),('Chiều','Thác Bạc, Ô Quy Hồ rồi về Lào Cai')])]
lt=''
for d,t,f,c,its in LT:
    li=''.join(f'<li><b style="color:{c}">{a}</b><span>{b}</span></li>' for a,b in its)
    lt+=f'<div class="day"><div class="arch"><img src="{im(f)}"></div><div class="dn" style="background:{c}">{d}</div><h3>{t}</h3><ul>{li}</ul></div>'
p9=f'''<section class="pg">
{plane('M90,250 C380,330 560,150 900,230 S1500,330 1820,200',col=Y,px=1826,py=196,rot=62)}
<div class="abs" style="left:100px;top:64px"><div class="kick" style="color:{G}">LỊCH TRÌNH GỢI Ý</div><h1 class="h1" style="font-size:96px">3 ngày 2 đêm <span class="script" style="font-size:100px;color:{R};font-weight:700">ở Sa Pa</span></h1></div>
<div class="abs days" style="left:100px;top:280px;width:1720px">{lt}</div>
{foot(9)}</section>'''

# ---------- 10 LUU Y
p10=f'''<section class="pg" style="background:{N}">
<img class="bg" src="{im('o-quy-ho-3')}" style="filter:brightness(.72)">
<div class="abs" style="left:100px;top:70px;color:#fff"><div class="kick" style="color:#fff">ĐỌC TRƯỚC KHI XÁCH BA LÔ</div><div style="font-family:Anton;font-size:140px;letter-spacing:3px;line-height:1.05">LƯU Ý &amp; KHÓ KHĂN</div></div>
<div class="abs" style="left:90px;top:360px;width:420px">{note('Thời tiết',['Một ngày có thể đủ bốn mùa','Mùa đông dưới 5°C, có khi có băng','Mù kín thì đổi điểm, đừng cố'],rot=-3)}</div>
<div class="abs" style="left:540px;top:420px;width:400px">{note('Giày & áo',['Giày đế bám, không đi dép lê','Áo gió, áo mưa mỏng','Kem chống nắng trên đỉnh'],rot=2,bg='#F8EFD9')}</div>
<div class="abs" style="left:970px;top:350px;width:400px">{note('Tiền & giá',['Mang sẵn tiền mặt khi vào bản','Hỏi giá trước khi ăn, khi thuê','Giữ vé cổng đến hết chuyến'],rot=-2)}</div>
<div class="abs" style="left:1400px;top:410px;width:420px">{note('Di chuyển',['Đường đèo cua gắt, hay có sương','Thuê xe máy: kiểm phanh, lốp, đèn','Về lại thị trấn trước khi trời tối'],rot=3,bg='#F8EFD9')}</div>
<div class="abs" style="left:540px;top:770px;width:840px">{note('Ứng xử trong bản',['Xin phép trước khi chụp người, nhất là người già và trẻ nhỏ','Không cho trẻ em tiền hoặc kẹo; nếu muốn giúp, hãy mua hàng của bà con'],rot=-1)}</div>
{foot(10,True)}</section>'''

# ---------- 11 BAO GIA
p11=f'''<section class="pg" style="background:{C}">
<img class="abs" src="{im('bia')}" style="left:0;top:0;width:900px;height:1080px;object-fit:cover">
<div class="abs" style="left:0;top:0;width:900px;height:1080px;background:linear-gradient(0deg,rgba(19,37,77,.8),rgba(19,37,77,0) 55%)"></div>
<div class="abs" style="left:70px;bottom:130px;width:760px;color:#fff"><div class="script" style="font-size:92px;color:{Y};line-height:1">Không muốn tự lo?</div><p style="font-size:30px;line-height:1.45;margin-top:14px">Để Trip Xin Chào lo xe, phòng, vé và người dẫn đường. Chị chỉ việc đi và chụp.</p></div>
<div class="abs" style="left:980px;top:70px;width:860px">
<div class="kick" style="color:{G}">CHI PHÍ THAM KHẢO KHI TỰ ĐI</div>
<table class="gia"><tr><td>Vé cáp treo Fansipan khứ hồi</td><td>~850.000đ</td></tr><tr><td>Tàu Mường Hoa khứ hồi</td><td>~200.000đ</td></tr><tr><td>Xe khách Hà Nội – Sa Pa, một chiều</td><td>300.000–550.000đ</td></tr><tr><td>Ô tô riêng, một chiều</td><td>từ 2.160.000đ</td></tr></table>
<p style="font-size:20px;color:#5b6478;margin-top:10px">Giá thay đổi theo mùa và ngày lễ. Hỏi lại trước khi đi.</p>
<div class="ve"><div class="vl"><span>VOUCHER TẶNG CHỊ</span><b>GIẢM 10%</b><i>tour Sa Pa của Trip Xin Chào</i><div class="code">Mã: <u>SAPA10</u></div></div><div class="vr"><img src="i/qr.png"><span>Quét để nhận<br>báo giá</span></div></div>
<div style="display:flex;gap:30px;align-items:center;margin-top:34px"><div style="font-size:26px;line-height:1.5"><b style="font-size:34px;font-family:'Playfair Display'">tripxinchao.com</b><br>Gửi mã <b>SAPA10</b> khi đặt, bên em trừ thẳng 10% trên báo giá.</div></div>
</div>
{stamp('TRIP XIN CHÀO','ƯU ĐÃI BẠN ĐỌC',200,'#fff',-12,'position:absolute;left:60px;top:50px;opacity:.95')}
<div class="foot" style="left:980px"><span>TRIP XIN CHÀO · CẨM NANG SA PA</span><span>11 / 12</span></div><div class="band"></div></section>'''

# ---------- 12 HEN GAP
p12=f'''<section class="pg">
<img class="abs" src="{im('ho-sa-pa-3')}" style="left:0;bottom:0;width:1920px;height:640px;object-fit:cover;clip-path:polygon(0 30%,10% 22%,22% 30%,34% 14%,48% 26%,60% 10%,74% 24%,88% 8%,100% 20%,100% 100%,0 100%)">
<div class="abs" style="left:0;bottom:0;width:1920px;height:640px;background:{N};opacity:.9;clip-path:polygon(0 22%,10% 14%,22% 22%,34% 6%,48% 18%,60% 2%,74% 16%,88% 0,100% 12%,100% 20%,88% 8%,74% 24%,60% 10%,48% 26%,34% 14%,22% 30%,10% 22%,0 30%)"></div>
{plane('M200,330 C520,200 760,400 1040,300 S1500,180 1700,260',col=N,px=1706,py=262,rot=75)}
<div class="abs" style="left:0;top:70px;width:1920px;text-align:center">{stamp('TRIP XIN CHÀO','LÀO CAI · VIỆT NAM',150,R,0,'margin:0 auto;display:block')}
<div class="script" style="font-size:190px;color:{N};line-height:1;margin-top:6px">Hẹn gặp chị ở Sa Pa</div>
<div class="kick" style="color:{G};margin-top:18px;font-size:26px">TRIPXINCHAO.COM &nbsp;·&nbsp; MÃ ƯU ĐÃI SAPA10</div></div>
<div class="band"></div></section>'''

CSS=f'''
@page{{size:1920px 1080px;margin:0}} *{{box-sizing:border-box;margin:0;padding:0}} body{{background:#888;font-family:'Be Vietnam Pro',sans-serif;color:{N}}}
.pg{{width:1920px;height:1080px;position:relative;overflow:hidden;background:{P};page-break-after:always;break-after:page}}
.abs{{position:absolute}} .bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.script{{font-family:'Dancing Script',cursive;font-weight:700;line-height:1.05}}
.kick{{font-size:24px;letter-spacing:7px;font-weight:700}}
.h1{{font-family:'Playfair Display',serif;font-weight:900;font-size:124px;line-height:1.02;color:{N}}}
.tag{{display:inline-block;color:#fff;font-size:24px;font-weight:700;letter-spacing:5px;padding:9px 22px;border-radius:40px}}
.num{{display:inline-flex;align-items:center;justify-content:center;border-radius:50%;color:#fff;font-weight:700;flex:none;border:3px solid #fff;box-shadow:0 2px 8px rgba(0,0,0,.25)}}
.band{{position:absolute;left:0;right:0;bottom:0;height:18px;background:url(i/vien-ngang.png) repeat-x left center/auto 18px}}
.foot{{position:absolute;left:100px;right:100px;bottom:34px;display:flex;justify-content:space-between;font-size:18px;letter-spacing:4px;font-weight:600;color:{N};opacity:.6}} .foot.dk{{color:#fff;opacity:.75}}
.stamp{{flex:none}}
.chip{{background:rgba(255,255,255,.14);border:1.5px solid rgba(255,255,255,.55);backdrop-filter:blur(6px);border-radius:18px;padding:12px 22px;color:#fff;display:flex;align-items:center;gap:14px}}
.chip b{{font-family:Anton;font-size:46px;color:{Y};font-weight:400}} .chip span{{font-size:22px;font-weight:600;line-height:1.2;max-width:150px}}
.rp{{border-radius:26px;overflow:hidden;border:7px solid #fff;box-shadow:0 14px 34px rgba(19,37,77,.3);position:relative;flex:none}} .rp img{{width:100%;height:100%;object-fit:cover;display:block}}
.cap{{position:absolute;left:0;right:0;bottom:0;padding:44px 16px 14px;background:linear-gradient(0deg,rgba(19,37,77,.9),rgba(19,37,77,0));color:#fff;display:flex;gap:12px;align-items:center}}
.cap b{{display:block;font-size:26px}} .cap i{{font-style:normal;font-size:19px;opacity:.9;line-height:1.25;display:block}}
.facts{{display:flex;gap:40px;width:1060px}} .facts div{{flex:1;border-top:4px solid {Y};padding-top:14px}} .facts b{{display:block;font-family:'Playfair Display';font-size:38px}} .facts span{{font-size:23px;line-height:1.35;color:#42506b}}
.tip{{background:{Y};color:{N};font-size:24px;font-weight:600;line-height:1.35;padding:16px 24px;border-radius:18px;transform:rotate(-1.5deg)}}
.note{{position:relative;filter:drop-shadow(0 10px 18px rgba(0,0,0,.28))}} .nin{{clip-path:{TORN};padding:44px 34px 38px}}
.note h4{{font-family:'Playfair Display';font-size:38px;color:{R};margin-bottom:8px}} .note ul{{list-style:none}} .note li{{font-size:24px;line-height:1.35;padding:7px 0 7px 26px;position:relative;border-bottom:1.5px dashed #d9c9a3}} .note li:last-child{{border:0}}
.note li:before{{content:'';position:absolute;left:2px;top:19px;width:10px;height:10px;background:{G};transform:rotate(45deg)}}
.pin{{position:absolute;left:50%;top:-6px;width:120px;height:36px;margin-left:-60px;background:rgba(221,184,119,.85);transform:rotate(-3deg);z-index:2}}
.row3{{display:grid;grid-template-columns:repeat(4,1fr);gap:22px}} .row3 div{{border-top:4px solid {Y};padding-top:12px}} .row3 b{{display:block;font-family:'Playfair Display';font-size:30px;color:{N}}} .row3 span{{font-size:21px;line-height:1.35;color:#42506b}}
.col div{{display:flex;gap:20px;align-items:baseline;padding:13px 0;border-bottom:2px dashed #cdb98b}} .col b{{font-family:'Playfair Display';font-size:32px;width:190px;flex:none;color:{G}}} .col span{{font-size:23px;line-height:1.35}}
.dia{{position:absolute;transform:rotate(45deg);overflow:hidden;border:8px solid #fff;box-shadow:0 12px 30px rgba(19,37,77,.3)}} .dia img{{width:142%;height:142%;margin:-21%;object-fit:cover;transform:rotate(-45deg)}}
.pol{{background:#fff;padding:12px 12px 6px;box-shadow:0 12px 26px rgba(19,37,77,.28)}} .pol img{{width:100%;height:230px;object-fit:cover;display:block}} .pol p{{font-family:'Dancing Script';font-size:32px;text-align:center;padding:4px 0;color:{N}}}
.frame{{background:rgba(251,247,236,.95);padding:38px 44px;border:3px solid {Y};outline:3px solid {Y};outline-offset:-16px;border-radius:6px;box-shadow:0 20px 50px rgba(0,0,0,.35)}}
.frame h3{{font-family:'Playfair Display';font-size:50px;color:{R};text-align:center;margin-bottom:10px}}
.fr{{display:flex;gap:18px;padding:13px 0;border-bottom:1.5px dashed #cdb98b;align-items:baseline}} .fr:last-child{{border:0}} .fr b{{font-family:'Playfair Display';font-size:29px;width:200px;flex:none;color:{G}}} .fr span{{font-size:22px;line-height:1.35}}
.gcs{{display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(3,1fr);gap:16px}} .gc{{position:relative;border-radius:18px;overflow:hidden;border:4px solid #fff}} .gc img{{width:100%;height:100%;object-fit:cover;display:block}}
.gc div{{position:absolute;left:0;right:0;bottom:0;padding:38px 14px 10px;background:linear-gradient(0deg,rgba(19,37,77,.92),rgba(19,37,77,0));color:#fff}} .gc b{{display:block;font-size:23px}} .gc i{{font-style:normal;font-size:19px;color:{Y}}}
.days{{display:grid;grid-template-columns:repeat(3,1fr);gap:44px}} .day{{background:#fff;border-radius:28px;padding:0 30px 26px;box-shadow:0 10px 30px rgba(19,37,77,.14);position:relative}}
.arch{{height:290px;margin:0 -30px;border-radius:28px 28px 0 0;overflow:hidden;clip-path:polygon(0 0,100% 0,100% 86%,50% 100%,0 86%)}} .arch img{{width:100%;height:100%;object-fit:cover}}
.dn{{position:absolute;left:30px;top:22px;color:#fff;font-family:Anton;font-size:34px;letter-spacing:3px;padding:6px 20px;border-radius:12px}}
.day h3{{font-family:'Playfair Display';font-size:38px;margin:14px 0 6px;line-height:1.15}} .day ul{{list-style:none}} .day li{{display:flex;gap:16px;padding:12px 0;border-bottom:1.5px dashed #d9c9a3;font-size:24px;line-height:1.3}} .day li:last-child{{border:0}} .day li b{{width:82px;flex:none}}
.gia{{width:100%;border-collapse:collapse;margin-top:14px}} .gia td{{font-size:27px;padding:15px 0;border-bottom:2px dashed #cdb98b}} .gia td:last-child{{text-align:right;font-weight:700;font-family:'Playfair Display';font-size:31px;white-space:nowrap}}
.ve{{display:flex;margin-top:30px;background:{N};color:#fff;border-radius:24px;overflow:hidden;position:relative;-webkit-mask:radial-gradient(circle 22px at 590px 0,transparent 98%,#000) top/100% 51% no-repeat,radial-gradient(circle 22px at 590px 100%,transparent 98%,#000) bottom/100% 51% no-repeat}}
.vl{{width:590px;padding:30px 40px;border-right:3px dashed {Y}}} .vl span{{font-size:22px;letter-spacing:6px;color:{Y};font-weight:700;display:block}} .vl b{{font-family:Anton;font-size:120px;font-weight:400;line-height:1.1;display:block;white-space:nowrap;color:#fff}} .vl i{{font-style:normal;font-size:25px;display:block}}
.code{{margin-top:14px;font-size:27px}} .code u{{text-decoration:none;background:{Y};color:{N};font-weight:700;padding:4px 18px;border-radius:8px;letter-spacing:4px}}
.vr{{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;padding:20px}} .vr img{{width:170px;height:170px;background:#fff;padding:8px;border-radius:12px}} .vr span{{font-size:20px;text-align:center;line-height:1.3}}
.lmk{{filter:drop-shadow(0 6px 10px rgba(80,60,20,.18))}}
.lab{{position:absolute;display:flex;gap:10px;align-items:center;background:#fff;border-radius:16px;padding:8px 18px 8px 8px;box-shadow:0 6px 16px rgba(19,37,77,.2);white-space:nowrap}} .lab b{{display:block;font-size:22px;line-height:1.15}} .lab i{{font-style:normal;font-size:18px;color:{R};font-weight:600}}
.mlab{{font-size:20px;font-style:italic;color:{R};font-weight:600;white-space:nowrap}}
.cks{{margin-top:14px}} .ck{{display:flex;gap:14px;padding:9px 0;border-bottom:1px solid rgba(221,184,119,.35)}} .ck b{{display:block;font-size:23px;color:{Y}}} .ck div span{{display:block;font-size:19px;line-height:1.35;opacity:.92}}
'''
exec(open('them.py').read())
exec(open('goc.py').read())
HTML=f'''<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&family=Playfair+Display:wght@700;900&family=Be+Vietnam+Pro:wght@400;600;700&family=Dancing+Script:wght@700&display=swap"><style>{CSS}{CSSB}</style></head><body>
{p1}{bando()}{p3}{p4}{p5}{p6}{p7}{p8}{p9}{pA}{pB}{pC}{pD}{p10}{p11}{p12}</body></html>'''
import re
_ps=HTML.split('<section');HTML=_ps[0]+''.join('<section'+re.sub(r'\d+ / 12',f'{i:02d} / 17',x) for i,x in enumerate(_ps[1:],1))
open('sapa.html','w').write(HTML)
