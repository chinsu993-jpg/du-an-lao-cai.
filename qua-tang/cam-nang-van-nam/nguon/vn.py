exec(open('lib.py').read())
import json,math
T2=json.load(open('tq2.json'));D={d['id']:d for d in T2['tqDiem']}
BOOK='CẨM NANG VÂN NAM'
def t(n): return 'tq-'+n
L0,A0,KY,KX=99.3,28.05,175,215
def P(lon,lat): return ((lon-L0)*KX+160,(A0-lat)*KY+20)
def path(pts): return 'M'+' L'.join('%.1f,%.1f'%P(a,b) for a,b in pts)
# ---------- 1 BIA
p1=f'''<section class="pg" style="background:{N}">
<img class="bg" src="{im(t('hac-long-0'))}"><div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(19,37,77,.8) 0,rgba(19,37,77,.2) 40%,rgba(19,37,77,0) 60%,rgba(19,37,77,.85) 100%)"></div>
{plane('M1150,90 C1260,30 1400,60 1500,150',px=1508,py=156,rot=115)}
<div class="abs kick" style="left:110px;top:48px;color:#fff">QUÀ TẶNG TỪ TRIP XIN CHÀO &nbsp;·&nbsp; CẨM NANG CHỌN HÀNH TRÌNH</div>
<div class="abs" style="left:96px;top:190px;font-family:Anton;font-size:360px;line-height:1;color:#fff;letter-spacing:10px;text-shadow:0 10px 40px rgba(0,0,0,.35)">VÂN NAM</div>
<div class="abs script" style="left:360px;top:560px;font-size:120px;color:{Y};transform:rotate(-5deg);text-shadow:0 4px 18px rgba(0,0,0,.5)">miền mây phía nam</div>
{stamp('TRIP XIN CHÀO','LÀO CAI · VÂN NAM',230,'#fff',12,'position:absolute;right:110px;top:70px;opacity:.92')}
<div class="abs" style="left:110px;bottom:84px;display:flex;gap:18px">
{''.join(f'<div class="chip"><b>{a}</b><span>{b}</span></div>' for a,b in [('04','Thành phố'),('12','Điểm phải đến'),('06','Góc check-in'),('12','Tháng thời tiết'),('−10%','Voucher tặng kèm')])}
</div>
{rp(t('lam-nguyet-4'),'position:absolute;right:110px;bottom:250px;width:330px;height:230px',5)}{rp(t('tam-thap-2'),'position:absolute;right:410px;bottom:220px;width:240px;height:280px',-6)}
<div class="band"></div></section>'''

# ---------- 2 BAN DO
reg=''
cols={'con-minh':'#E8C9AA','dai-ly':'#CFDDB3','le-giang':'#E3CFA0','shangri-la':'#D6DCE8','ha-khau':'#EAD2B9'}
for k,c in cols.items():
    for poly in T2['tqVung'][k]['ranh']:
        d=path(poly[0])+' Z'
        reg+=f'<path d="{d}" fill="{c}" stroke="#fff" stroke-width="8" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="#B9A57A" stroke-width="1.5" stroke-dasharray="6 5"/>'
ln=''
for n in T2['tqNoi']:
    if (n['tu'],n['den']) in [('ha-khau','con-minh'),('kien-thuy','con-minh'),('con-minh','dai-ly'),('dai-ly','le-giang'),('le-giang','shangri-la')]:
        if n['tu']=='kien-thuy': continue
        d=path(n['g'])
        ln+=f'<path d="{d}" fill="none" stroke="#fff" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{Y}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{R}" stroke-width="3" stroke-dasharray="2 12" stroke-linecap="round"/>'
er=[(100.10,26.05),(100.13,25.90),(100.18,25.78),(100.23,25.62)]  # Nhi Hai approx
ln=f'<path d="{path(er)}" fill="none" stroke="#9CCBDD" stroke-width="16" stroke-linecap="round"/>'+ln
dc=[(102.66,25.0),(102.68,24.90),(102.72,24.80)]
ln+=f'<path d="{path(dc)}" fill="none" stroke="#9CCBDD" stroke-width="12" stroke-linecap="round"/>'
def med(img,lon,lat,s=140,dx=0,dy=0):
    x,y=P(lon,lat);return f'<div class="abs med" style="left:{x-s/2+dx:.0f}px;top:{y-s/2+dy:.0f}px;width:{s}px;height:{s}px"><img src="{im(t(img))}"></div>'
CT=[('con-minh','CÔN MINH','昆明',102.71,25.04,'thuy-ho-3',(120,-110),'409 km · tàu cao tốc ~3,5–4 giờ',(-60,70)),
('dai-ly','ĐẠI LÝ','大理',100.16,25.70,'tam-thap-2',(-130,40),'~2 giờ tàu từ Côn Minh',(-300,120)),
('le-giang','LỆ GIANG','丽江',100.23,26.87,'hac-long-2',(120,20),'~1,5 giờ tàu từ Đại Lý',(200,-10)),
('shangri-la','SHANGRI-LA','香格里拉',99.71,27.83,'tung-tan-4',(120,40),'~3 giờ ô tô từ Lệ Giang',(210,-40)),
('ha-khau','HÀ KHẨU','河口',103.96,22.51,'cua-khau-1',(-140,-80),'đi bộ qua cầu từ Lào Cai',(-440,-60))]
meds='';cl=''
for k,a,h,lo,la,img,(mx,my),sub,(lx,ly) in CT:
    x,y=P(lo,la);meds+=med(img,lo,la,150,mx,my)+f'<div class="abs dot" style="left:{x-11:.0f}px;top:{y-11:.0f}px"></div>'
    cl+=f'<div class="abs cityb" style="left:{x+lx:.0f}px;top:{y+ly:.0f}px"><b>{a}<span>{h}</span></b><i>{sub}</i></div>'
xl,yl=P(103.97,22.49)
MAP=f'''<svg class="abs" style="left:0;top:0" width="1320" height="1080"><defs><pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.6" fill="#D8C9A2"/></pattern></defs>
<rect width="1320" height="1080" fill="url(#dots)"/>{reg}{ln}</svg>{meds}{cl}
<div class="abs mlab" style="left:{xl-90:.0f}px;top:{yl+14:.0f}px;color:{N};font-weight:700;font-style:normal">LÀO CAI · VIỆT NAM ↓</div>
<div class="abs mlab" style="left:{P(100.3,25.82)[0]:.0f}px;top:{P(100.3,25.82)[1]:.0f}px;color:#4E90A8">hồ Nhĩ Hải</div>
<div class="abs mlab" style="left:{P(102.76,24.86)[0]:.0f}px;top:{P(102.76,24.86)[1]:.0f}px;color:#4E90A8">hồ Điền Trì</div>'''
GR=[('Côn Minh',['1 Rừng đá Thạch Lâm','2 Hồ Thúy Hồ','3 Hồ Điền Trì','4 Núi tuyết Kiệu Tử']),('Đại Lý',['5 Cổ thành Đại Lý','6 Ba tháp Sùng Thánh','7 Song Lang, hồ Nhĩ Hải']),('Lệ Giang',['8 Phố cổ Lệ Giang','9 Lam Nguyệt Cốc','10 Hắc Long Đàm']),('Shangri-La',['11 Tu viện Tùng Tán Lâm','12 Thảo nguyên Nạp Pa'])]
gr=''.join(f'<div class="grp"><h4>{a}</h4>{"".join(f"<span>☐ {x}</span>" for x in it)}</div>' for a,it in GR)
p2=f'''<section class="pg">{MAP}
<div class="abs" style="right:0;top:0;width:560px;height:1080px;background:{N};color:#fff;padding:54px 50px 0 54px">
<div class="kick" style="color:{Y}">TỪ CỬA KHẨU LÀO CAI</div>
<div style="font-family:Anton;font-size:100px;line-height:1.05;letter-spacing:3px;margin-top:26px">BẢN ĐỒ</div>
<div class="script" style="font-size:60px;color:{Y};margin-top:-14px">12 điểm phải đến</div>
<div class="grps">{gr}</div>
<div style="font-size:16px;opacity:.7;margin-top:12px">Đường đi và ranh giới theo dữ liệu OpenStreetMap, đã đơn giản hoá. Thời gian đi là ước tính, không dùng để dẫn đường.</div></div>
<div class="band"></div></section>'''

# ---------- 3 CHON HANH TRINH
GOI=[('Côn Minh – Núi tuyết Kiệu Tử','4 ngày 3 đêm','6.990.000 – 7.390.000đ','Muốn thấy núi tuyết gần Côn Minh, không đi xa.',True),
('Đại Lý – Côn Minh','4 ngày 4 đêm','6.850.000 – 7.250.000đ','Lần đầu đi Vân Nam, muốn đi tàu cao tốc.',True),
('Đại Lý – Lệ Giang – Côn Minh','5 ngày 5 đêm','10.900.000đ','Muốn thấy núi tuyết Ngọc Long, đẹp nhất tháng 11–2.',True),
('Đại Lý – Lệ Giang – Shangri-La','6 ngày 6 đêm','12.990.000đ','Đủ sức lên cao trên 3.000 m, thích văn hoá Tạng.',True)]
gc=''.join(f'''<div class="goi{' hot' if i==0 else ''}">{'<div class="gtag">GIÁ ĐÃ XÁC NHẬN</div>' if h else '<div class="gtag mk">GIÁ THỊ TRƯỜNG</div>'}<h3>{a}</h3><div class="gday">{b}</div><div class="gp">{c}</div><p>{d}</p></div>''' for i,(a,b,c,d,h) in enumerate(GOI))
p3=f'''<section class="pg">
<div class="abs" style="left:100px;top:64px">{tag('CHỌN TRƯỚC KHI HỎI GIÁ')}<h1 class="h1" style="margin-top:12px;font-size:92px">Đi bao nhiêu ngày thì đủ?</h1></div>
<div class="abs goigrid" style="left:100px;top:290px;width:1720px">{gc}</div>
<div class="abs" style="left:100px;top:760px;width:1720px;display:flex;gap:40px">
<div class="gt" style="border-color:{N};flex:1.3"><div class="gth" style="background:{N}">CẦN HỘ CHIẾU</div><ul>
<li><b>Hộ chiếu</b>Còn hạn từ 6 tháng, ảnh giống gương mặt hiện tại.</li>
<li><b>Thị thực</b>Công ty lữ hành xin thị thực đoàn. Vào và ra cùng đoàn, không tách đoàn.</li></ul></div>
<div class="gt" style="border-color:{G}"><div class="gth" style="background:{G}">CHƯA CÓ HỘ CHIẾU?</div><ul>
<li style="display:block">Bắt đầu bằng tuyến Hà Khẩu – Kiến Thủy, đi bằng giấy thông hành. Xem cẩm nang Hà Khẩu.</li></ul></div></div>
<div class="abs" style="left:100px;top:1030px;font-size:15px;color:#6b7280">Giá đối tác xác nhận ngày 13/12/2026, mỗi khách, đón tại Lào Cai. Tour 4 ngày đón Hà Nội thêm 400.000đ.</div>
<div class="band"></div></section>'''

# ---------- 4 CON MINH THANH PHO
p4=f'''<section class="pg" style="background:{C}">
<img class="abs" src="{im(t('thuy-ho-1'))}" style="right:0;top:0;width:1180px;height:1080px;object-fit:cover;clip-path:polygon(26% 0,100% 0,100% 100%,0 100%)">
<div class="abs" style="left:560px;top:0;width:150px;height:1080px;background:{Y};clip-path:polygon(88% 0,100% 0,12% 100%,0 100%);opacity:.9"></div>
<div class="abs" style="left:100px;top:80px;width:640px">{tag('ĐIỂM 2 · 3',G)}<h1 class="h1" style="margin-top:14px">Côn Minh</h1><div class="script" style="font-size:58px;color:{R};white-space:nowrap">thành phố mùa xuân</div></div>
<div class="abs col" style="left:100px;top:450px;width:480px">
<div><b>~1.900 m</b><span>độ cao. Mát quanh năm, nắng gắt giữa trưa.</span></div><div><b>Thúy Hồ</b><span>hồ giữa trung tâm, đình mái cong treo đèn lồng.</span></div><div><b>Điền Trì</b><span>hồ lớn nhất Vân Nam, đê Hải Canh cách trung tâm ~15 km.</span></div><div><b>T11 – T3</b><span>mùa chim mòng biển bay về cả hai hồ.</span></div></div>
{dia(t('dien-tri-1'),'left:690px;top:600px;width:280px;height:280px')}{dia(t('dien-tri-4'),'left:880px;top:770px;width:210px;height:210px')}
<div class="abs" style="right:90px;top:90px;width:380px">{note('Góc chụp',['Đình mái cong với dãy đèn lồng','Trên đê, chim bay ngang tầm mắt','Hoàng hôn nhìn sang núi Tây Sơn'],rot=-3)}</div>
{foot(4)}</section>'''

# ---------- 5 THACH LAM + KIEU TU
p5=f'''<section class="pg">
<img class="abs" src="{im(t('thach-lam-0'))}" style="left:0;top:0;width:1060px;height:1080px;object-fit:cover;clip-path:polygon(0 0,100% 0,84% 100%,0 100%)">
<div class="abs" style="left:60px;top:60px">{tag('ĐIỂM 1',R)}</div>
<div class="abs" style="left:1050px;top:70px;width:800px">
<div class="kick" style="color:{G}">QUANH CÔN MINH</div>
<h1 class="h1" style="font-size:80px;margin-top:22px">Rừng đá Thạch Lâm<br><span style="font-size:62px">&amp; núi tuyết Kiệu Tử</span></h1>
<div class="script" style="font-size:54px;color:{R}">đá dựng đứng và tuyết đầu mùa</div></div>
<div class="abs" style="left:1010px;top:440px;display:flex;gap:16px;align-items:flex-start">
{rp(t('thach-lam-2'),'width:260px;height:300px',-3,cap(1,'Cổng đá','trên bãi cỏ'))}{rp(t('kieu-tu-1'),'width:250px;height:300px',3,cap(4,'Kiệu Tử','tuyết T12–T3'))}</div>
<div class="abs" style="left:1590px;top:440px;width:290px">{note('Lưu ý',['Thạch Lâm rộng: đi cùng đoàn','Kiệu Tử 4.000 m: đi chậm','Tuyết tuỳ từng tuần'],rot=3)}</div>
<div class="abs row3" style="left:1020px;top:870px;width:840px">
<div><b>~90 km</b><span>Thạch Lâm cách trung tâm.</span></div>
<div><b>Trọn ngày</b><span>đi và về Thạch Lâm.</span></div>
<div><b>~167 km</b><span>Kiệu Tử, dành riêng một ngày.</span></div>
<div><b>Giày bám</b><span>đường trơn khi có băng.</span></div></div>
{foot(5)}</section>'''

# ---------- 6 DAI LY
p6=f'''<section class="pg">
<div class="abs" style="left:0;bottom:0;width:1920px;height:520px;background:{N};clip-path:polygon(0 38%,18% 20%,36% 34%,55% 12%,74% 30%,100% 8%,100% 100%,0 100%)"></div>
<div class="abs" style="left:100px;top:76px">{tag('ĐIỂM 5 · 6 · 7')}<h1 class="h1" style="margin-top:12px;font-size:110px">Đại Lý</h1><div class="script" style="font-size:58px;color:{R}">núi Thương Sơn, hồ Nhĩ Hải</div></div>
<div class="abs facts" style="left:760px;top:96px">
<div><b>~2 giờ</b><span>tàu cao tốc từ Côn Minh</span></div><div><b>3,3 km</b><span>ba ngọn tháp cách cổ thành</span></div><div><b>~52 km</b><span>tới Song Lang, vòng qua đầu hồ</span></div></div>
{rp(t('co-thanh-2'),'position:absolute;left:100px;top:440px;width:520px;height:400px',-3,cap(5,'Cổ thành','Lầu cổng lên đèn buổi tối'))}
{rp(t('tam-thap-2'),'position:absolute;left:660px;top:470px;width:440px;height:330px',3,cap(6,'Ba tháp Sùng Thánh','Bóng tháp soi hồ, sáng sớm'))}
{rp(t('song-lang-3'),'position:absolute;left:1140px;top:420px;width:400px;height:460px',-2,cap(7,'Song Lang','Đảo nhỏ có đình giữa hồ'))}
{rp(t('song-lang-0'),'position:absolute;left:1580px;top:470px;width:260px;height:360px',5,cap('★','Quán view hồ','Ngồi sân thượng'))}
<div class="abs tip" style="left:660px;top:830px;width:460px;font-size:21px">Đi ven hồ bằng xe điện hoặc xe đạp là cung đẹp nhất Đại Lý.</div>
{foot(6,True)}</section>'''

# ---------- 7 LE GIANG
p7=f'''<section class="pg" style="background:{N}">
<img class="bg" src="{im(t('lam-nguyet-1'))}"><div class="abs" style="inset:0;background:linear-gradient(90deg,rgba(19,37,77,.8) 0,rgba(19,37,77,.3) 45%,rgba(19,37,77,0) 70%)"></div>
<div class="abs" style="left:100px;top:84px;color:#fff">{tag('ĐIỂM 8 · 9 · 10',R)}<div style="font-family:Anton;font-size:170px;line-height:1.1;letter-spacing:4px;margin-top:24px">LỆ GIANG</div><div class="script" style="font-size:86px;color:{Y};margin-top:-16px">phố cổ dưới núi tuyết</div></div>
{rp(t('pho-co-1'),'position:absolute;left:100px;top:560px;width:400px;height:300px',-3,cap(8,'Phố cổ','Guồng nước lớn đầu phố'))}{rp(t('hac-long-2'),'position:absolute;left:540px;top:600px;width:420px;height:300px',3,cap(10,'Hắc Long Đàm','Cầu vòm và núi tuyết'))}
<div class="abs frame" style="right:90px;top:150px;width:640px">
<h3>Trước khi đi</h3>
<div class="fr"><b>~2.400 m</b><span>độ cao phố cổ. Ngày đầu đi chậm, uống đủ nước.</span></div>
<div class="fr"><b>Lam Nguyệt Cốc</b><span>cách phố cổ ~37 km, nước xanh ngọc dưới chân Ngọc Long.</span></div>
<div class="fr"><b>Cáp treo</b><span>giới hạn lượt, có thể đóng khi gió lớn. Đi sớm, hỏi chính sách đổi trả.</span></div>
<div class="fr"><b>Núi tuyết</b><span>chỉ thấy khi trời quang, buổi sáng cơ hội cao hơn.</span></div>
<div class="fr"><b>Vali kéo</b><span>đường lát đá rất khó đi. Xe không vào được phố cổ.</span></div></div>
{foot(7,True)}</section>'''

# ---------- 8 SHANGRI-LA
p8=f'''<section class="pg" style="background:{C}">
<img class="abs" src="{im(t('tung-tan-1'))}" style="left:0;top:0;width:1060px;height:1080px;object-fit:cover;clip-path:polygon(0 0,100% 0,84% 100%,0 100%)">
<div class="abs" style="left:60px;top:60px">{tag('ĐIỂM 11 · 12',R)}</div>
<div class="abs" style="left:1050px;top:70px;width:800px">
<div class="kick" style="color:{G}">CAO NGUYÊN TẠNG</div>
<h1 class="h1" style="font-size:110px;margin-top:22px">Shangri-La</h1>
<div class="script" style="font-size:58px;color:{R}">tu viện vàng, thảo nguyên rộng</div></div>
<div class="abs" style="left:1020px;top:430px;display:flex;gap:18px;align-items:flex-start">
{rp(t('tung-tan-4'),'width:300px;height:300px',-3,cap(11,'Tùng Tán Lâm','Toàn cảnh từ bên kia hồ'))}{rp(t('nap-pa-0'),'width:250px;height:300px',3,cap(12,'Nạp Pa Hải','Bò yak bên hồ'))}</div>
<div class="abs" style="left:1590px;top:400px;width:300px">{note('Ứng xử',['Không chụp trong điện thờ','Đi theo chiều kim đồng hồ','Hỏi giá trước khi cưỡi ngựa'],rot=3)}</div>
<div class="abs row3" style="left:1020px;top:820px;width:840px">
<div><b>~3.300 m</b><span>độ cao. Đi thật chậm.</span></div>
<div><b>8 km</b><span>tu viện cách cổ trấn.</span></div>
<div><b>T9 – T10</b><span>thảo nguyên ngả đỏ.</span></div>
<div><b>Gió lớn</b><span>áo khoác, kính râm.</span></div></div>
{foot(8)}</section>'''

# ---------- 11 MUA
M=[('T1','Lạnh, khô, trời trong','Mòng biển ở Côn Minh, núi Ngọc Long rõ',0),('T2','Tết Nguyên đán','Rất đông, giá cao. Tránh nếu được',0),('T3','Xuân về','Anh đào Côn Minh, cuối mùa tuyết',1),('T4','Hoa nở','Đỗ quyên trên núi Kiệu Tử',0),('T5','Đầu hè','Ít khách, trời ấm',0),('T6','Mưa bắt đầu','Mùa nấm rừng',0),
('T7','Mưa nhiều','Nấm rừng, hoa cỏ Shangri-La',0),('T8','Mưa','Thảo nguyên xanh mướt',0),('T9','Thu vàng','Shangri-La ngả vàng, cỏ đỏ Nạp Pa',1),('T10','Tuần lễ vàng','1–7/10 rất đông, cửa khẩu chờ lâu',0),('T11','Trời trong','Mòng biển bay về Côn Minh',1),('T12','Lạnh','Tuyết Kiệu Tử, núi tuyết rõ nhất',1)]
mc=''.join(f'<div class="mo{" star" if s else ""}"><b>{a}</b>{"<em>★ NÊN ĐI</em>" if s else ""}<h4>{h}</h4><span>{d}</span></div>' for a,h,d,s in M)
p11=f'''<section class="pg">
<div class="abs" style="left:100px;top:64px"><div class="kick" style="color:{G}">CHỌN THÁNG ĐI</div><h1 class="h1" style="font-size:96px">Vân Nam <span class="script" style="font-size:100px;color:{R}">12 tháng</span></h1></div>
<div class="abs mos" style="left:100px;top:280px;width:1720px">{mc}</div>
<div class="abs tip" style="left:100px;top:930px;font-size:20px;transform:none">Mùa và hoa thay đổi theo từng năm. Hỏi Trip Xin Chào tình hình thực tế trước khi chốt ngày.</div>
{foot(11)}</section>'''

# ---------- 12 DO CAO
H=[('Hà Khẩu',100),('Côn Minh',1900),('Đại Lý',2000),('Lệ Giang',2400),('Shangri-La',3300),('Kiệu Tử, khu đỉnh',4200),('Cáp treo Ngọc Long',4500)]
bars=''.join(f'<div class="hb"><span class="hv">{h:,} m</span><div class="hbar" style="height:{h/4500*430:.0f}px"></div><b>{n}</b></div>'.replace(',', '.') for n,h in H)
p12=f'''<section class="pg" style="background:{N}">
<div class="abs" style="left:100px;top:64px;color:#fff"><div class="kick" style="color:{Y}">ĐỌC KỸ NẾU ĐI LỆ GIANG, SHANGRI-LA</div><div style="font-family:Anton;font-size:120px;letter-spacing:3px;line-height:1.1">ĐỘ CAO &amp; SỨC KHOẺ</div></div>
<div class="abs hbs" style="left:100px;top:330px;width:1000px;height:600px">{bars}</div>
<div class="abs" style="left:1180px;top:270px;width:660px">{note('Say độ cao',['Dấu hiệu: đau đầu, khó thở, buồn nôn, khó ngủ','Đi chậm, uống đủ nước, ngày đầu nghỉ sớm','Không uống rượu bia ở nơi cao','Bình oxy nhỏ bán sẵn ở Lệ Giang, Shangri-La','Khó chịu nặng: báo trưởng đoàn, xuống thấp'],rot=2)}</div>
<div class="abs tip" style="left:1180px;top:800px;width:660px;font-size:21px">Người có bệnh tim, huyết áp, phụ nữ mang thai và trẻ nhỏ: hỏi bác sĩ trước khi chọn tuyến lên cao.</div>
<div class="abs" style="left:100px;top:960px;font-size:16px;color:#fff;opacity:.6">Độ cao làm tròn, để tham khảo.</div>
{foot(12,True)}</section>'''

# ---------- 13 AN GI
FOOD=[('过桥米线','Bún qua cầu','khắp Vân Nam','Thả thịt sống, rau, trứng cút vào bát nước dùng thật nóng.'),
('野生菌火锅','Lẩu nấm rừng','mùa T6–T9','Chỉ ăn ở quán uy tín, nấu chín kỹ theo hướng dẫn của quán.'),
('乳扇','Nhũ phiến','Đại Lý','Phô mai sữa dát mỏng của người Bạch, nướng giòn, phết mứt hoa hồng.'),
('丽江粑粑','Bánh Baba','Lệ Giang','Bánh bột mì nướng nhiều lớp, ngọt hoặc mặn, ăn nóng.'),
('鲜花饼','Bánh hoa hồng','mua làm quà','Bánh nướng nhân cánh hoa hồng, để được vài ngày.'),
('酥油茶','Trà bơ','Shangri-La','Trà nấu với bơ sữa yak và muối, uống ấm người trên cao.')]
fd=''.join(f'<div class="fd"><div class="fdh">{h}</div><b>{a}</b><i>{w}</i><span>{d}</span></div>' for h,a,w,d in FOOD)
p13=f'''<section class="pg" style="background:{C}">
<div class="abs" style="left:100px;top:64px"><div class="kick" style="color:{R}">ĂN GÌ DỌC ĐƯỜNG</div><h1 class="h1" style="font-size:96px">6 món nên thử <span class="script" style="font-size:96px;color:{G}">ở Vân Nam</span></h1></div>
<div class="abs fds" style="left:100px;top:270px;width:1720px">{fd}</div>
<div class="abs tip" style="left:100px;top:935px;font-size:20px;transform:none">Mẹo: chụp màn hình chữ Hán của món, đưa cho người bán là xong.</div>
{foot(13)}</section>'''

_g=dict(globals());exec(open('shared_tq.py').read(),_g)
pTQ=_g['p12'];pHL=_g['p13'].replace(t('doan-son-0'),t('song-lang-4')).replace("'Áo khoác: ngày đêm chênh nhiều'","'Áo ấm dày nếu lên núi tuyết'");CSSH=_g['CSSH']

# ---------- 16 BAO GIA
def vnd(n): return f'{n:,}'.replace(',','.')+'đ'
p16=f'''<section class="pg" style="background:{C}">
<img class="abs" src="{im(t('hac-long-3'))}" style="left:0;top:0;width:900px;height:1080px;object-fit:cover">
<div class="abs" style="left:0;top:0;width:900px;height:1080px;background:linear-gradient(0deg,rgba(19,37,77,.85),rgba(19,37,77,0) 60%)"></div>
<div class="abs" style="left:70px;bottom:130px;width:760px;color:#fff"><div class="script" style="font-size:92px;color:{Y};line-height:1">Đi Vân Nam cùng ai?</div><p style="font-size:29px;line-height:1.45;margin-top:14px">Trip Xin Chào ở ngay Lào Cai, cùng đối tác lo hộ chiếu, thị thực đoàn, tàu, phòng và người dẫn đường.</p></div>
<div class="abs" style="left:980px;top:66px;width:860px">
<div class="kick" style="color:{G}">BÁO GIÁ TOUR ĐÃ XÁC NHẬN</div>
<table class="gia"><tr><th></th><th>Giá niêm yết</th><th>Với mã VANNAM10</th></tr>
<tr><td>Đại Lý – Côn Minh<br><small>4 ngày 4 đêm</small></td><td class="old">{vnd(6850000)}</td><td>{vnd(6165000)}</td></tr><tr><td>Côn Minh – Kiệu Tử<br><small>4 ngày 3 đêm</small></td><td class="old">{vnd(6990000)}</td><td>{vnd(6291000)}</td></tr><tr><td>Đại Lý – Lệ Giang<br><small>5 ngày 5 đêm</small></td><td class="old">{vnd(10900000)}</td><td>{vnd(9810000)}</td></tr><tr><td>Đại Lý – Shangri-La<br><small>6 ngày 6 đêm</small></td><td class="old">{vnd(12990000)}</td><td>{vnd(11691000)}</td></tr></table>
<p style="font-size:19px;color:#5b6478;margin-top:10px">Mỗi khách, đón Lào Cai (tour 4 ngày đón Hà Nội +400.000đ). Xác nhận 13/12/2026.</p>
<div class="ve"><div class="vl"><span>VOUCHER TẶNG BẠN</span><b>GIẢM 10%</b><i>mọi tour Vân Nam</i><div class="code">Mã: <u>VANNAM10</u></div></div><div class="vr"><img src="i/qr.png"><span>Quét để nhận<br>báo giá</span></div></div>
<div style="font-size:25px;line-height:1.5;margin-top:30px"><b style="font-size:34px;font-family:'Playfair Display'">tripxinchao.com</b><br>Gửi mã <b>VANNAM10</b> khi đặt, trừ thẳng 10% trên giá niêm yết.</div>
</div>
{stamp('TRIP XIN CHÀO','ƯU ĐÃI BẠN ĐỌC',200,'#fff',-12,'position:absolute;left:60px;top:50px;opacity:.95')}
<div class="foot" style="left:980px"><span>TRIP XIN CHÀO · {BOOK}</span><span>16 / 12</span></div><div class="band"></div></section>'''
p17=f'''<section class="pg">
<img class="abs" src="{im(t('lam-nguyet-4'))}" style="left:0;bottom:0;width:1920px;height:640px;object-fit:cover;clip-path:polygon(0 30%,10% 22%,22% 30%,34% 14%,48% 26%,60% 10%,74% 24%,88% 8%,100% 20%,100% 100%,0 100%)">
{plane('M200,330 C520,200 760,400 1040,300 S1500,180 1700,260',col=N,px=1706,py=262,rot=75)}
<div class="abs" style="left:0;top:70px;width:1920px;text-align:center">{stamp('TRIP XIN CHÀO','LÀO CAI · VÂN NAM',150,R,0,'margin:0 auto;display:block')}
<div class="script" style="font-size:180px;color:{N};line-height:1;margin-top:6px">Hẹn gặp bạn ở Vân Nam</div>
<div class="kick" style="color:{G};margin-top:18px;font-size:26px">TRIPXINCHAO.COM &nbsp;·&nbsp; MÃ ƯU ĐÃI VANNAM10</div></div>
<div class="abs" style="left:100px;bottom:40px;font-size:15px;color:#fff;opacity:.9;width:1700px">Ảnh địa danh: Wikimedia Commons, giấy phép CC BY-SA, tên tác giả ở tệp nguồn. Ảnh check-in: sưu tầm từ Pinterest, bản quyền thuộc người chụp.</div>
<div class="band"></div></section>'''
CSSV=f'''
.dot{{width:22px;height:22px;border-radius:50%;background:{R};border:4px solid #fff;box-shadow:0 2px 6px rgba(0,0,0,.3)}}
.cityb{{background:#fff;border-radius:14px;padding:8px 16px;box-shadow:0 6px 16px rgba(19,37,77,.2);white-space:nowrap}} .cityb b{{display:block;font-family:Anton;font-size:30px;letter-spacing:3px;color:{N};font-weight:400}} .cityb b span{{font-family:serif;font-size:20px;color:{R};margin-left:8px}} .cityb i{{font-style:normal;font-size:17px;color:{G};font-weight:600}}
.grps{{margin-top:16px}} .grp{{padding:10px 0;border-bottom:1px solid rgba(221,184,119,.35)}} .grp h4{{font-family:'Playfair Display';font-size:28px;color:{Y}}} .grp span{{display:block;font-size:19px;line-height:1.45;opacity:.92}}
.goigrid{{display:grid;grid-template-columns:repeat(4,1fr);gap:26px}} .goi{{background:#fff;border-radius:22px;padding:26px 28px;box-shadow:0 10px 28px rgba(19,37,77,.12);border:3px solid transparent;min-height:420px;position:relative}} .goi.hot{{border-color:{R}}}
.gtag{{display:inline-block;background:{R};color:#fff;font-size:14px;letter-spacing:3px;font-weight:700;padding:5px 12px;border-radius:8px}} .gtag.mk{{background:#8a8f9c}}
.goi h3{{font-family:'Playfair Display';font-size:32px;line-height:1.15;margin:14px 0 8px}} .gday{{font-size:20px;color:{G};font-weight:700}} .gp{{font-family:Anton;font-size:36px;color:{N};margin:12px 0}} .goi p{{font-size:20px;line-height:1.4;color:#42506b}}
.mos{{display:grid;grid-template-columns:repeat(6,1fr);gap:20px}} .mo{{background:#fff;border-radius:20px;padding:20px 20px 18px;box-shadow:0 8px 22px rgba(19,37,77,.1);min-height:300px;position:relative}} .mo.star{{background:{N};color:#fff}}
.mo b{{font-family:Anton;font-size:56px;font-weight:400;color:{R};display:block;line-height:1}} .mo.star b{{color:{Y}}} .mo em{{position:absolute;right:14px;top:16px;font-style:normal;font-size:13px;font-weight:700;letter-spacing:1px;background:{Y};color:{N};padding:4px 8px;border-radius:8px}}
.mo h4{{font-family:'Playfair Display';font-size:25px;margin:10px 0 6px}} .mo span{{font-size:18px;line-height:1.4;color:#42506b}} .mo.star span{{color:#dfe4ef}}
.hbs{{display:flex;align-items:flex-end;gap:22px;border-bottom:3px solid {Y}}} .hb{{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%;position:relative}}
.hbar{{width:100%;background:linear-gradient(180deg,#fff 0,#fff 14%,{G} 14%,{G} 100%);border-radius:14px 14px 0 0;clip-path:polygon(50% 0,100% 22%,100% 100%,0 100%,0 22%);position:relative}} .hv{{color:{Y};font-family:Anton;font-size:28px;margin-bottom:8px}}
.hb b{{position:absolute;bottom:-60px;color:#fff;font-size:19px;text-align:center;line-height:1.2;width:130%}}
'''
import os
p9=p10=''
if os.path.exists('vn_goc.py'): exec(open('vn_goc.py').read())
PAGES=[p1,p2,p3,p4,p5,p6,p7,p8]+[x for x in [p9,p10] if x]+[p11,p12,p13,pTQ,pHL,p16,p17]
assemble(PAGES,len(PAGES),'vn.html',CSSH+CSSV+globals().get('CSSG',''))
