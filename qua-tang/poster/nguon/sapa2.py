from tpl import *
MW,MH=780,580
m=[f'<svg viewBox="0 0 {MW} {MH}" width="{MW}" height="{MH}">',
 f'<defs><clipPath id="c"><rect width="{MW}" height="{MH}" rx="22"/></clipPath></defs><g clip-path="url(#c)">',
 f'<rect width="{MW}" height="{MH}" fill="#DCEBD3"/>',
 f'<path d="M0 0 H{MW} V150 Q600 110 480 150 Q330 200 180 150 Q80 120 0 170 Z" fill="#CFE6F2"/>',
 f'<path d="M300 {MH} Q420 430 560 420 Q700 410 {MW} 470 V{MH} Z" fill="#EEF2C6"/>',
 # dãy Hoàng Liên
 mtn(40,330,1.3,'#8FB89A'),mtn(215,345,1.15,'#9CC3A5'),mtn(40,500,1.2,'#A9CDB0',False),mtn(210,520,1.0,'#9CC3A5',False),
 mtn(120,395,2.0,'#7FAE8C'),flag(120,228),
 mtn(705,140,1.0,'#A9CDB0',False),
 # suối Mường Hoa
 f'<path d="M330 400 Q420 440 520 450 Q640 465 780 540" fill="none" stroke="#7FBBD6" stroke-width="9" stroke-linecap="round"/><path d="M330 400 Q420 440 520 450 Q640 465 780 540" fill="none" stroke="#DFF3FB" stroke-width="3" stroke-dasharray="10 14" stroke-linecap="round"/>',
 terrace(560,490,1.1),terrace(700,400,0.9),terrace(440,520,0.8),
 # đường
 f'<path d="M780 262 Q700 320 520 268" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round"/><path d="M780 262 Q700 320 520 268" fill="none" stroke="#C9B48E" stroke-width="3" stroke-dasharray="12 10"/>',
 # tuyến ngày 1
 f'<path d="M395 268 Q360 320 345 368" fill="none" stroke="{D1}" stroke-width="5" stroke-dasharray="3 11" stroke-linecap="round"/>',
 # ngày 2: thị trấn - ga - Fansipan (cáp), thị trấn - Thác Bạc - Ô Quy Hồ
 f'<path d="M400 262 Q320 250 262 292" fill="none" stroke="{D2}" stroke-width="5" stroke-dasharray="3 11" stroke-linecap="round"/>',
 f'<path d="M250 285 L132 240" fill="none" stroke="{N}" stroke-width="2.5"/>',cabin(215,284,1),cabin(170,267,1),
 f'<path d="M420 225 Q330 150 240 120 Q200 140 170 110 Q150 150 110 170" fill="none" stroke="{D2}" stroke-width="5" stroke-dasharray="3 11" stroke-linecap="round"/>',
 # ngày 3
 f'<path d="M470 285 Q520 345 590 395 Q640 430 690 470" fill="none" stroke="{D3}" stroke-width="5" stroke-dasharray="3 11" stroke-linecap="round"/>',
 # hình vẽ điểm
 fall(215,90,0.95),gate(100,165,1.1),
 lake(570,150,1.0),lantern(455,205,0.95),church(415,262,0.95),house(350,262,0.85,'#C96F4A'),hill(640,275,1.0),
 house(322,400,0.8),wheel(360,405,0.9),house(250,318,0.7,N),
 house(585,418,0.75),house(628,400,0.6,'#C96F4A'),house(700,492,0.75),house(740,470,0.6,'#C96F4A'),
 pine(480,330,0.9),pine(455,345,0.7),pine(300,480,0.9),pine(640,200,0.8),pine(270,545,0.8),
 cloud(480,55,0.8),cloud(690,60,1.1),
 # la bàn
 f'<g transform="translate(52 538)"><circle r="26" fill="#fff" stroke="{N}" stroke-width="2.5"/><path d="M0 -20 L7 0 L0 20 L-7 0 Z" fill="{N}"/><path d="M0 -20 L7 0 L-7 0 Z" fill="#E2574C"/><text y="-30" text-anchor="middle" font-family="Be Vietnam Pro" font-weight="700" font-size="14" fill="{N}">B</text></g>',
]
PINS=[(1,348,222,D1,'Chỗ ở',300,196,'end'),(2,340,355,D1,'Bản Cát Cát',306,440,'middle'),(3,418,160,D1,'Nhà thờ đá',400,134,'end'),(4,462,160,D1,'Chợ đêm',492,224,'start'),
 (5,250,270,D2,'Ga cáp treo',240,352,'middle'),(6,120,178,D2,'Fansipan 3.143 m',146,196,'start'),(7,215,28,D2,'Thác Bạc',245,40,'start'),(8,100,108,D2,'Ô Quy Hồ',18,70,'start'),
 (9,650,208,D3,'Hàm Rồng',676,226,'start'),(10,600,360,D3,'Lao Chải',626,372,'start'),(11,712,432,D3,'Tả Van',700,540,'middle'),(12,570,106,D3,'Hồ Sa Pa',598,116,'start')]
for n,x,y,c,t,lx,ly,a in PINS: m.append(pin(x,y,n,c))
for n,x,y,c,t,lx,ly,a in PINS: m.append(lab(lx,ly,t,a))
m.append(lab(772,352,'về Lào Cai →','end').replace('font-size="25"','font-size="20"'))
m.append(lab(395,500,'thung lũng Mường Hoa','middle').replace('font-size="25"','font-size="22"').replace(f'fill="{N}"','fill="#2F7FA3"'))
m.append('</g></svg>')
MAP=''.join(m)


NGAY=[('NGÀY 1','Lên núi, xuống bản',D1,'cat-cat-a.jpg',[(1,'Nhận phòng nhìn ra thung lũng'),(2,'Chiều xuống bản Cát Cát'),(3,'Nhà thờ đá lúc lên đèn'),(4,'Ăn đồ nướng ở chợ đêm')]),
 ('NGÀY 2','Nóc nhà Đông Dương',D2,'fansipan-a.jpg',[(5,'Đi cáp treo chuyến sớm'),(6,'Chạm mốc đỉnh Fansipan'),(7,'Ghé Thác Bạc'),(8,'Ngắm hoàng hôn Ô Quy Hồ')]),
 ('NGÀY 3','Ruộng bậc thang rồi về',D3,'lao-chai-a.jpg',[(9,'Săn mây ở Hàm Rồng'),(10,'Đi bộ qua Lao Chải'),(11,'Ăn trưa ở Tả Van'),(12,'Dạo hồ rồi lên xe về')])]
render('sapa',dict(hero='bia.jpg',to='3 NGÀY',vi='Khám phá Sa Pa',rb='BẢN ĐỒ · LỊCH TRÌNH · GÓC CHỤP · ẨM THỰC',map=MAP,hop='Sa Pa có gì',
 bon=f"<div>{ico_svg(house(0,14,0.8))}<br>Bản làng</div><div>{ico_svg(mtn(0,22,0.42,'#9CC3A5'))}<br>Đỉnh cao</div><div>{ico_svg(terrace(0,-18,0.5))}<br>Ruộng bậc thang</div><div>{ico_svg(lantern(0,2,0.8))}<br>Chợ đêm</div>",
 cg=f'<p><span class="vach" style="border-color:{D1}"></span>Ngày 1 · điểm 1–4</p><p><span class="vach" style="border-color:{D2}"></span>Ngày 2 · điểm 5–8</p><p><span class="vach" style="border-color:{D3}"></span>Ngày 3 · điểm 9–12</p><p style="font-size:15px;color:#5a6480">Từ Hà Nội: khoảng 5–6 giờ xe</p>',
 hop_img='mua.jpg',tay='Chậm lại một chút,<br>núi sẽ kể chuyện',cards=mk_cards(NGAY),
 pol=mk_pol([('o-quy-ho-a.jpg','Ô Quy Hồ',-4),('thi-tran-a.jpg','Nhà thờ đá',3),('ta-van-a.jpg','Tả Van',-2),('ho-sa-pa-a.jpg','Hồ Sa Pa',4)]),
 meo='<li>Mang áo ấm, đêm lạnh quanh năm</li><li>Giày bám tốt để đi bản</li><li>Lên Fansipan chuyến sớm</li><li>Hỏi giá trước khi gọi món</li>',
 ve='<p>Tour Sa Pa của Trip Xin Chào</p>',ma='SAPA10',qr='qr.png',chan='Trip Xin Chào · Lào Cai · Bản đồ vẽ minh hoạ, không dùng để dẫn đường · Ảnh sưu tầm'))
