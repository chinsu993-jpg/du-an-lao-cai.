from tpl import *
import json
META=json.load(open('tqmeta.json'))
def credit(fs):
    a=[]
    for f in fs:
        m=META[f.replace('.jpg','')]; t=f"{m['tg']} ({m['gp']})"
        if t not in a: a.append(t)
    return 'Ảnh: '+' · '.join(a)
def tien(n): return f'{n:,}'.replace(',','.')+' đ'
def ve(tour,a,b,ghi): return f'<p style="font-weight:700">{tour}</p><p style="font-size:16px">Từ <s>{tien(a)}</s> còn từ <b style="color:{Y}">{tien(round(a*0.9))}</b> một khách</p><p style="font-size:14px;opacity:.8">{ghi}</p>'
CSSX='<style>.ve{padding-right:60px!important} .ve .lon{font-size:62px!important;white-space:nowrap} .ve p{white-space:nowrap} .ve .ma{font-size:26px!important;margin-top:6px!important} .ngay li{font-size:16.5px!important}</style>'
# ================= HÀ KHẨU – MÔNG TỰ – KIẾN THỦY =================
m=[f'<path d="M0 0 H780 V120 Q600 90 400 120 Q200 150 0 110 Z" fill="#CFE6F2"/>',
 f'<path d="M430 580 Q520 470 640 500 Q720 520 780 480 V580 Z" fill="#EEF2C6"/>',
 mtn(700,150,1.0,'#A9CDB0',False),mtn(60,470,1.1,'#9CC3A5',False),mtn(180,520,0.9,'#A9CDB0',False),
 # sông biên giới
 f'<path d="M480 580 Q560 520 640 535 Q720 548 780 520" fill="none" stroke="#7FBBD6" stroke-width="16" stroke-linecap="round"/>',
 road('M640 500 Q600 420 520 400 Q440 380 450 320 Q455 270 380 250 Q300 235 290 190 Q280 160 230 165'),
 road('M230 165 Q160 180 120 250'),road('M230 165 Q300 110 465 118'),
 terrace(700,330,0.8),terrace(120,380,0.8),
 gate(640,490,1.2),lake(500,330,1.1),station(360,235,0.9),tower(232,170,1.05),temple(150,118,0.75),bridge(112,268,0.95),house(470,116,0.75),house(512,108,0.6,'#C96F4A'),house(438,100,0.55,N),
 pine(560,460,1),pine(420,470,0.9),pine(250,330,1),pine(205,345,0.8),pine(600,240,0.9),pine(560,220,0.9),pine(30,250,0.9),pine(700,300,0.9),pine(310,420,0.8),
 cloud(320,45,0.8),cloud(690,45,0.8),compass(52,538)]
P_HK=[(1,640,435,D1,'cầu Hồ Kiều',600,500,'end'),(2,500,285,D1,'Hồ Nam Hồ',530,300,'start'),(3,360,175,D1,'Ga Bích Sắc Trại',386,190,'start'),
 (4,232,100,D2,'Triều Dương Lâu',258,112,'start'),(5,150,62,D2,'Văn Miếu',124,62,'end'),(6,112,225,D3,'Cầu Song Long',100,312,'middle'),(7,472,58,D3,'Làng Đoàn Sơn',500,66,'start')]
for n,x,y,c,t,lx,ly,a in P_HK: m.append(pin(x,y,n,c))
for n,x,y,c,t,lx,ly,a in P_HK: m.append(lab(lx,ly,t,a))
m+=[city(560,372,'MÔNG TỰ'),city(180,225,'KIẾN THỦY'),city(672,470,'HÀ KHẨU'),lab(650,566,'Lào Cai, Việt Nam','middle').replace('font-size="25"','font-size="22"')]
HKF=['bich-sac-1.jpg','trieu-duong-0.jpg','doan-son-0.jpg','nam-ho-0.jpg','van-mieu-0.jpg','song-long-0.jpg','cua-khau-1.jpg','trieu-duong-2.jpg','nam-ho-2.jpg']
render('ha-khau',dict(hero='trieu-duong-2.jpg',to='HÀ KHẨU',to_size=120,vi='Mông Tự · Kiến Thủy',rb='BẢN ĐỒ · LỊCH TRÌNH · GÓC CHỤP · GIẤY TỜ',map=svgwrap(''.join(m))+CSSX,hop='Tuyến này có gì',
 bon=f"<div>{ico_svg(gate(0,12,0.85))}<br>Cửa khẩu</div><div>{ico_svg(station(0,12,0.7))}<br>Ga cổ trăm năm</div><div>{ico_svg(tower(0,16,0.75))}<br>Cổ thành</div><div>{ico_svg(bridge(0,10,0.6))}<br>Cầu đá</div>",
 cg='<p><b>Giấy tờ:</b>&nbsp;giấy thông hành hoặc hộ chiếu</p><p style="font-size:15px;color:#5a6480">Hỏi lại thủ tục trước ngày đi</p><p>Hà Khẩu → Mông Tự: 148 km</p><p>Hà Khẩu → Kiến Thủy: 227 km</p>',
 hop_img='nam-ho-2.jpg',tay='Qua một cây cầu,<br>sang một thế giới khác',
 cards=mk_cards([('NGÀY 1','Qua cầu, lên Mông Tự',D1,'bich-sac-1.jpg',[(1,'Làm thủ tục, đi bộ qua cầu'),(2,'Dạo hồ, ăn bún qua cầu'),(3,'Chụp ảnh ga vàng thời Pháp')]),
  ('NGÀY 2','Cổ thành Kiến Thủy',D2,'trieu-duong-0.jpg',[(4,'Lầu thành đỏ ba tầng mái'),(5,'Đi chậm trong Văn Miếu'),('★','Đậu phụ nướng vỉa hè')]),
  ('NGÀY 3','Cầu cổ, làng cổ rồi về',D3,'doan-son-0.jpg',[(6,'Cầu đá mười bảy nhịp'),(7,'Ngõ đá, nhà cổ Đoàn Sơn'),('★','Về cửa khẩu trước giờ đóng')])]),
 pol=mk_pol([('nam-ho-0.jpg','Nam Hồ',-4),('van-mieu-0.jpg','Văn Miếu',3),('song-long-0.jpg','Song Long',-2),('cua-khau-1.jpg','Cửa khẩu',4)]),
 meo='<li>Trung Quốc nhanh hơn một giờ</li><li>Đổi sẵn tiền mặt mệnh giá nhỏ</li><li>Tải ứng dụng dịch trước khi đi</li><li>Không chụp ảnh khu làm thủ tục</li>',
 ve=ve('Hà Khẩu – Mông Tự – Kiến Thủy',2400000,2990000,'Ghép đoàn đón tại Lào Cai'),ma='HAKHAU10',qr='qr-hk.png',
 chan='Trip Xin Chào · Lào Cai · Bản đồ vẽ minh hoạ, không dùng để dẫn đường · Thủ tục có thể đổi, hãy hỏi lại trước khi đi<br>'+credit(HKF)))
# ================= VÂN NAM =================
m=[f'<path d="M0 0 H780 V110 Q560 80 380 120 Q200 150 0 120 Z" fill="#CFE6F2"/>',
 f'<path d="M520 580 Q600 500 700 520 Q750 530 780 500 V580 Z" fill="#EEF2C6"/>',
 mtn(60,250,1.0,'#9CC3A5'),mtn(600,170,0.9,'#B7D7BC',False),mtn(700,200,1.0,'#A9CDB0',False),mtn(80,520,1.1,'#A9CDB0',False),mtn(250,540,0.9,'#B7D7BC',False),
 f'<path d="M560 580 Q640 540 700 552 Q750 560 780 540" fill="none" stroke="#7FBBD6" stroke-width="14" stroke-linecap="round"/>',
 road('M690 520 Q640 470 560 450 Q500 435 470 390',N),road('M470 390 Q400 350 340 345 Q300 342 280 310',N),road('M280 310 Q250 260 235 215',N),road('M235 215 Q200 150 160 110'),
 # hồ Nhĩ Hải, Điền Trì
 f'<path d="M318 250 Q340 235 352 262 Q362 300 344 322 Q326 318 322 290 Z" fill="#9CD3EA" stroke="{N}" stroke-width="2.5"/>',
 f'<path d="M410 440 Q440 425 460 450 Q470 480 440 492 Q412 486 410 440 Z" fill="#9CD3EA" stroke="{N}" stroke-width="2.5"/>',
 stones(655,415,1.0),lake(420,372,0.7),mtn(545,300,0.75,'#9CC3A5'),
 tower(262,340,0.8),pagoda(215,318,0.9),house(380,285,0.6,'#C96F4A'),
 house(205,225,0.7),house(238,238,0.55,'#C96F4A'),mtn(120,225,0.8,'#8FB89A'),lake(290,180,0.7),
 temple(140,100,0.8),meadow(250,82,1.0),
 gate(700,512,1.0),
 pine(520,520,1),pine(360,470,0.9),pine(330,440,0.7),pine(160,400,1),pine(120,420,0.8),pine(430,230,0.9),pine(40,330,0.9),pine(480,150,0.9),pine(380,170,0.8),
 cloud(330,50,0.9),cloud(560,60,1.0),cloud(40,60,0.7),compass(52,538)]
P_VN=[(1,655,352,D1),(2,420,335,D1),(3,438,418,D1),(4,545,225,D1),(5,262,285,D2),(6,205,262,D2),(7,385,240,D2),(8,196,170,D3),(9,112,150,D3),(10,300,138,D3),(11,128,42,R),(12,262,40,R)]
for n,x,y,c in P_VN: m.append(pin(x,y,n,'#7A4FA3' if n>10 else c))
m+=[city(478,398,'CÔN MINH'),city(250,372,'ĐẠI LÝ','end'),city(120,262,'LỆ GIANG','end') ,city(300,88,'SHANGRI-LA'),city(590,545,'HÀ KHẨU','end'),lab(720,574,'Lào Cai','middle').replace('font-size="25"','font-size="22"')]
TIM='#7A4FA3'
VNF=['thach-lam-0.jpg','tam-thap-1.jpg','pho-co-2.jpg','tung-tan-4.jpg','kieu-tu-0.jpg','song-lang-1.jpg','lam-nguyet-4.jpg','nap-pa-2.jpg','hac-long-0.jpg','hac-long-2.jpg']
CSS4='<style>.ve{padding-right:60px!important} .vi{font-size:70px!important;margin-top:4px!important} .ve .lon{font-size:62px!important;white-space:nowrap} .ve p{white-space:nowrap} .ngay{padding:12px 11px 12px!important} .cd{font-size:19px!important} .nt{font-size:14px!important;padding:5px 9px!important} .ngay img{height:150px!important} .ngay li{font-size:15.5px!important;gap:8px!important} .so{width:25px!important;height:25px!important;font-size:13px!important} .hang{gap:16px} .ve .ma{font-size:26px!important;margin-top:6px!important}</style>'
render('van-nam',dict(hero='hac-long-0.jpg',to='VÂN NAM',to_size=128,vi='Bốn thành phố, một hành trình',rb='BẢN ĐỒ · ĐIỂM ĐẾN · GÓC CHỤP · MẸO NHỎ',map=svgwrap(''.join(m))+CSS4,hop='Vân Nam có gì',
 bon=f"<div>{ico_svg(mtn(0,22,0.42,'#9CC3A5'))}<br>Núi tuyết</div><div>{ico_svg(tower(0,16,0.75))}<br>Cổ thành</div><div>{ico_svg(lake(0,2,0.9))}<br>Hồ cao nguyên</div><div>{ico_svg(stones(0,18,0.85))}<br>Rừng đá</div>",
 cg='<p><b>Giấy tờ:</b>&nbsp;hộ chiếu và thị thực đoàn</p><p style="font-size:15px;color:#5a6480">Hỏi lại thủ tục trước ngày đi</p><p>Hà Khẩu → Côn Minh: 409 km</p><p>Hà Khẩu → Shangri-La: 1.060 km</p>',
 hop_img='hac-long-2.jpg',tay='Càng lên cao,<br>trời càng xanh',
 cards=mk_cards([('1','Côn Minh',D1,'thach-lam-0.jpg',[(1,'Rừng đá Thạch Lâm'),(2,'Hồ Thúy Hồ'),(3,'Hồ Điền Trì'),(4,'Núi tuyết Kiệu Tử')]),
  ('2','Đại Lý',D2,'tam-thap-1.jpg',[(5,'Cổ thành Đại Lý'),(6,'Ba tháp Sùng Thánh'),(7,'Làng Song Lang'),('★','Đạp xe ven Nhĩ Hải')]),
  ('3','Lệ Giang',D3,'pho-co-2.jpg',[(8,'Phố cổ Lệ Giang'),(9,'Núi tuyết Ngọc Long'),(10,'Hồ Hắc Long Đàm'),('★','Thung lũng Lam Nguyệt')]),
  ('4','Shangri-La',TIM,'tung-tan-4.jpg',[(11,'Tu viện Tùng Tán Lâm'),(12,'Thảo nguyên Nạp Pa'),('★','Cổ trấn Độc Khắc Tông'),('★','Đi chậm vì độ cao')])]),
 pol=mk_pol([('kieu-tu-0.jpg','Kiệu Tử',-4),('song-lang-1.jpg','Song Lang',3),('lam-nguyet-4.jpg','Lam Nguyệt',-2),('nap-pa-2.jpg','Nạp Pa',4)]),
 meo='<li>Trên 3.000 m: đi chậm, uống đủ nước</li><li>Nắng gắt dù trời mát</li><li>Hỏi tour có ghé mua sắm không</li><li>Tránh tuần 1–7 tháng 10</li>',
 ve=ve('Côn Minh – Kiệu Tử, 4 ngày 3 đêm',6590000,6990000,'Đón tại Lào Cai, khởi hành Thứ Năm'),ma='VANNAM10',qr='qr-vn.png',
 chan='Trip Xin Chào · Lào Cai · Bản đồ vẽ minh hoạ, không dùng để dẫn đường · Thủ tục có thể đổi, hãy hỏi lại trước khi đi<br>'+credit(VNF)))
