_src=open('goc.py').read().split('p8=gpage')[0]
exec(_src)
exec(open('goc.py').read().split("CSSG='''")[0].split('p8=gpage')[0])
CSSG=open('goc.py').read().split("CSSG='''")[1].split("'''")[0]
GV=[('vn-phoco1','Phố dù giấy – Lệ Giang','Giữa con phố treo ô giấy, người chụp đứng thấp chếch lên.','Sáng sớm trước 9 giờ, phố còn vắng.','Váy trơn màu tối để nổi trên nền ô sặc sỡ.'),
('vn-phoco2','Phố cổ Lệ Giang – váy xoè','Đoạn phố thẳng có mái hiên gỗ hai bên.','Sáng sớm hoặc lúc lên đèn.','Váy hoa màu nóng, xoay người để váy bay.'),
('vn-phoco3','Hiên nhà gỗ – Lệ Giang','Dọc hiên quán gỗ, đèn lồng treo phía trên.','Chiều muộn, ánh vàng.','Váy dài sáng màu, nhìn ra xa.'),
('vn-daly','Phố chính cổ thành Đại Lý','Giữa phố đá, hướng về lầu cổng thành.','Chạng vạng khi đèn vừa bật.','Bước đi tự nhiên, người chụp ở phía sau.'),
('vn-lamnguyet','Lối gỗ Lam Nguyệt Cốc','Ngồi trên lối gỗ cạnh dòng thác bậc.','Ngày nắng, nước xanh nhất.','Áo khoác ấm màu đậm nổi trên nền nước xanh.'),
('vn-songlang','Bệ ngắm hồ Nhĩ Hải','Các quán có bệ nước sát hồ quanh Song Lang.','Bình minh, mặt trời lên sau núi.','Ngồi quay lưng, chụp ngược sáng.')]
def gpv(cards,title,sub,dark):
    c=''.join(gcard(k,g) for k,g in enumerate(cards,1))
    fg='#fff' if dark else N
    return f'''<section class="pg" style="background:{N if dark else P}">
<div class="abs" style="left:100px;top:56px;color:{fg};width:1720px;display:flex;align-items:flex-end;justify-content:space-between">
<div><div class="kick" style="color:{Y if dark else R}">ẢNH THẬT CỦA DU KHÁCH · LƯU LẠI MÀ CHỤP</div><div style="font-family:Anton;font-size:96px;letter-spacing:3px;line-height:1.05">{title} <span style="font-family:'Dancing Script';font-size:84px;color:{Y if dark else G};letter-spacing:0">{sub}</span></div></div>
<div style="font-size:20px;opacity:.75;text-align:right;max-width:430px;line-height:1.45">Ảnh minh họa sưu tầm từ Pinterest, bản quyền thuộc người chụp.</div></div>
<div class="abs gks" style="left:100px;top:250px;width:1720px">{c}</div>
{foot(9,dark)}</section>'''
p9=gpv(GV,'6 GÓC CHECK-IN','Vân Nam',True)
