# 12 GOC CHUP CHECK-IN – 2 trang, anh nguoi that tu Pinterest
GOC=[
('nha-tho','Nhà thờ đá','Giữa sân lát đá, lùi xa 10 m; người chụp hạ máy ngang hông để lấy trọn tháp chuông.','7–8 giờ sáng, sân còn vắng.','Bước chéo qua khung hình; áo đỏ, xanh lá nổi bật trên nền đá xám.'),
('sun-plaza','Sun Plaza – mái vòm đồng hồ','Giữa quảng trường, đối diện cửa vòm; người chụp ngồi thấp, góc rộng.','8–9 giờ sáng hoặc tối khi lên đèn.','Áo dạ, khăn len tông kem – nâu; đợi xe điện rời cửa rồi bấm.'),
('ho','Hồ Sa Pa','Lan can bờ hồ phía đối diện phố, để mặt hồ in bóng thị trấn.','Sáng sớm nước lặng, hoặc 17–17:30 hoàng hôn.','Tựa lan can, nghiêng người nhìn ra hồ; cành cây làm tiền cảnh.'),
('cot-moc','Cột mốc 3.143 m – đỉnh Fansipan','Cạnh cột mốc inox; người chụp đứng thấp, chếch 45°.','9–11 giờ, trước khi mây kéo lên.','Có thể xếp hàng 15–30 phút: nghĩ dáng trước. Áo khoác sáng màu.'),
('dai-tuong','Đại tượng Phật trên biển mây','Lan can lối bậc lên đỉnh, nhìn xuống Đại tượng Phật A Di Đà.','8–10 giờ sáng, khi biển mây còn phủ.','Quay lưng, đội nón lá, áo trơn màu trầm; để tượng Phật nằm ở 1/3 khung hình.'),
('cabin','Cabin cáp treo Fansipan','Ghế sát vách kính, quay về phía thung lũng Mường Hoa.','Chuyến sớm 7:30–8:30, ít người.','Tắt flash để kính không lóa; ngồi nghiêng, tay vịn thành ghế.'),
('ban-tay','Bàn tay khổng lồ – Moana','Đứng trong lòng bàn tay; người chụp ở chân bậc, lùi xa.','Khoảng 1 giờ trước hoàng hôn.','Váy xòe cho gió thổi. Khu này bán vé và cho thuê váy: hỏi giá trước.'),
('guong','Gương trời & đàn piano – Moana','Ngồi bên đàn giữa mặt gương; người chụp hạ máy sát mặt nước.','Trời trong, ít gió để mặt gương phẳng.','Váy trắng, tóc xõa; chụp dọc để lấy trọn bóng phản chiếu.'),
('cat-cat','Bản Cát Cát – váy H\'Mông','Bậc đá đầu bản, phía sau là nhà gỗ và núi.','8–9 giờ sáng, trước khi đoàn khách đến.','Thuê váy ngay trong bản; xoay người cho váy xòe, chụp liên tiếp.'),
('thac','Thác trong bản Cát Cát','Lan can gỗ cạnh thác, cuối đường đi bộ.','Buổi sáng, nắng xiên làm hơi nước sáng lên.','Váy đỏ nổi trên nền thác trắng. Đá trơn: mang giày bám.'),
('o-quy-ho','Đèo Ô Quy Hồ','Lan can các điểm dừng trên đèo, phía sau là dãy Hoàng Liên.','Sáng sớm săn mây, hoặc 16–17 giờ hoàng hôn.','Gió rất to: buộc tóc, khăn bandana, kính râm cho ảnh cá tính.'),
('cafe','Cà phê ban công nhìn thung lũng','Ghế lười sát lan can, khung lấy cả núi và ruộng.','9–10 giờ, khi mây vừa tan.','Gọi đồ uống rồi chụp; dáng nằm thư giãn, áo len rộng.'),
]
def gcard(k,g):
    f,t,a,b,c=g
    return f'''<div class="gk"><div class="gph"><img src="{im('ck-'+f)}"><span class="gnum">{k:02d}</span></div>
<div class="gtx"><h3>{t}</h3><p><b>Đứng ở đâu</b>{a}</p><p><b>Giờ đẹp</b>{b}</p><p><b>Mẹo</b>{c}</p></div></div>'''
def gpage(part,dark):
    cards=''.join(gcard(k,GOC[k-1]) for k in range(part*6+1,part*6+7))
    fg='#fff' if dark else N
    return f'''<section class="pg" style="background:{N if dark else P}">
<div class="abs" style="left:100px;top:56px;color:{fg};width:1720px;display:flex;align-items:flex-end;justify-content:space-between">
<div><div class="kick" style="color:{Y if dark else R}">ẢNH THẬT CỦA DU KHÁCH · LƯU LẠI MÀ CHỤP</div><div style="font-family:Anton;font-size:96px;letter-spacing:3px;line-height:1.05">12 GÓC CHỤP CHECK-IN <span class="script" style="font-family:'Dancing Script';font-size:84px;color:{Y if dark else G};letter-spacing:0">phần {part+1}</span></div></div>
<div style="font-size:20px;opacity:.75;text-align:right;max-width:430px;line-height:1.45">Ảnh minh họa sưu tầm từ Pinterest, bản quyền thuộc người chụp.<br>Giờ đẹp chung: 6–8 giờ sáng và 16–17:30 chiều.</div></div>
<div class="abs gks" style="left:100px;top:250px;width:1720px">{cards}</div>
{foot(8,dark)}</section>'''
p8=gpage(0,True)+gpage(1,False)
CSSG='''
.gks{display:grid;grid-template-columns:repeat(3,1fr);gap:26px 30px}
.gk{display:flex;height:362px;background:#FFFDF6;border-radius:18px;overflow:hidden;box-shadow:0 10px 26px rgba(0,0,0,.18)}
.gph{position:relative;width:272px;flex:none}.gph img{width:100%;height:100%;object-fit:cover;display:block}
.gnum{position:absolute;left:12px;top:12px;font-family:Anton;font-size:30px;color:#fff;background:#A6492F;border-radius:50%;width:56px;height:56px;display:flex;align-items:center;justify-content:center;box-shadow:0 3px 8px rgba(0,0,0,.3)}
.gtx{padding:18px 20px 14px 20px;color:#13254D}
.gtx h3{font-family:'Playfair Display';font-size:25px;line-height:1.15;margin:0 0 10px;color:#13254D}
.gtx p{font-size:16.5px;line-height:1.38;margin:0 0 8px}
.gtx b{display:block;font-size:13px;letter-spacing:2px;text-transform:uppercase;color:#176B50;margin-bottom:1px}
'''
CSS+=CSSG
