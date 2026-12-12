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

