# Cac trang gia tri them: 12 thang, cach di, hanh ly, troi mu
# (chay ben trong build.py bang exec, dung chung ham va mau)

# ---------- A. SA PA 12 THANG
TH=[('1','6–13°','Rét đậm, có năm có băng tuyết','#7FA7C9','❄'),('2','8–15°','Hoa đào, hoa mận nở; Tết','#E58AA0','✿'),('3','11–19°','Hoa lê trắng, đỗ quyên','#E58AA0','✿'),
('4','14–22°','Trời dịu, dễ đi bộ','#8DB255','☀'),('5','16–24°','Mùa nước đổ trên ruộng','#5FB3D6','≈'),('6','18–24°','Nước đổ, mạ xanh','#5FB3D6','≈'),
('7','18–24°','Mưa nhiều, lúa xanh','#7d8a99','☂'),('8','18–24°','Lúa bắt đầu chín cuối tháng','#C9B64A','☂'),('9','16–23°','Lúa chín vàng, đẹp nhất','#D9A93A','★'),
('10','13–20°','Trời trong, săn mây','#D9A93A','★'),('11','10–17°','Se lạnh, ít mưa','#8DB255','☀'),('12','7–14°','Lạnh, có thể có băng','#7FA7C9','❄')]
th=''.join(f'<div class="mo" style="border-top:10px solid {c}"><div class="mt"><b>T{m}</b><span style="color:{c}">{ic}</span></div><div class="te">{t}</div><p>{d}</p>{"<em>NÊN ĐI</em>" if ic=="★" else ""}</div>' for m,t,d,c,ic in TH)
pA=f'''<section class="pg">
<div class="abs" style="left:100px;top:66px"><div class="kick" style="color:{G}">CHỌN THÁNG ĐỂ ĐI</div><h1 class="h1" style="font-size:96px">Sa Pa <span class="script" style="font-size:104px;color:{R};font-weight:700">12 tháng</span></h1></div>
<div class="abs" style="right:100px;top:96px;width:620px;font-size:23px;line-height:1.45;color:#42506b">Mỗi tháng Sa Pa một vẻ. Nhiệt độ là mức thấp nhất – cao nhất trung bình ở thị trấn; trên đỉnh Fansipan lạnh hơn 8–10°C.</div>
<div class="abs mos" style="left:100px;top:290px;width:1720px">{th}</div>
<div class="abs" style="left:100px;top:930px;display:flex;gap:36px;font-size:21px;color:#42506b">
<span><b style="color:#D9A93A">★</b> Đẹp nhất</span><span><b style="color:#E58AA0">✿</b> Mùa hoa</span><span><b style="color:#5FB3D6">≈</b> Mùa nước đổ</span><span><b style="color:#7d8a99">☂</b> Mưa nhiều</span><span><b style="color:#7FA7C9">❄</b> Rất lạnh</span><span style="opacity:.75">Số liệu tham khảo, thời tiết mỗi năm mỗi khác.</span></div>
{foot(0)}</section>'''

# ---------- B. CACH DI
ICB='<svg width="54" height="54" viewBox="0 0 48 48"><rect x="6" y="10" width="36" height="24" rx="5" fill="{c}"/><rect x="10" y="14" width="12" height="8" rx="2" fill="#fff"/><rect x="26" y="14" width="12" height="8" rx="2" fill="#fff"/><circle cx="15" cy="36" r="4" fill="#13254D"/><circle cx="33" cy="36" r="4" fill="#13254D"/></svg>'
ICT='<svg width="54" height="54" viewBox="0 0 48 48"><rect x="10" y="6" width="28" height="30" rx="6" fill="{c}"/><rect x="14" y="11" width="20" height="10" rx="2" fill="#fff"/><circle cx="17" cy="29" r="3" fill="#fff"/><circle cx="31" cy="29" r="3" fill="#fff"/><path d="M14 38 L10 44 M34 38 L38 44" stroke="#13254D" stroke-width="3"/></svg>'
ICC='<svg width="54" height="54" viewBox="0 0 48 48"><path d="M6 30 L10 18 Q12 14 16 14 L32 14 Q36 14 38 18 L42 30 Z" fill="{c}"/><rect x="4" y="28" width="40" height="8" rx="3" fill="{c}"/><rect x="14" y="18" width="20" height="8" rx="2" fill="#fff"/><circle cx="13" cy="37" r="4" fill="#13254D"/><circle cx="35" cy="37" r="4" fill="#13254D"/></svg>'
CD=[(ICB.format(c=R),'Xe giường nằm','Hà Nội → Sa Pa','5–6 giờ','300.000–550.000đ / chiều','Rẻ, nhiều chuyến đêm và ngày, xe đón ở bến hoặc phố cổ. Tiện nhất cho đa số.'),
(ICT.format(c=G),'Tàu đêm + xe','Hà Nội → Lào Cai → Sa Pa','~8 giờ tàu + 1 giờ xe','Hỏi giá tại ga hoặc đại lý','Ngủ trên tàu, sáng tới ga Lào Cai rồi đi xe 35 km lên Sa Pa.'),
(ICC.format(c=N),'Ô tô riêng','Đón tận nơi','5–6 giờ','từ 2.160.000đ / chiều','Hợp gia đình, nhóm 4–7 người, có người già, trẻ nhỏ. Dừng nghỉ tuỳ ý.')]
cd=''.join(f'<div class="cd"><div class="ci">{i}</div><h3>{t}</h3><div class="cr">{r}</div><div class="cg"><span>◷ {g}</span><span>₫ {p}</span></div><p>{d}</p></div>' for i,t,r,g,p,d in CD)
pB=f'''<section class="pg" style="background:{C}">
<div class="abs" style="left:100px;top:66px"><div class="kick" style="color:{G}">TỪ HÀ NỘI LÊN SA PA</div><h1 class="h1" style="font-size:96px">Đi thế nào <span class="script" style="font-size:104px;color:{R};font-weight:700">cho khỏe?</span></h1></div>
<svg class="abs" style="left:100px;top:270px" width="1720" height="110" viewBox="0 0 1720 110">
<path d="M40,60 C400,10 700,100 1040,55 S1500,30 1680,60" fill="none" stroke="{N}" stroke-width="4" stroke-dasharray="3 12" stroke-linecap="round"/>
<circle cx="40" cy="60" r="16" fill="{N}"/><circle cx="1040" cy="55" r="16" fill="{G}"/><circle cx="1680" cy="60" r="20" fill="{R}"/></svg>
<div class="abs rt" style="left:150px;top:352px">HÀ NỘI</div><div class="abs rt" style="left:1040px;top:346px;color:{G}">TP. LÀO CAI <i>~300 km · cửa khẩu Hà Khẩu</i></div><div class="abs rt" style="left:1700px;top:352px;color:{R}">SA PA <i>+35 km</i></div>
<div class="abs cds" style="left:100px;top:440px;width:1720px">{cd}</div>
<div class="abs tip" style="left:100px;top:860px;width:1180px">Mẹo: chọn xe sáng để ngắm đường cao tốc, xe đêm để tiết kiệm một đêm phòng. Đường đèo lên Sa Pa dễ say xe: ngồi hàng đầu, ăn nhẹ trước khi đi.</div>
{foot(0)}</section>'''

# ---------- C. HANH LY
def ckl(title,col,items): return f'<div class="hl"><h3 style="background:{col}">{title}</h3>{"".join(f"<p><u></u>{x}</p>" for x in items)}</div>'
pC=f'''<section class="pg">
<img class="abs" src="{im('ham-rong-4')}" style="right:0;top:0;width:620px;height:1080px;object-fit:cover">
<div class="abs" style="right:0;top:0;width:620px;height:1080px;background:linear-gradient(90deg,{P} 0,rgba(251,247,236,0) 30%)"></div>
<div class="abs" style="left:100px;top:66px"><div class="kick" style="color:{G}">IN RA, ĐÁNH DẤU KHI XẾP ĐỒ</div><h1 class="h1" style="font-size:96px">Mang gì <span class="script" style="font-size:104px;color:{R};font-weight:700">theo?</span></h1></div>
<div class="abs hls" style="left:100px;top:270px;width:1240px">
{ckl('Quần áo',N,['Áo khoác gió, áo giữ nhiệt','Áo mưa mỏng hoặc ô gấp','Giày đế bám, đã đi quen','Tất dày, khăn, mũ len (tháng 11–3)','Một bộ đẹp để chụp ảnh'])}
{ckl('Giấy tờ & tiền',G,['CCCD / hộ chiếu','Vé xe, vé tàu, xác nhận phòng','Tiền mặt mệnh giá nhỏ','Thẻ ngân hàng, ứng dụng chuyển khoản','Mã giảm giá SAPA10'])}
{ckl('Đồ dùng',R,['Sạc dự phòng (trời lạnh pin tụt nhanh)','Kem chống nắng, son dưỡng','Thuốc say xe, thuốc cảm','Túi chống nước cho điện thoại','Chai nước, ít đồ ăn nhẹ'])}
{ckl('Nếu đi trekking',"#8a6b4a",['Gậy trekking hoặc gậy tre','Ba lô nhỏ 15–20 lít','Băng cá nhân, xịt côn trùng','Áo đổi phòng khi ướt','Túi đựng rác mang về'])}
</div>
{foot(0)}</section>'''

# ---------- D. TROI MU
PB=[('Bản Cát Cát','Đi bộ trong bản, sương còn làm ảnh đẹp hơn.'),('Tắm lá thuốc người Dao','Ấm người, thư giãn sau ngày lạnh (Tả Phìn, Tả Van).'),('Lẩu cá hồi, thắng cố','Ngồi quán ấm, ăn món nóng đặc trưng.'),
('Chợ Sa Pa','Xem đặc sản, thổ cẩm, mua quà.'),('Cà phê nhìn thung lũng','Chờ mây tan, nhiều khi chỉ 1–2 giờ là quang.'),('Nhà thờ đá trong sương','Kiểu ảnh khó có ngày nắng.')]
pb=''.join(f'<div class="pb">{num(i+1,46,G)}<div><b>{a}</b><span>{b}</span></div></div>' for i,(a,b) in enumerate(PB))
pD=f'''<section class="pg" style="background:{N}">
<img class="bg" src="{im('ho-sa-pa-7')}" style="filter:brightness(.55) saturate(.8)">
<div class="abs" style="left:100px;top:66px;color:#fff"><div class="kick" style="color:{Y}">KẾ HOẠCH B</div><div style="font-family:Anton;font-size:130px;line-height:1.05;letter-spacing:3px">TRỜI MÙ, MƯA?</div><div class="script" style="font-size:72px;color:{Y};margin-top:-6px">vẫn có cách vui</div></div>
<div class="abs pbs" style="left:100px;top:420px;width:980px">{pb}</div>
<div class="abs frame" style="right:100px;top:120px;width:640px">
<h3>Trước khi lên Fansipan</h3>
<div class="fr"><b>Xem trời</b><span>Sáng sớm nhìn lên núi; mây phủ kín thì hỏi quầy vé có thấy đỉnh không.</span></div>
<div class="fr"><b>Đổi ngày</b><span>Lịch 3 ngày nên để Fansipan vào ngày giữa, dễ lùi một hôm.</span></div>
<div class="fr"><b>Biển mây</b><span>Hay có sau mưa và vào sáng sớm. Trời mù dưới thị trấn đôi khi lại nắng trên đỉnh.</span></div>
<h3 style="margin-top:22px;font-size:40px">Số khẩn cấp</h3>
<div class="sos"><span><b>112</b>Cứu nạn</span><span><b>113</b>Công an</span><span><b>114</b>Cứu hoả</span><span><b>115</b>Cấp cứu</span></div>
</div>
{foot(0,True)}</section>'''

CSS+=f'''
.mos{{display:grid;grid-template-columns:repeat(6,1fr);gap:22px}} .mo{{background:#fff;border-radius:18px;padding:16px 18px 18px;box-shadow:0 6px 18px rgba(19,37,77,.12);position:relative;min-height:290px}}
.mt{{display:flex;justify-content:space-between;align-items:center}} .mt b{{font-family:Anton;font-size:46px;color:{N};font-weight:400}} .mt span{{font-size:40px}}
.te{{font-family:'Playfair Display';font-size:34px;font-weight:700;color:{N};margin:2px 0 6px}} .mo p{{font-size:21px;line-height:1.35;color:#42506b}}
.mo em{{position:absolute;right:14px;bottom:14px;font-style:normal;background:#D9A93A;color:#fff;font-size:15px;font-weight:700;letter-spacing:2px;padding:4px 10px;border-radius:20px}}
.rt{{font-family:Anton;font-size:32px;letter-spacing:3px;color:{N};white-space:nowrap;transform:translateX(-50%)}} .rt i{{display:block;font-family:'Be Vietnam Pro';font-style:normal;font-size:18px;letter-spacing:0;text-align:center;opacity:.8}}
.cds{{display:grid;grid-template-columns:repeat(3,1fr);gap:40px}} .cd{{background:#fff;border-radius:26px;padding:30px 34px;box-shadow:0 10px 28px rgba(19,37,77,.14)}}
.cd h3{{font-family:'Playfair Display';font-size:40px;margin-top:10px}} .cr{{font-size:22px;color:{G};font-weight:700;margin-top:2px}}
.cg{{display:flex;flex-direction:column;gap:6px;margin:16px 0;padding:14px 0;border-top:2px dashed #d9c9a3;border-bottom:2px dashed #d9c9a3}} .cg span{{font-size:23px;font-weight:600}}
.cd p{{font-size:22px;line-height:1.45;color:#42506b}}
.hls{{display:grid;grid-template-columns:1fr 1fr;gap:28px 34px}} .hl{{background:#fff;border-radius:22px;overflow:hidden;box-shadow:0 8px 22px rgba(19,37,77,.12);padding-bottom:12px}}
.hl h3{{color:#fff;font-size:27px;letter-spacing:2px;padding:12px 26px;margin-bottom:6px}} .hl p{{font-size:22px;padding:6px 26px 6px 66px;position:relative;line-height:1.3}}
.hl u{{position:absolute;left:28px;top:8px;width:22px;height:22px;border:2.5px solid {N};border-radius:5px}}
.pbs{{display:grid;grid-template-columns:1fr 1fr;gap:20px 28px}} .pb{{display:flex;gap:16px;align-items:flex-start;background:rgba(251,247,236,.94);border-radius:18px;padding:18px 20px}}
.pb b{{display:block;font-size:26px;color:{N}}} .pb div span{{font-size:21px;line-height:1.35;color:#42506b}}
.sos{{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:6px}} .sos span{{text-align:center;font-size:18px;background:{N};color:#fff;border-radius:12px;padding:10px 4px}} .sos b{{display:block;font-family:Anton;font-size:40px;font-weight:400;color:{Y}}}
'''
