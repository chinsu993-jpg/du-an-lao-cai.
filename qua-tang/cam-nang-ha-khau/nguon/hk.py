exec(open('lib.py').read()); exec(open('hk_map.py').read())
BOOK='CẨM NANG HÀ KHẨU – KIẾN THỦY'
def t(n): return 'tq-'+n
# ---------- 1 BIA
p1=f'''<section class="pg" style="background:{N}">
<img class="bg" src="{im(t('trieu-duong-2'))}" style="object-position:50% 70%"><div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(19,37,77,.85) 0,rgba(19,37,77,.35) 42%,rgba(19,37,77,.1) 60%,rgba(19,37,77,.85) 100%)"></div>
{plane('M1250,90 C1320,40 1420,60 1500,150',px=1508,py=156,rot=115)}
<div class="abs kick" style="left:110px;top:88px;color:#fff">QUÀ TẶNG TỪ TRIP XIN CHÀO &nbsp;·&nbsp; SANG TRUNG QUỐC LẦN ĐẦU</div>
<div class="abs" style="left:104px;top:150px;font-family:Anton;font-size:120px;line-height:1;color:{Y};letter-spacing:8px">HÀ KHẨU · MÔNG TỰ</div>
<div class="abs" style="left:96px;top:300px;font-family:Anton;font-size:320px;line-height:1;color:#fff;letter-spacing:8px;text-shadow:0 10px 40px rgba(0,0,0,.35)">KIẾN THỦY</div>
<div class="abs script" style="left:330px;top:640px;font-size:112px;color:{Y};transform:rotate(-5deg);text-shadow:0 4px 18px rgba(0,0,0,.5)">bước qua cầu là tới</div>
{stamp('TRIP XIN CHÀO','CỬA KHẨU LÀO CAI',230,'#fff',12,'position:absolute;right:110px;top:70px;opacity:.92')}
<div class="abs" style="left:110px;bottom:84px;display:flex;gap:18px">
{''.join(f'<div class="chip"><b>{a}</b><span>{b}</span></div>' for a,b in [('01','Bản đồ tuyến đi'),('07','Điểm phải đến'),('21','Góc chụp gợi ý'),('10','Câu tiếng Trung'),('−10%','Voucher tặng kèm')])}
</div>
{rp(t('bich-sac-1'),'position:absolute;right:110px;bottom:250px;width:330px;height:230px',5)}{rp(t('van-mieu-1'),'position:absolute;right:410px;bottom:220px;width:230px;height:280px',-6)}
<div class="band"></div></section>'''

# ---------- 2 BAN DO
W,H,reg,lines=hk_map()
def med(img,x,y,s=150):
    return f'<div class="abs med" style="left:{x-s/2:.0f}px;top:{y-s/2:.0f}px;width:{s}px;height:{s}px"><img src="{im(t(img))}"></div>'
cx,cy=P(*D['cua-khau']['vt']);nx,ny=P(*D['nam-ho']['vt']);bx,by=P(*D['bich-sac']['vt'])
# inset Kien Thuy
IC=(102.785,23.628);IS=5.2;IX,IY,IW=830,40,380
def PI(lon,lat): return (IX+IW/2+(lon-IC[0])*KX*IS, IY+IW/2+(IC[1]-lat)*KY*IS)
ins=''
for i,(k,img) in enumerate([('trieu-duong','trieu-duong-2'),('van-mieu','van-mieu-1'),('song-long','song-long-0'),('doan-son','doan-son-4')],4):
    x,y=PI(*D[k]['vt']);dx,dy={4:(14,-22),5:(-22,22),6:(0,0),7:(0,0)}[i];ins+=f'<g transform="translate({x-IX+dx:.0f},{y-IY+dy:.0f})"><circle r="17" fill="{R}" stroke="#fff" stroke-width="3"/><text y="6" text-anchor="middle" font-size="17" font-weight="700" fill="#fff" font-family="Be Vietnam Pro">{i}</text></g>'
kx,ky=P(*D['trieu-duong']['vt'])
# old-city wall square around trieu-duong/van-mieu
wx,wy=PI(102.8245,23.6195)
INSET=f'''<div class="abs inset" style="left:{IX}px;top:{IY}px;width:{IW}px;height:{IW}px">
<svg width="{IW}" height="{IW}" style="position:absolute;left:0;top:0"><rect x="{wx-IX-34:.0f}" y="{wy-IY-26:.0f}" width="68" height="52" rx="6" fill="#EAD2B9" stroke="{R}" stroke-width="2" stroke-dasharray="5 4"/>
<path d="M{PI(*D['doan-son']['vt'])[0]-IX:.0f},{PI(*D['doan-son']['vt'])[1]-IY:.0f} Q{wx-IX-120:.0f},{wy-IY+40:.0f} {PI(*D['song-long']['vt'])[0]-IX:.0f},{PI(*D['song-long']['vt'])[1]-IY:.0f} T{wx-IX:.0f},{wy-IY:.0f}" fill="none" stroke="{Y}" stroke-width="7" stroke-linecap="round"/>
<path d="M{PI(102.77,23.66)[0]-IX:.0f},{PI(102.77,23.66)[1]-IY:.0f} C{PI(102.79,23.6)[0]-IX:.0f},{PI(102.79,23.6)[1]-IY:.0f} {PI(102.80,23.6)[0]-IX:.0f},{PI(102.80,23.6)[1]-IY:.0f} {PI(102.84,23.57)[0]-IX:.0f},{PI(102.84,23.57)[1]-IY:.0f}" fill="none" stroke="#9CCBDD" stroke-width="8" stroke-linecap="round"/>
{ins}</svg>
<div class="ilab" style="left:12px;top:12px">PHÓNG TO · KIẾN THỦY</div>
<div class="ilab2" style="left:{wx-IX-40:.0f}px;top:{wy-IY+34:.0f}px;margin-left:56px">cổ thành</div></div>'''
labs=''
LB=[(1,'Cửa khẩu Hà Khẩu','đi bộ qua cầu',cx+100,cy-70),(2,'Hồ Nam Hồ','Mông Tự · tối dạo hồ',nx-390,ny+40),(3,'Ga Bích Sắc Trại','nhà ga vàng thời Pháp',bx-40,by-185)]
for n,a,b,x,y in LB: labs+=f'<div class="lab" style="left:{x:.0f}px;top:{y:.0f}px">{num(n,46)}<div><b>{a}</b><i>{b}</i></div></div>'
for (k,a,b),(x,y) in zip([('trieu-duong','Triều Dương Lâu','cổng thành đỏ'),('van-mieu','Văn Miếu','cổng tròn, hồ nước'),('song-long','Cầu Song Long','17 nhịp · hoàng hôn'),('doan-son','Làng Đoàn Sơn','nhà cổ, ngõ đá')],[(250,500),(250,566),(250,632),(250,698)]):
    pass
ilabs=''.join(f'<div class="lab sm" style="left:{IX+30}px;top:{IY+IW+24+i*70}px">{num(i+4,40)}<div><b>{a}</b><i>{b}</i></div></div>' for i,(a,b) in enumerate([('Triều Dương Lâu','cổng thành đỏ ba tầng mái'),('Văn Miếu Kiến Thủy','cổng tròn, hồ nước'),('Cầu Song Long','17 nhịp · đẹp lúc hoàng hôn'),('Làng cổ Đoàn Sơn','nhà cổ, ngõ đá')]))
MAP=f'''<svg class="abs" style="left:0;top:0" width="{W}" height="{H}">
<defs><pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.6" fill="#D8C9A2"/></pattern></defs>
<rect width="{W}" height="{H}" fill="url(#dots)"/>{reg}{lines}
<path d="M{kx:.0f},{ky:.0f} L{IX+6:.0f},{IY+IW/2:.0f}" stroke="{N}" stroke-width="2" stroke-dasharray="5 6"/>
<circle cx="{kx:.0f}" cy="{ky:.0f}" r="26" fill="none" stroke="{N}" stroke-width="3"/>
</svg>
{med('cua-khau-1',cx,cy-10,160)}{med('nam-ho-2',nx-20,ny+30,140)}{med('bich-sac-1',bx-10,by-60,140)}{med('trieu-duong-2',kx+80,ky-80,150)}
<div class="abs city" style="left:{P(103.42,22.76)[0]:.0f}px;top:{P(103.42,22.76)[1]:.0f}px">HÀ KHẨU<span>河口</span></div>
<div class="abs city" style="left:{P(103.52,23.2)[0]:.0f}px;top:{P(103.52,23.2)[1]:.0f}px">MÔNG TỰ<span>蒙自</span></div>
<div class="abs city" style="left:{P(102.95,24.02)[0]:.0f}px;top:{P(102.95,24.02)[1]:.0f}px">KIẾN THỦY<span>建水</span></div>
<div class="abs mlab" style="left:{cx-170:.0f}px;top:{cy+40:.0f}px;color:{N};font-weight:700;font-style:normal">LÀO CAI · VIỆT NAM ↓</div>
<div class="abs mlab" style="left:{cx+140:.0f}px;top:{cy+30:.0f}px;color:#4E90A8;transform:rotate(18deg)">sông Nậm Thi</div>
<div class="abs mlab" style="left:{P(102.98,22.97)[0]:.0f}px;top:{P(102.98,22.97)[1]:.0f}px">148 km · ~2,5 giờ ô tô</div>
<div class="abs mlab" style="left:{P(102.86,23.47)[0]:.0f}px;top:{P(102.86,23.47)[1]:.0f}px">80 km · ~1,5 giờ</div>
{labs}{INSET}{ilabs}'''
CHK=[(1,'Cửa khẩu Hà Khẩu',['Đi bộ qua cầu Hồ Kiều','Phố chợ biên, ăn trưa món Vân Nam']),(2,'Hồ Nam Hồ',['Cầu vòm trắng lúc sáng sớm','Bún qua cầu tại quê gốc']),(3,'Ga Bích Sắc Trại',['Chụp dọc đường ray','Hiên ga cột gỗ, cửa chớp']),
(4,'Triều Dương Lâu',['Chính diện ba tầng mái','Tối lên đèn vàng']),(5,'Văn Miếu',['Đứng trong cổng tròn','Hồ nước sáng sớm']),(6,'Cầu Song Long',['Hoàng hôn in bóng nước']),(7,'Làng Đoàn Sơn',['Cổng làng, ngõ đá cũ'])]
chk=''.join(f'<div class="ck">{num(n,40)}<div><b>{a}</b>{"".join(f"<span>☐ {x}</span>" for x in it)}</div></div>' for n,a,it in CHK)
p2=f'''<section class="pg">
<div class="abs" style="left:70px;top:40px;width:{W}px;height:{H}px">{MAP}</div>
<div class="abs" style="right:0;top:0;width:600px;height:1080px;background:{N};color:#fff;padding:54px 50px 0 54px">
<div class="kick" style="color:{Y}">TUYẾN BIÊN GIỚI</div>
<div style="font-family:Anton;font-size:100px;line-height:1.05;letter-spacing:3px;margin-top:26px">BẢN ĐỒ</div>
<div class="script" style="font-size:60px;color:{Y};margin-top:-14px">7 điểm phải đến</div>
<div class="cks">{chk}</div>
<div style="font-size:16px;opacity:.7;margin-top:10px">Đường đi và ranh giới vẽ theo dữ liệu OpenStreetMap, đã đơn giản hoá. Không dùng để dẫn đường.</div></div>
<div class="band"></div></section>'''

# ---------- 3 GIAY TO
steps=[('Đến sớm','Có mặt ở cửa khẩu quốc tế Lào Cai từ sáng. Dịp lễ có thể phải xếp hàng nhiều giờ.'),('Xuất cảnh Việt Nam','Xuất trình giấy thông hành hoặc hộ chiếu cho cán bộ biên phòng.'),('Đi bộ qua cầu','Cầu Hồ Kiều bắc qua sông Nậm Thi, đi bộ vài phút.'),('Nhập cảnh Trung Quốc','Khai báo, soi hành lý. Không mang hộ đồ cho người lạ.'),('Gặp đoàn','Hướng dẫn viên đón ở cửa ra phía Hà Khẩu, lên xe đi tiếp.')]
st=''.join(f'<div class="st"><div class="stn">{i}</div><b>{a}</b><span>{b}</span></div>' for i,(a,b) in enumerate(steps,1))
p3=f'''<section class="pg">
<div class="abs" style="left:100px;top:70px">{tag('TRƯỚC KHI ĐI')}<h1 class="h1" style="margin-top:12px;font-size:92px">Bạn đã có hộ chiếu chưa?</h1></div>
<div class="abs" style="left:100px;top:300px;width:1720px;display:flex;gap:40px">
<div class="gt" style="border-color:{G}"><div class="gth" style="background:{G}">CHƯA CÓ HỘ CHIẾU</div><h3>Đi tuyến biên giới bằng giấy thông hành</h3><ul>
<li><b>Đi tới đâu</b>Hà Khẩu. Với Mông Tự, Kiến Thủy, các nguồn chưa thống nhất: Trip Xin Chào xác nhận với cơ quan xuất nhập cảnh trước khi nhận khách.</li>
<li><b>Làm ở đâu</b>Phòng Quản lý xuất nhập cảnh, Công an tỉnh Lào Cai. Công ty lữ hành thường làm hộ.</li>
<li><b>Mang gì</b>Căn cước, ảnh thẻ. Trẻ em cần giấy khai sinh, mỗi bé một giấy.</li>
<li><b>Mất bao lâu</b>Nguồn tham khảo ghi một đến ba ngày làm việc.</li></ul></div>
<div class="gt" style="border-color:{N}"><div class="gth" style="background:{N}">ĐÃ CÓ HỘ CHIẾU</div><h3>Đi được xa hơn, cần thị thực đoàn</h3><ul>
<li><b>Hộ chiếu</b>Còn hạn từ 6 tháng. Ảnh trong hộ chiếu phải giống gương mặt hiện tại.</li>
<li><b>Thị thực</b>Công ty lữ hành xin thị thực đoàn. Vào và ra cùng đoàn, không tách đoàn.</li>
<li><b>Gửi hồ sơ</b>Nguồn tham khảo ghi trước ngày đi năm đến bảy ngày làm việc.</li>
<li><b>Đi tiếp</b>Côn Minh, Đại Lý, Lệ Giang: xem cẩm nang Vân Nam.</li></ul></div></div>
<div class="abs" style="left:0;bottom:0;width:1920px;height:300px;background:{C}"></div>
<div class="abs kick" style="left:100px;top:806px;color:{R}">QUA CỬA KHẨU TRONG 5 BƯỚC</div>
<div class="abs sts" style="left:100px;top:850px;width:1720px">{st}</div>
<div class="abs" style="left:100px;top:1022px;font-size:16px;color:#6b7280">Thủ tục có thể đổi mà không báo trước. Thông tin tra ngày 05/12/2026 từ nguồn tham khảo, chưa phải văn bản chính thức.</div>
<div class="band"></div></section>'''

# ---------- 4 HA KHAU
p4=f'''<section class="pg" style="background:{N}">
<img class="abs" src="{im(t('cua-khau-1'))}" style="left:0;top:0;width:1120px;height:1080px;object-fit:cover;clip-path:polygon(0 0,100% 0,86% 100%,0 100%)">
<div class="abs" style="left:60px;top:60px">{tag('ĐIỂM 1',R)}</div>
<div class="abs" style="left:1080px;top:76px;width:760px;color:#fff">
<div class="kick" style="color:{Y}">CỬA NGÕ SANG VÂN NAM</div>
<div style="font-family:Anton;font-size:170px;line-height:1.05;letter-spacing:4px;margin-top:40px">HÀ KHẨU</div>
<div class="script" style="font-size:70px;color:{Y};margin-top:-10px">bên kia sông Nậm Thi</div></div>
<div class="abs" style="left:1060px;top:450px;display:flex;gap:18px">{rp(t('cua-khau-0'),'width:330px;height:220px',-3)}{rp(t('ga-bac-0'),'width:300px;height:220px',3)}</div>
<div class="abs row3 dk" style="left:1070px;top:715px;width:790px;grid-template-columns:repeat(2,1fr)">
<div><b>Nhanh hơn 1 giờ</b><span>Giờ Trung Quốc đi trước Việt Nam một tiếng. Chỉnh đồng hồ để không lỡ giờ hẹn.</span></div>
<div><b>Nhân dân tệ</b><span>Đổi sẵn tiền mặt mệnh giá nhỏ. Bên đó quen trả bằng quét mã.</span></div>
<div><b>Ga Hà Khẩu Bắc</b><span>Cách cửa khẩu khoảng 3 km, nơi đi tàu cao tốc lên Côn Minh.</span></div>
<div><b>Trong ngày</b><span>Sáng sang, chiều về. Hỏi trước giờ đóng cửa khẩu.</span></div></div>
<div class="abs" style="left:110px;top:640px;width:420px">{note('Góc chụp',['Cổng cửa khẩu, chụp chính diện','Bờ sông nhìn sang phố Hà Khẩu','Biển hiệu hai thứ tiếng ở phố chợ'],rot=-3)}</div>
<div class="abs tip" style="left:560px;top:930px;width:470px;font-size:21px">Không chụp ảnh trong khu làm thủ tục và nơi có biển cấm.</div>
{foot(4,True)}</section>'''

# ---------- 5 MONG TU - NAM HO
p5=f'''<section class="pg" style="background:{C}">
<img class="abs" src="{im(t('nam-ho-0'))}" style="right:0;top:0;width:1180px;height:1080px;object-fit:cover;clip-path:polygon(26% 0,100% 0,100% 100%,0 100%)">
<div class="abs" style="left:560px;top:0;width:150px;height:1080px;background:{Y};clip-path:polygon(88% 0,100% 0,12% 100%,0 100%);opacity:.9"></div>
<div class="abs" style="left:100px;top:80px;width:640px">{tag('ĐIỂM 2',G)}<h1 class="h1" style="margin-top:14px">Mông Tự<br>&amp; Nam Hồ</h1><div class="script" style="font-size:54px;color:{R};white-space:nowrap">quê của bún qua cầu</div></div>
<div class="abs col" style="left:100px;top:520px;width:480px">
<div><b>148 km</b><span>từ Hà Khẩu, đi ô tô khoảng 2,5 giờ.</span></div><div><b>Hồ giữa phố</b><span>cầu đá, đình nhỏ trên mặt nước, tối người dân ra đi bộ.</span></div><div><b>Bún qua cầu</b><span>nước dùng rất nóng dù không bốc khói, cẩn thận khi cho trẻ ăn.</span></div><div><b>Lựu Mông Tự</b><span>mùa thu, đặc sản nổi tiếng cả vùng.</span></div></div>
{dia(t('nam-ho-2'),'left:690px;top:600px;width:280px;height:280px')}{dia(t('nam-ho-1'),'left:880px;top:770px;width:210px;height:210px')}
<div class="abs" style="right:90px;top:90px;width:380px">{note('Góc chụp',['Cầu vòm trắng soi bóng nước','Đình giữa hồ, từ bờ đối diện','Lối đi ven hồ dưới hàng cây'],rot=-3)}</div>
{foot(5)}</section>'''

# ---------- 6 BICH SAC TRAI
p6=f'''<section class="pg" style="background:{N}">
<img class="bg" src="{im(t('bich-sac-0'))}"><div class="abs" style="inset:0;background:linear-gradient(90deg,rgba(19,37,77,.82) 0,rgba(19,37,77,.35) 45%,rgba(19,37,77,0) 70%)"></div>
<div class="abs" style="left:100px;top:84px;color:#fff">{tag('ĐIỂM 3',R)}<div style="font-family:Anton;font-size:150px;line-height:1.1;letter-spacing:4px;margin-top:24px">BÍCH SẮC TRẠI</div><div class="script" style="font-size:86px;color:{Y};margin-top:-16px">nhà ga vàng hơn trăm tuổi</div></div>
{rp(t('bich-sac-1'),'position:absolute;left:100px;top:560px;width:430px;height:300px',-3,cap('★','Hiên ga','Cột gỗ, cửa chớp, tường vàng'))}{rp(t('bich-sac-3'),'position:absolute;left:570px;top:600px;width:400px;height:300px',3,cap('★','Chiều muộn','Nắng xiên lên mái ngói đỏ'))}
<div class="abs frame" style="right:90px;top:150px;width:640px">
<h3>Trước khi đi</h3>
<div class="fr"><b>Đường sắt cũ</b><span>Nhà ga thời Pháp trên tuyến đường sắt Điền – Việt nối Côn Minh với Hải Phòng.</span></div>
<div class="fr"><b>15 km</b><span>từ hồ Nam Hồ, đi ô tô.</span></div>
<div class="fr"><b>Đi sớm</b><span>Cuối tuần đông đoàn chụp ảnh. Buổi sáng vắng hơn.</span></div>
<div class="fr"><b>Đường ray</b><span>Chỉ bước xuống ở nơi được phép, theo hướng dẫn tại chỗ.</span></div>
<div class="fr"><b>Nắng gắt</b><span>Giữa trưa ít bóng râm, mang mũ và nước.</span></div></div>
{foot(6,True)}</section>'''

# ---------- 7 KIEN THUY CO THANH
p7=f'''<section class="pg">
<div class="abs" style="left:0;bottom:0;width:1920px;height:520px;background:{N};clip-path:polygon(0 38%,18% 20%,36% 34%,55% 12%,74% 30%,100% 8%,100% 100%,0 100%)"></div>
<div class="abs" style="left:100px;top:76px">{tag('ĐIỂM 4 · 5')}<h1 class="h1" style="margin-top:12px;font-size:100px">Cổ thành<br>Kiến Thủy</h1><div class="script" style="font-size:58px;color:{R}">tường đỏ, mái cong, phố đá</div></div>
<div class="abs facts" style="left:760px;top:96px">
<div><b>80 km</b><span>từ Mông Tự, ô tô khoảng 1,5 giờ</span></div><div><b>2,4 km</b><span>Triều Dương Lâu tới Văn Miếu, đi bộ được</span></div><div><b>Tối lên đèn</b><span>quảng trường trước cổng thành rất đông vui</span></div></div>
{rp(t('trieu-duong-0'),'position:absolute;left:100px;top:440px;width:560px;height:400px',-3,cap(4,'Triều Dương Lâu','Chính diện, lấy trọn ba tầng mái'))}
{rp(t('trieu-duong-3'),'position:absolute;left:700px;top:480px;width:380px;height:300px',3,cap('☾','Buổi tối','Lầu lên đèn vàng'))}
{rp(t('van-mieu-1'),'position:absolute;left:1120px;top:420px;width:400px;height:460px',-2,cap(5,'Văn Miếu','Đứng trong khung cổng tròn'))}
{rp(t('van-mieu-2'),'position:absolute;left:1560px;top:470px;width:280px;height:360px',5,cap('★','Cổng gỗ','Mái cong từ dưới lên'))}
<div class="abs tip" style="left:700px;top:820px;width:420px;font-size:21px">Văn Miếu có thu vé. Giữ yên lặng ở khu thờ.</div>
{foot(7,True)}</section>'''

# ---------- 8 SONG LONG + DOAN SON
p8=f'''<section class="pg" style="background:{C}">
<img class="abs" src="{im(t('song-long-0'))}" style="left:0;top:0;width:1060px;height:1080px;object-fit:cover;clip-path:polygon(0 0,100% 0,84% 100%,0 100%)">
<div class="abs" style="left:60px;top:60px">{tag('ĐIỂM 6',R)}</div>
<div class="abs" style="left:1050px;top:70px;width:800px">
<div class="kick" style="color:{G}">NGOÀI CỔ THÀNH</div>
<h1 class="h1" style="font-size:96px;margin-top:22px">Cầu Song Long<br><span style="font-size:70px">&amp; làng Đoàn Sơn</span></h1>
<div class="script" style="font-size:56px;color:{R}">17 nhịp đá và những ngõ cũ</div></div>
<div class="abs" style="left:1020px;top:500px;display:flex;gap:18px;align-items:flex-start">
{rp(t('doan-son-4'),'width:260px;height:300px',-3,cap(7,'Cổng làng','Mái cong, từ ngoài vào'))}{rp(t('doan-son-3'),'width:220px;height:300px',3,cap('★','Ngõ đá','Người nhỏ giữa hai tường'))}</div>
<div class="abs" style="left:1530px;top:470px;width:340px">{note('Góc chụp',['Trên cầu, nhìn về lầu giữa cầu','Từ bờ sông, đủ các nhịp','Sân trong nhà cổ, cửa gỗ chạm'],rot=3)}</div>
<div class="abs row3" style="left:1020px;top:850px;width:840px">
<div><b>5,5 km</b><span>cầu Song Long cách cổ thành.</span></div>
<div><b>Hoàng hôn</b><span>đến sớm để có chỗ đứng.</span></div>
<div><b>17 km</b><span>làng Đoàn Sơn cách cổ thành.</span></div>
<div><b>Có người ở</b><span>xin phép trước khi vào sân nhà.</span></div></div>
{foot(8)}</section>'''

# ---------- 10 LICH TRINH
LT=[('NGÀY 1','Qua cầu, lên Mông Tự',t('nam-ho-0'),N,[('Sáng','Qua cửa khẩu, ô tô lên Mông Tự'),('Trưa','Bún qua cầu tại quê gốc'),('Chiều','Ga Bích Sắc Trại'),('Tối','Dạo hồ Nam Hồ')]),
('NGÀY 2','Một ngày ở cổ thành',t('trieu-duong-1'),R,[('Sáng','Triều Dương Lâu, Văn Miếu'),('Trưa','Đậu phụ nướng vỉa hè'),('Chiều','Làng cổ Đoàn Sơn'),('Tối','Cầu Song Long lúc hoàng hôn')]),
('NGÀY 3','Về lại Lào Cai',t('cua-khau-0'),G,[('Sáng','Phố cổ Kiến Thủy lúc vắng'),('Trưa','Về Hà Khẩu, mua sắm phố chợ'),('Chiều','Qua cửa khẩu về Lào Cai')])]
lt=''
for d,tt,f,c,its in LT:
    li=''.join(f'<li><b style="color:{c}">{a}</b><span>{b}</span></li>' for a,b in its)
    lt+=f'<div class="day"><div class="arch"><img src="{im(f)}"></div><div class="dn" style="background:{c}">{d}</div><h3>{tt}</h3><ul>{li}</ul></div>'
p10=f'''<section class="pg">
{plane('M90,250 C380,330 560,150 900,230 S1500,330 1820,200',col=Y,px=1826,py=196,rot=62)}
<div class="abs" style="left:100px;top:60px"><div class="kick" style="color:{G}">LỊCH TRÌNH GỢI Ý</div><h1 class="h1" style="font-size:92px">3 ngày 2 đêm <span class="script" style="font-size:96px;color:{R};font-weight:700">qua biên giới</span></h1></div>
<div class="abs days" style="left:100px;top:262px;width:1720px">{lt}</div>
<div class="abs tip" style="left:100px;top:935px;font-size:20px;transform:none">Đi 2 ngày 1 đêm: gộp ngày 2 và ngày 3, bỏ làng Đoàn Sơn. Chương trình tour thật có thể khác, hỏi khi đặt.</div>
{foot(10)}</section>'''

# ---------- 11 AN GI
FOOD=[('过桥米线','Bún qua cầu','Mông Tự','Thả thịt sống, rau, trứng cút vào bát nước dùng thật nóng. Ăn ở quê gốc của món này.'),
('建水烧豆腐','Đậu phụ nướng','Kiến Thủy','Viên đậu nhỏ nướng trên vỉ than ở vỉa hè, chấm muối ớt. Món ăn vặt của cả cổ thành.'),
('汽锅鸡','Gà hầm nồi hơi','Kiến Thủy','Gà hầm trong nồi gốm tím có ống dẫn hơi ở giữa, nước trong và ngọt.'),
('蒙自石榴','Lựu Mông Tự','mùa thu','Quả to, hạt mọng. Mua ở chợ hoặc sạp ven đường, nhớ hỏi giá theo cân.'),
('鲜花饼','Bánh hoa hồng','khắp Vân Nam','Bánh nướng nhân cánh hoa hồng. Mua làm quà, để được vài ngày.'),
('烧烤','Đồ nướng đêm','phố chợ','Xiên nướng bán theo que. Chỉ món, hỏi giá từng loại trước khi gọi.')]
fd=''.join(f'<div class="fd"><div class="fdh">{h}</div><b>{a}</b><i>{w}</i><span>{d}</span></div>' for h,a,w,d in FOOD)
p11=f'''<section class="pg" style="background:{C}">
<div class="abs" style="left:100px;top:64px"><div class="kick" style="color:{R}">ĂN GÌ DỌC ĐƯỜNG</div><h1 class="h1" style="font-size:96px">6 món nên thử <span class="script" style="font-size:96px;color:{G}">ở Vân Nam</span></h1></div>
<div class="abs fds" style="left:100px;top:270px;width:1720px">{fd}</div>
<div class="abs tip" style="left:100px;top:950px;font-size:20px;transform:none">Mẹo: chụp màn hình chữ Hán của món, đưa cho người bán là xong.</div>
{foot(11)}</section>'''

# ---------- 12 TIENG TRUNG + 4 DIEU KHAC
PH=[('Xin chào','你好','nǐ hǎo'),('Cảm ơn','谢谢','xièxie'),('Bao nhiêu tiền?','多少钱','duōshao qián'),('Đắt quá','太贵了','tài guì le'),('Không cay','不要辣','bú yào là'),
('Nhà vệ sinh ở đâu?','厕所在哪里','cèsuǒ zài nǎlǐ'),('Nước nóng','热水','rè shuǐ'),('Tôi là người Việt Nam','我是越南人','wǒ shì Yuènán rén'),('Giúp tôi với','请帮我','qǐng bāng wǒ'),('Đi về khách sạn này','去这个酒店','qù zhège jiǔdiàn')]
ph=''.join(f'<tr><td>{v}</td><td class="hz">{h}</td><td class="py">{p}</td></tr>' for v,h,p in PH)
p12=f'''<section class="pg" style="background:{N}">
<div class="abs" style="left:100px;top:64px;color:#fff"><div class="kick" style="color:{Y}">BỎ TÚI TRƯỚC KHI QUA CẦU</div><div style="font-family:Anton;font-size:110px;letter-spacing:3px;line-height:1.1;margin-top:26px">10 CÂU TIẾNG TRUNG</div></div>
<div class="abs" style="left:100px;top:250px;width:1020px"><table class="ph">{ph}</table></div>
<div class="abs" style="left:1190px;top:250px;width:640px">{note('4 điều khác ở nhà',['Tiền: nhân dân tệ, bên đó quen trả bằng quét mã. Mang tiền mặt mệnh giá nhỏ','Mạng: một số ứng dụng quen dùng không vào được. Hỏi đoàn về SIM, gói chuyển vùng','Giờ: nhanh hơn Việt Nam 1 tiếng','Chữ: lưu địa chỉ khách sạn bằng chữ Hán trong điện thoại'],rot=2)}</div>
{foot(12,True)}</section>'''

# ---------- 13 HANH LY + HOI TRUOC
p13=f'''<section class="pg" style="background:{N}">
<img class="bg" src="{im(t('doan-son-0'))}" style="filter:brightness(.6)">
<div class="abs" style="left:100px;top:64px;color:#fff"><div class="kick" style="color:#fff">ĐỌC TRƯỚC KHI XÁCH BA LÔ</div><div style="font-family:Anton;font-size:120px;letter-spacing:3px;line-height:1.05">MANG GÌ &amp; HỎI GÌ</div></div>
<div class="abs" style="left:90px;top:330px;width:420px">{note('Giấy tờ',['Giấy thông hành hoặc hộ chiếu từng người','Căn cước, ảnh thẻ dự phòng','Giấy khai sinh của trẻ','Ảnh chụp mọi giấy tờ trong điện thoại'],rot=-3)}</div>
<div class="abs" style="left:540px;top:330px;width:400px">{note('Tiền & liên lạc',['Nhân dân tệ mệnh giá nhỏ','SIM hoặc chuyển vùng bật sẵn','App dịch tải sẵn ngoại tuyến','Số trưởng đoàn ghi ra giấy'],rot=2,bg='#F8EFD9')}</div>
<div class="abs" style="left:970px;top:320px;width:400px">{note('Quần áo & thuốc',['Áo khoác: ngày đêm chênh nhiều','Giày đi bộ quen chân, mũ','Thuốc say xe, thuốc riêng','Sạc dự phòng'],rot=-2)}</div>
<div class="abs" style="left:1400px;top:380px;width:430px">{note('Hỏi trước khi đặt tour',['Có ghé cửa hàng mua sắm không','Giá chưa gồm những gì','Huỷ thì mất bao nhiêu','Đón ở đâu nếu đang ở Sa Pa'],rot=3,bg='#F8EFD9')}</div>
<div class="abs" style="left:560px;top:780px;width:880px">{note('Ở cửa khẩu',['Không mang hộ đồ cho người lạ qua cửa khẩu','Tránh 1–7/10 và kỳ nghỉ dài của Trung Quốc: có thể chờ nhiều giờ'],rot=-1)}</div>
{foot(13,True)}</section>'''

# ---------- 14 BAO GIA
def vnd(n): return f'{n:,}'.replace(',','.')+'đ'
p14=f'''<section class="pg" style="background:{C}">
<img class="abs" src="{im(t('trieu-duong-3'))}" style="left:0;top:0;width:900px;height:1080px;object-fit:cover">
<div class="abs" style="left:0;top:0;width:900px;height:1080px;background:linear-gradient(0deg,rgba(19,37,77,.85),rgba(19,37,77,0) 60%)"></div>
<div class="abs" style="left:70px;bottom:130px;width:760px;color:#fff"><div class="script" style="font-size:88px;color:{Y};line-height:1">Lần đầu sang Trung Quốc?</div><p style="font-size:29px;line-height:1.45;margin-top:14px">Trip Xin Chào ở ngay Lào Cai, cùng đối tác lo giấy tờ, xe, phòng và người dẫn đường từ cửa khẩu.</p></div>
<div class="abs" style="left:980px;top:66px;width:860px">
<div class="kick" style="color:{G}">BÁO GIÁ TOUR GHÉP ĐOÀN</div>
<table class="gia"><tr><th></th><th>Giá niêm yết</th><th>Với mã HAKHAU10</th></tr>
<tr><td>2 ngày 1 đêm<br><small>đi Thứ Bảy</small></td><td class="old">{vnd(2400000)}</td><td>{vnd(2160000)}</td></tr>
<tr><td>3 ngày 2 đêm<br><small>đi Thứ Sáu</small></td><td class="old">{vnd(2990000)}</td><td>{vnd(2691000)}</td></tr></table>
<p style="font-size:19px;color:#5b6478;margin-top:10px">Đón tại Lào Cai. Giá đối tác xác nhận ngày 09/12/2026, mỗi khách. Hỏi rõ đã gồm và chưa gồm gì.</p>
<div class="ve"><div class="vl"><span>VOUCHER TẶNG BẠN</span><b>GIẢM 10%</b><i>tour Hà Khẩu – Kiến Thủy</i><div class="code">Mã: <u>HAKHAU10</u></div></div><div class="vr"><img src="i/qr.png"><span>Quét để nhận<br>báo giá</span></div></div>
<div style="font-size:25px;line-height:1.5;margin-top:30px"><b style="font-size:34px;font-family:'Playfair Display'">tripxinchao.com</b><br>Gửi mã <b>HAKHAU10</b> khi đặt, trừ thẳng 10% trên giá niêm yết.</div>
</div>
{stamp('TRIP XIN CHÀO','ƯU ĐÃI BẠN ĐỌC',200,'#fff',-12,'position:absolute;left:60px;top:50px;opacity:.95')}
<div class="foot" style="left:980px"><span>TRIP XIN CHÀO · {BOOK}</span><span>14 / 12</span></div><div class="band"></div></section>'''

# ---------- 15 HEN GAP
p15=f'''<section class="pg">
<img class="abs" src="{im(t('bich-sac-2'))}" style="left:0;bottom:0;width:1920px;height:640px;object-fit:cover;clip-path:polygon(0 30%,10% 22%,22% 30%,34% 14%,48% 26%,60% 10%,74% 24%,88% 8%,100% 20%,100% 100%,0 100%)">
{plane('M200,330 C520,200 760,400 1040,300 S1500,180 1700,260',col=N,px=1706,py=262,rot=75)}
<div class="abs" style="left:0;top:70px;width:1920px;text-align:center">{stamp('TRIP XIN CHÀO','CỬA KHẨU LÀO CAI',150,R,0,'margin:0 auto;display:block')}
<div class="script" style="font-size:170px;color:{N};line-height:1;margin-top:6px">Hẹn gặp bạn bên kia cầu</div>
<div class="kick" style="color:{G};margin-top:18px;font-size:26px">TRIPXINCHAO.COM &nbsp;·&nbsp; MÃ ƯU ĐÃI HAKHAU10</div></div>
<div class="abs" style="left:100px;bottom:40px;font-size:15px;color:#fff;opacity:.85;width:1700px">Ảnh địa danh: Wikimedia Commons, giấy phép CC BY-SA, tên tác giả ở tệp nguồn. Ảnh check-in: sưu tầm từ Pinterest, bản quyền thuộc người chụp.</div>
<div class="band"></div></section>'''

CSSH=f'''
.med{{border-radius:50%;overflow:hidden;border:7px solid #fff;box-shadow:0 10px 24px rgba(19,37,77,.35)}} .med img{{width:100%;height:100%;object-fit:cover}}
.city{{font-family:Anton;font-size:40px;letter-spacing:5px;color:{N};opacity:.8;white-space:nowrap}} .city span{{font-family:serif;font-size:26px;margin-left:10px;color:{R}}}
.inset{{border-radius:50%;background:#FBF3DF;border:6px solid #fff;outline:3px solid {N};box-shadow:0 14px 34px rgba(19,37,77,.3);overflow:visible}}
.ilab{{position:absolute;left:0!important;right:0;top:56px!important;text-align:center;font-size:15px;letter-spacing:3px;font-weight:700;color:{N}}} .ilab2{{position:absolute;font-size:16px;font-style:italic;color:{R};font-weight:600}}
.lab.sm b{{font-size:20px}} .lab.sm i{{font-size:16px}}
.gt{{flex:1;background:#fff;border:3px solid;border-radius:26px;padding:0 40px 26px;box-shadow:0 10px 30px rgba(19,37,77,.12)}}
.gth{{display:inline-block;color:#fff;font-weight:700;letter-spacing:5px;font-size:20px;padding:10px 22px;border-radius:0 0 14px 14px}}
.gt h3{{font-family:'Playfair Display';font-size:38px;margin:16px 0 8px}} .gt ul{{list-style:none}} .gt li{{font-size:21px;line-height:1.4;padding:9px 0;border-bottom:1.5px dashed #d9c9a3}} .gt li:last-child{{border:0}} .gt li{{display:grid;grid-template-columns:150px 1fr}} .gt li b{{color:{R}}}
.sts{{display:grid;grid-template-columns:repeat(5,1fr);gap:26px}} .st{{position:relative;padding-left:62px}} .stn{{position:absolute;left:0;top:0;width:48px;height:48px;border-radius:50%;background:{R};color:#fff;font-family:Anton;font-size:26px;display:flex;align-items:center;justify-content:center}}
.st b{{display:block;font-size:22px}} .st span{{font-size:18px;line-height:1.35;color:#42506b}}
.row3.dk b{{color:{Y}}} .row3.dk span{{color:#e6e9f2}}
.fds{{display:grid;grid-template-columns:repeat(3,1fr);gap:28px}} .fd{{background:#FFFDF6;border-radius:22px;padding:26px 30px;box-shadow:0 8px 24px rgba(19,37,77,.12);min-height:300px}}
.fdh{{font-family:serif;font-size:48px;color:{R};letter-spacing:4px}} .fd b{{display:block;font-family:'Playfair Display';font-size:36px;margin-top:6px}} .fd i{{display:inline-block;font-style:normal;background:{G};color:#fff;font-size:16px;font-weight:700;letter-spacing:2px;padding:3px 12px;border-radius:20px;margin:6px 0 10px}} .fd span{{display:block;font-size:21px;line-height:1.4;color:#42506b}}
.ph{{width:100%;border-collapse:collapse;color:#fff}} .ph td{{padding:10px 10px;border-bottom:1.5px solid rgba(221,184,119,.35);font-size:26px}} .ph .hz{{font-family:serif;font-size:36px;color:{Y};letter-spacing:3px}} .ph .py{{font-style:italic;opacity:.85;font-size:23px}}
.gia th{{font-size:18px;letter-spacing:2px;color:{G};text-align:right;padding-bottom:6px}} .gia th:first-child{{text-align:left}} .gia td small{{font-size:18px;color:#6b7280}} .gia td.old{{text-decoration:line-through;color:#8a8f9c;text-align:right;font-weight:400;font-family:'Be Vietnam Pro';font-size:26px}}
'''

import os
p9=globals().get('p9','')
if os.path.exists('hk_goc.py'): exec(open('hk_goc.py').read())
PAGES=[p1,p2,p3,p4,p5,p6,p7,p8]+([p9] if p9 else [])+[p10,p11,p12,p13,p14,p15]
assemble(PAGES,len(PAGES),'hk.html',CSSH+globals().get('CSSG',''))
