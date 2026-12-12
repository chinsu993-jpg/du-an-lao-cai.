N='#13254D';G='#176B50';Y='#DDB877';R='#A6492F'
S=1920/1672
# so, ten, gio, diem tren anh goc (x,y), vi tri the (trai, tren) tren trang
PTS=[(1,'Nhà thờ đá','30–45 phút',(810,380),(680,318)),
(2,'Hồ Sa Pa','30–60 phút',(1060,515),(1260,615)),
(3,'Núi Hàm Rồng','1,5–2 giờ',(1220,258),(1455,282)),
(4,'Bản Cát Cát','2–3 giờ',(620,640),(380,815)),
(5,'Fansipan & Đại tượng Phật','4–5 giờ',(240,100),(318,12)),
(6,'Thác Bạc','45 phút',(650,215),(800,190)),
(7,'Đèo Ô Quy Hồ','1–1,5 giờ',(555,55),(705,8)),
(8,'Lao Chải – Tả Van','nửa ngày',(1420,575),(1535,742)),
(9,'Thung lũng Mường Hoa','ngắm, chụp ảnh',(920,770),(1095,935)),
(10,'Ga tàu leo núi Mường Hoa','10–15 phút',(1045,425),(1200,505)),
(11,'Chợ đêm Sa Pa','từ chập tối',(700,500),(420,555)),
(12,'Sun Plaza Sa Pa','check-in mái vòm',(945,300),(1150,190))]
def bando():
    lines='';tags=''
    for n,t,g,(x,y),(tx,ty) in PTS:
        px,py=x*S,y*S
        cx,cy=tx+24,ty+24
        lines+=f'<line x1="{px:.0f}" y1="{py:.0f}" x2="{cx}" y2="{cy}" stroke="#fff" stroke-width="5"/><line x1="{px:.0f}" y1="{py:.0f}" x2="{cx}" y2="{cy}" stroke="{N}" stroke-width="2.2"/><circle cx="{px:.0f}" cy="{py:.0f}" r="9" fill="{R}" stroke="#fff" stroke-width="3.5"/>'
        tags+=f'<div class="tg" style="left:{tx}px;top:{ty}px"><span class="mn">{n}</span><div><b>{t}</b><i>◷ {g}</i></div></div>'
    cx,cy=330*S,310*S
    tags+=f'<div class="tg sm" style="left:{cx-250:.0f}px;top:{cy+40:.0f}px"><b>Cáp treo Fansipan</b></div>'
    return f'''<section class="pg" style="background:#efe6d6">
<img class="abs" src="d3/gpt-sapa3.jpg" style="left:0;top:0;width:1920px;height:1081px">
<svg class="abs" style="left:0;top:0" width="1920" height="1080">{lines}</svg>{tags}
<div class="abs" style="right:50px;top:26px;text-align:right">
<div class="kick" style="color:{G};font-size:22px">BẢN ĐỒ · LÀO CAI</div>
<div style="font-family:Anton;font-size:132px;line-height:1;color:{N};letter-spacing:6px">SA PA</div>
<div class="script" style="font-size:50px;color:{R};margin-top:-4px">12 điểm phải đến</div></div>

<div class="abs" style="left:60px;top:930px;width:330px;font-size:16px;line-height:1.4;color:#5b5446">Bản đồ minh hoạ, không theo tỉ lệ, không dùng để dẫn đường.</div>
<svg class="abs" style="right:40px;bottom:38px;transform:rotate(-12deg);opacity:.85" width="170" height="170" viewBox="-100 -100 200 200"><g fill="none" stroke="{R}"><circle r="94" stroke-width="5"/><circle r="82" stroke-width="1.5"/><circle r="50" stroke-width="1.5"/></g>
<path id="bt1" d="M-66,0 A66,66 0 1,1 66,0" fill="none"/><path id="bt2" d="M-68,8 A68,68 0 0,0 68,8" fill="none"/>
<g fill="{R}" font-family="Anton" font-size="19" letter-spacing="4"><text><textPath href="#bt1" startOffset="50%" text-anchor="middle">ĐÃ ĐẾN SA PA</textPath></text><text font-size="15"><textPath href="#bt2" startOffset="50%" text-anchor="middle" dominant-baseline="hanging">TRIP XIN CHÀO</textPath></text></g>
<path d="M-34,16 L-12,-22 L2,-2 L12,-14 L34,16 Z" fill="{R}"/></svg>
<div class="band"></div></section>'''
CSSB=f'''
.tg{{position:absolute;white-space:nowrap;background:rgba(255,255,255,.96);border-radius:12px;padding:6px 16px 6px 6px;box-shadow:0 6px 16px rgba(19,37,77,.28);display:flex;align-items:center;gap:10px;z-index:3}}
.tg b{{display:block;font-size:21px;color:{N};line-height:1.15}} .tg i{{font-style:normal;font-size:16px;color:{R};font-weight:600}}
.tg.sm{{padding:5px 14px;background:{N}}} .tg.sm b{{color:#fff;font-size:17px}}
.mn{{display:inline-flex;width:38px;height:38px;border-radius:50%;background:{R};color:#fff;font-weight:700;font-size:20px;align-items:center;justify-content:center;flex:none;border:3px solid #fff;box-shadow:0 2px 6px rgba(0,0,0,.25)}}
'''
