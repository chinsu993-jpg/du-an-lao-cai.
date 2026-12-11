# Dựng cẩm nang tuyến Trung Quốc: python3 gen_tq.py prep|build <hk|vn>
import json, os, sys, html, re, math, random, shutil
GOC = os.path.dirname(os.path.abspath(__file__))
E = html.escape
CSS = open(os.path.join(GOC, 'deck', 'project', 'deck.css'), encoding='utf-8').read() + """
.tq .ten { border-color: #13254D; }
.giay { display: flex; gap: 32px; margin-top: 30px; }
.giay .the ul { font-size: 24px; }
.cot2 { display: flex; gap: 40px; margin-top: 24px; }
.cot2 p { font-size: 24px; line-height: 1.5; color: #3F4962; flex: 1; }
"""
T1 = json.load(open(os.path.join(GOC, 'tq.json')))
T2 = json.load(open(os.path.join(GOC, 'tq2.json')))
META = json.load(open(os.path.join(GOC, 'tq', 'meta.json')))
TRAM = {t['id']: t for t in T1['tqTram']}
DIEMTQ = {d['id']: d for d in T2['tqDiem']}
NOI = {(n['tu'], n['den']): n for n in T2['tqNoi']}
TU_CK = T2['tqTuCuaKhau']
NAVY, GREEN, GOLD, EARTH = '#13254D', '#176B50', '#DDB877', '#A6492F'

ND = {  # nội dung từng điểm: tom, goc, luuy, dilai, ảnh a, ảnh b
 'cua-khau': dict(a='cua-khau-1', b='cua-khau-0', tom='Điểm bắt đầu của mọi chuyến. Làm thủ tục ở cửa khẩu quốc tế Lào Cai rồi đi bộ qua cầu Hồ Kiều, bên kia sông Nậm Thi là Hà Khẩu.',
   goc=['Cổng cửa khẩu chụp chính diện từ quảng trường', 'Từ bờ sông nhìn sang dãy nhà bên Hà Khẩu', 'Phố chợ biên với biển hiệu hai thứ tiếng'],
   luuy=['Không chụp ảnh, quay phim trong khu làm thủ tục và nơi có biển cấm', 'Dịp lễ có thể phải xếp hàng nhiều giờ, nên đi sớm', 'Hỏi trước giờ đóng cửa khẩu trong ngày để kịp quay về'],
   dilai='Từ ga Lào Cai tới cửa khẩu chỉ vài phút đi xe. Từ Sa Pa xuống mất chừng một giờ.'),
 'nam-ho': dict(a='nam-ho-0', b='nam-ho-2', tom='Hồ giữa lòng thành phố Mông Tự, có cầu đá và đình nhỏ trên mặt nước. Người dân ra đây đi bộ mỗi tối.',
   goc=['Cầu vòm trắng soi bóng nước lúc sáng sớm', 'Đình giữa hồ chụp từ bờ đối diện', 'Lối đi ven hồ dưới hàng cây'],
   luuy=['Trưa nắng gắt, nên đi sáng sớm hoặc chiều muộn', 'Bún qua cầu có nước dùng rất nóng dù không bốc khói, để ý khi cho trẻ ăn'],
   dilai='Ô tô từ Hà Khẩu lên Mông Tự khoảng 148 km.'),
 'bich-sac': dict(a='bich-sac-1', b='bich-sac-0', tom='Nhà ga thời Pháp trên tuyến đường sắt Điền – Việt. Tường vàng, mái ngói đỏ, đường ray khổ hẹp vẫn còn nguyên.',
   goc=['Chụp dọc đường ray, lấy nhà ga vàng hai bên', 'Hiên nhà ga với hàng cột và cửa chớp cũ', 'Chụp chéo dọc sân ga để thấy chiều sâu'],
   luuy=['Chỉ bước xuống đường ray ở nơi được phép và theo hướng dẫn tại chỗ', 'Giữa trưa ít bóng râm, mang mũ và nước', 'Cuối tuần đông đoàn chụp ảnh, đi sớm sẽ vắng hơn'],
   dilai='Cách hồ Nam Hồ khoảng 15 km, đi ô tô.'),
 'trieu-duong': dict(a='trieu-duong-0', b='trieu-duong-3', tom='Cổng thành phía đông của cổ thành Kiến Thủy, tường đỏ và ba tầng mái. Buổi tối lên đèn, quảng trường phía trước rất đông vui.',
   goc=['Chính diện từ quảng trường, lấy trọn ba tầng mái', 'Góc chéo dưới chân tường đỏ, người đứng nhỏ', 'Buổi tối khi lầu lên đèn vàng'],
   luuy=['Quảng trường rộng, ít bóng râm vào buổi trưa', 'Tối cuối tuần đông, giữ trẻ nhỏ sát bên mình'],
   dilai='Nằm ngay cửa đông cổ thành, đi bộ được từ hầu hết khách sạn trong thành.'),
 'van-mieu': dict(a='van-mieu-0', b='van-mieu-1', tom='Một văn miếu lớn với nhiều lớp cổng, hồ nước và cây cổ thụ. Không gian yên tĩnh, hợp để đi chậm.',
   goc=['Cổng tròn trên tường đỏ, người đứng trong khung cổng', 'Mái ngói cong chụp từ dưới lên', 'Hồ nước phía trước lúc sáng sớm'],
   luuy=['Có thu vé vào cửa, hỏi giá tại quầy', 'Giữ yên lặng ở khu thờ, không trèo lên bệ đá'],
   dilai='Cách Triều Dương Lâu khoảng 2,4 km, đi bộ trong cổ thành hoặc xe điện.'),
 'song-long': dict(a='song-long-0', b='song-long-0', tom='Cầu đá mười bảy nhịp nằm ngoài cổ thành, giữa cầu có lầu ba tầng. Hoàng hôn là lúc đẹp nhất.',
   goc=['Đứng trên mặt cầu lát đá, nhìn về lầu giữa cầu', 'Từ bờ sông chụp ngang để thấy đủ các nhịp', 'Hoàng hôn, khi cầu in bóng xuống nước'],
   luuy=['Mặt cầu đá đã mòn, trơn khi mưa', 'Chiều muộn đông người chờ hoàng hôn, đến sớm để có chỗ đứng'],
   dilai='Cách cổ thành khoảng 5,5 km, đi ô tô hoặc taxi.'),
 'doan-son': dict(a='doan-son-0', b='doan-son-3', tom='Làng cổ còn nhiều ngôi nhà của các gia đình buôn bán khá giả ngày xưa: cổng làng, ngõ đá và sân trong chạm gỗ.',
   goc=['Cổng làng mái cong, chụp từ ngoài vào', 'Ngõ đá hẹp giữa hai dãy tường cũ', 'Sân trong nhà cổ với cửa gỗ chạm'],
   luuy=['Làng vẫn có người ở, xin phép trước khi vào sân nhà dân', 'Có thu vé tham quan, hỏi giá tại cổng', 'Đường lát đá gồ ghề, nên đi giày đế mềm'],
   dilai='Cách cổ thành Kiến Thủy khoảng 17 km, đi ô tô.'),
 'thach-lam': dict(a='thach-lam-0', b='thach-lam-2', tom='Rừng đá vôi dựng đứng, di sản thiên nhiên thế giới. Lối đi len giữa những khối đá cao quá đầu người.',
   goc=['Từ đài ngắm cảnh nhìn xuống cả biển đá', 'Lối đi hẹp giữa hai vách đá, người nhỏ trong khung', 'Cổng đá tự nhiên trên bãi cỏ'],
   luuy=['Khu rất rộng và dễ lạc, nên đi cùng đoàn', 'Nhiều bậc đá lên xuống, người lớn tuổi nên chọn tuyến ngắn', 'Nắng gắt, ít bóng râm: mang mũ, nước và kem chống nắng'],
   dilai='Cách trung tâm Côn Minh khoảng 90 km. Đi và về gần trọn một ngày.'),
 'thuy-ho': dict(a='thuy-ho-1', b='thuy-ho-3', tom='Công viên hồ giữa trung tâm Côn Minh, có cầu đá và đình mái cong treo đèn lồng. Mùa đông chim mòng biển bay về.',
   goc=['Đình mái cong với dãy đèn lồng đỏ', 'Cầu đá trắng nhìn ngang mặt hồ', 'Mùa đông: chim mòng biển bay quanh lan can'],
   luuy=['Chỉ cho chim ăn bằng thức ăn bán tại chỗ nếu được phép', 'Sáng sớm vắng và nhiều người tập thể dục, không khí rất địa phương'],
   dilai='Ngay trung tâm thành phố, đi bộ hoặc taxi từ khách sạn.'),
 'dien-tri': dict(a='dien-tri-1', b='dien-tri-4', tom='Hồ lớn nhất Vân Nam. Ở công viên Hải Canh có con đê dài nhìn sang núi Tây Sơn, mùa đông rợp chim mòng biển.',
   goc=['Trên đê, chim bay ngang tầm mắt', 'Hoàng hôn nhìn sang dãy núi bên kia hồ', 'Chụp thấp sát mặt nước để lấy bầy chim'],
   luuy=['Gió hồ mạnh và lạnh vào mùa đông, mang áo khoác', 'Chim mòng biển chỉ có khoảng tháng 11 đến tháng 3', 'Giữ đồ ăn và điện thoại chắc tay khi chim sà xuống'],
   dilai='Cách trung tâm Côn Minh khoảng 15 km, đi ô tô.'),
 'kieu-tu': dict(a='kieu-tu-0', b='kieu-tu-1', tom='Núi tuyết gần Côn Minh nhất. Mùa đông có tuyết phủ, mùa xuân có hoa đỗ quyên trên sườn núi.',
   goc=['Lối đi lát gỗ giữa rừng phủ tuyết', 'Toàn cảnh dãy núi trắng từ điểm ngắm', 'Cận cảnh băng bám trên cành cây'],
   luuy=['Độ cao trên 4.000 m ở khu đỉnh: đi chậm, người có bệnh tim, huyết áp nên hỏi bác sĩ', 'Có tuyết hay không tuỳ thời tiết từng tuần, hỏi trước khi đi', 'Đường trơn khi có băng, cần giày bám và găng tay'],
   dilai='Cách trung tâm Côn Minh khoảng 167 km, phải dành riêng một ngày.'),
 'co-thanh': dict(a='co-thanh-0', b='co-thanh-2', tom='Cổ thành của người Bạch nằm giữa núi Thương Sơn và hồ Nhĩ Hải. Cổng thành, phố lát đá và những dãy nhà tường trắng.',
   goc=['Cổng thành chụp chính diện từ dưới lên', 'Buổi tối khi lầu cổng lên đèn', 'Phố lát đá nhìn về phía núi Thương Sơn'],
   luuy=['Phố đi bộ rất đông vào buổi tối, hẹn trước điểm gặp nếu lạc nhau', 'Hỏi giá trước khi ăn vặt và mua đồ lưu niệm'],
   dilai='Từ ga Đại Lý vào cổ thành bằng ô tô.'),
 'tam-thap': dict(a='tam-thap-1', b='tam-thap-2', tom='Ba ngọn tháp cổ của chùa Sùng Thánh, biểu tượng của Đại Lý, đứng trước nền núi Thương Sơn.',
   goc=['Chính diện từ quảng trường, đủ ba ngọn tháp', 'Bóng ba tháp soi xuống hồ nước phía sau', 'Từ trên cao trong chùa nhìn ngược về tháp và hồ Nhĩ Hải'],
   luuy=['Khuôn viên dốc dần lên núi và rất rộng, có xe điện nếu mỏi chân', 'Ảnh bóng tháp cần mặt nước lặng, đẹp nhất buổi sáng'],
   dilai='Cách cổ thành Đại Lý khoảng 3,3 km.'),
 'song-lang': dict(a='song-lang-1', b='song-lang-3', tom='Làng chài bên bờ đông hồ Nhĩ Hải, nước xanh và nhiều quán nhìn ra hồ. Đường ven hồ là cung đẹp nhất của Đại Lý.',
   goc=['Từ sân thượng quán nhìn xuống bán đảo', 'Đảo nhỏ có đình giữa mặt hồ', 'Đường ven hồ với xe đạp hoặc xe điện'],
   luuy=['Đi vòng qua đầu hồ mất khá lâu, tính đủ thời gian quay về', 'Nắng cao nguyên gắt dù trời mát, nhớ chống nắng', 'Không lội xuống hồ ở nơi có biển cấm'],
   dilai='Cách cổ thành khoảng 52 km vì phải vòng qua đầu hồ.'),
 'pho-co': dict(a='pho-co-2', b='pho-co-1', tom='Phố cổ của người Nạp Tây, di sản văn hoá thế giới. Mái ngói xám san sát, kênh nước chảy qua từng con ngõ.',
   goc=['Từ điểm cao nhìn xuống biển mái ngói', 'Hai guồng nước lớn ở đầu phố', 'Ngõ nhỏ ven kênh lúc sáng sớm khi còn vắng'],
   luuy=['Ngõ ngách như mê cung, lưu sẵn vị trí khách sạn trong điện thoại', 'Đường lát đá trơn khi mưa, vali kéo rất khó đi', 'Buổi tối khu quán bar ồn, chọn chỗ ở xa nếu cần yên tĩnh'],
   dilai='Từ ga Lệ Giang vào phố cổ bằng ô tô. Xe không vào được bên trong.'),
 'lam-nguyet': dict(a='lam-nguyet-4', b='lam-nguyet-3', tom='Thung lũng dưới chân núi tuyết Ngọc Long. Nước hồ xanh ngọc chảy qua các bậc đá vôi trắng.',
   goc=['Lối đi gỗ uốn quanh hồ xanh, núi phía sau', 'Thác bậc thang trắng chụp tốc độ chậm', 'Ngày trời trong: đỉnh tuyết soi xuống mặt hồ'],
   luuy=['Cáp treo Ngọc Long có thể đóng khi gió lớn, hỏi trước chính sách đổi hoặc hoàn', 'Độ cao trên 3.000 m, đi chậm và uống đủ nước', 'Nước xanh nhất khi trời nắng, sau mưa có thể đục'],
   dilai='Cách phố cổ Lệ Giang khoảng 37 km. Nên đi sớm vì cáp treo giới hạn lượt.'),
 'hac-long': dict(a='hac-long-2', b='hac-long-3', tom='Hồ nước ngay sát phố cổ. Ngày trời trong, núi tuyết Ngọc Long soi bóng xuống mặt hồ cùng cây cầu vòm.',
   goc=['Cầu vòm, lầu ngắm trăng và núi tuyết trong cùng một khung', 'Sáng sớm khi mặt hồ lặng như gương', 'Mùa thu với hàng cây ngả vàng quanh hồ'],
   luuy=['Chỉ thấy núi tuyết khi trời quang, buổi sáng cơ hội cao hơn', 'Mùa khô nước hồ có thể xuống thấp'],
   dilai='Cách phố cổ khoảng 2 km, đi bộ được.'),
 'tung-tan': dict(a='tung-tan-4', b='tung-tan-2', tom='Tu viện Phật giáo Tạng lớn nhất Vân Nam, nằm trên đồi nhìn xuống thị trấn và hồ nước phía trước.',
   goc=['Toàn cảnh tu viện từ bên kia hồ', 'Dãy bậc thang dẫn lên chính điện', 'Mái vàng trên nền trời xanh thẫm'],
   luuy=['Độ cao trên 3.000 m và nhiều bậc thang: đi thật chậm', 'Không chụp ảnh bên trong điện thờ, không chụp cận các vị sư khi chưa xin phép', 'Đi theo chiều kim đồng hồ và ăn mặc kín đáo'],
   dilai='Cách cổ trấn Độc Khắc Tông khoảng 8 km.'),
 'nap-pa': dict(a='nap-pa-2', b='nap-pa-0', tom='Thảo nguyên bên hồ theo mùa. Mùa hè cỏ xanh và ngựa thả, mùa thu cỏ ngả đỏ, mùa đông chim di cư về.',
   goc=['Đồng cỏ rộng với ngựa và bò yak', 'Mặt hồ phản chiếu dãy núi lúc chiều', 'Đường vòng quanh hồ nhìn từ trên đèo'],
   luuy=['Hỏi giá trước khi cưỡi ngựa hoặc chụp ảnh với bò yak', 'Gió lớn và nắng gắt, cần áo khoác và kính râm', 'Mùa khô hồ thu nhỏ, cảnh khác hẳn ảnh mùa mưa'],
   dilai='Cách cổ trấn khoảng 21 km, đi ô tô.'),
}

BO = {
 'hk': dict(tep='ha-khau', ten='Cẩm nang Hà Khẩu – Mông Tự – Kiến Thủy', chan='Trip Xin Chào · Cẩm nang Hà Khẩu – Kiến Thủy',
   h1='Sang Trung Quốc lần đầu qua cửa khẩu Lào Cai', dan='Hà Khẩu, Mông Tự, Kiến Thủy: bản đồ tuyến đi, giấy tờ cần chuẩn bị, bảy điểm đến với góc chụp và lưu ý thật.',
   bia='trieu-duong-2', bia_alt='Lầu Triều Dương tường đỏ ba tầng mái ở cổ thành Kiến Thủy',
   tuyen=['ha-khau', 'mong-tu', 'kien-thuy'], diem=['cua-khau', 'nam-ho', 'bich-sac', 'trieu-duong', 'van-mieu', 'song-long', 'doan-son'],
   ma='HAKHAU10', tour='Hà Khẩu – Mông Tự – Kiến Thủy', gia=(2400000, 2990000),
   ghi_tour='Ghép đoàn đón tại Lào Cai: 2 ngày 1 đêm đi Thứ Bảy, 3 ngày 2 đêm đi Thứ Sáu. Giá đối tác xác nhận ngày 09/12/2026.',
   loi='Bạn chưa có hộ chiếu vẫn có thể bắt đầu bằng tuyến biên giới này. Chúng tôi viết cuốn cẩm nang cho người lần đầu đưa cả nhà sang Trung Quốc, để bạn biết trước từng bước.',
   utm='cam-nang-ha-khau'),
 'vn': dict(tep='van-nam', ten='Cẩm nang khám phá Vân Nam', chan='Trip Xin Chào · Cẩm nang Vân Nam',
   h1='Vân Nam: chọn hành trình nào cho lần đầu', dan='Côn Minh, Đại Lý, Lệ Giang, Shangri-La: bản đồ tuyến đi từ Lào Cai, mười hai điểm đến với góc chụp và lưu ý thật.',
   bia='hac-long-0', bia_alt='Hồ Hắc Long Đàm ở Lệ Giang với lầu ngắm cảnh và núi tuyết Ngọc Long phía xa',
   tuyen=['ha-khau', 'con-minh', 'dai-ly', 'le-giang', 'shangri-la'], diem=['thach-lam', 'thuy-ho', 'dien-tri', 'kieu-tu', 'co-thanh', 'tam-thap', 'song-lang', 'pho-co', 'lam-nguyet', 'hac-long', 'tung-tan', 'nap-pa'],
   ma='VANNAM10', tour='Côn Minh – Núi tuyết Kiệu Tử, 4 ngày 3 đêm', gia=(6590000, 6990000),
   ghi_tour='Đón tại Lào Cai, khởi hành Thứ Năm hằng tuần. Giá đối tác xác nhận ngày 09/12/2026.',
   loi='Vân Nam rộng gấp nhiều lần Sa Pa và mỗi thành phố một vẻ. Cuốn cẩm nang này giúp bạn chọn được hành trình vừa sức cả nhà trước khi hỏi giá.',
   utm='cam-nang-van-nam'),
}
def tien(n): return f'{n:,}'.replace(',', '.') + ' đ'

def prep(key):
    b = BO[key]; up = os.path.join(GOC, 'up-' + key); os.makedirs(up, exist_ok=True)
    names = []
    def cp(src, name):
        shutil.copy(os.path.join(GOC, src), os.path.join(up, name)); names.append(name)
    cp(f'tq/{b["bia"]}.jpg', 'bia.jpg')
    for k in b['diem']:
        cp(f'tq/{ND[k]["a"]}.jpg', k + '-a.jpg')
        if ND[k]['b'] != ND[k]['a']: cp(f'tq/{ND[k]["b"]}.jpg', k + '-b.jpg')
    cp('up/vien.png', 'vien.png'); cp('up/vien-ngang.png', 'vien-ngang.png')
    import qrcode
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=16, border=2)
    q.add_data(f'https://tripxinchao.com/hoi.html?utm_source={b["utm"]}&utm_medium=qr&ma={b["ma"]}'); q.make()
    q.make_image(fill_color=(19, 37, 77), back_color=(255, 255, 255)).convert('RGB').save(os.path.join(up, 'qr.png')); names.append('qr.png')
    json.dump(names, open(os.path.join(GOC, f'names-{key}.json'), 'w'))
    print(json.dumps([{'name': n, 'path': os.path.join(up, n)} for n in names]))

def build(key):
    b = BO[key]
    names = json.load(open(os.path.join(GOC, f'names-{key}.json')))
    ids = json.load(open(os.path.join(GOC, f'ids-{key}.json')))
    assert len(names) == len(ids), (len(names), len(ids))
    A = {n.rsplit('.', 1)[0]: i for n, i in zip(names, ids)}
    EXT = {n.rsplit('.', 1)[0]: n for n in names}
    def I(n): return '/_blob/' + A[n]
    RA = os.path.join(GOC, 'deck-' + key, 'project'); os.makedirs(os.path.join(RA, 'slides'), exist_ok=True)
    SL = []
    def S(sid, cls, body, note=''):
        n = len(SL) + 1
        vien = '' if 'bia' in cls else f'<img class="vien" src="{I("vien")}" alt="">'
        ch = '' if 'bia' in cls else f'<div class="chan"><p>{b["chan"]}</p><p>{n:02d}</p></div>'
        a = f'\n<aside>{E(note)}</aside>' if note else ''
        SL.append((sid, f'<section id="{sid}" class="{cls}" lang="vi" data-transition="fade">\n{vien}\n{body}\n{ch}{a}\n</section>\n'))

    # ----- bản đồ tuyến -----
    W, H = 1080, 734
    tuyen = b['tuyen']
    doan = [NOI[(tuyen[i], tuyen[i + 1])] for i in range(len(tuyen) - 1)]
    pts = [p for d in doan for p in d['g']]
    tam = {t: (doan[i]['g'][0] if i < len(doan) else doan[-1]['g'][-1]) for i, t in enumerate(tuyen)}
    lon0, lon1 = min(p[0] for p in pts), max(p[0] for p in pts); lat0, lat1 = min(p[1] for p in pts), max(p[1] for p in pts)
    kc = math.cos(math.radians((lat0 + lat1) / 2))
    sc = min((W - 300) / ((lon1 - lon0) * kc), (H - 150) / (lat1 - lat0))
    ox = (W - (lon1 - lon0) * kc * sc) / 2 - 40; oy = (H - (lat1 - lat0) * sc) / 2
    def P(p): return (ox + (p[0] - lon0) * kc * sc, oy + (lat1 - p[1]) * sc)
    def nen():
        s = [f'<rect x="0" y="0" width="{W}" height="{H}" rx="10" fill="#F3EAD3"/>',
             f'<rect x="8" y="8" width="{W-16}" height="{H-16}" rx="6" fill="none" stroke="#DDB877" stroke-width="2" stroke-dasharray="2 9" stroke-linecap="round"/>']
        rnd = random.Random(7 if key == 'hk' else 11)
        rp = [P(p) for p in pts]
        dem = 0
        while dem < 26:
            x, y = rnd.uniform(40, W - 40), rnd.uniform(50, H - 40)
            if min((x - a) ** 2 + (y - c) ** 2 for a, c in rp) < 80 ** 2: continue
            dem += 1; r = rnd.uniform(26, 52)
            if dem % 3:
                s.append(f'<path d="M{x-r:.0f} {y+r*0.55:.0f} L{x:.0f} {y-r*0.75:.0f} L{x+r:.0f} {y+r*0.55:.0f} Z" fill="#CFE0D2" stroke="#176B50" stroke-width="2.5" stroke-linejoin="round"/>')
                s.append(f'<path d="M{x-r*0.28:.0f} {y-r*0.38:.0f} L{x:.0f} {y-r*0.75:.0f} L{x+r*0.3:.0f} {y-r*0.36:.0f} L{x+r*0.1:.0f} {y-r*0.28:.0f} L{x-r*0.08:.0f} {y-r*0.4:.0f} Z" fill="#FFFDF6" stroke="#176B50" stroke-width="1.5"/>')
            else:
                s.append(f'<path d="M{x:.0f} {y-16:.0f} l10 20 l-20 0 Z M{x:.0f} {y-6:.0f} l13 22 l-26 0 Z" fill="#176B50" opacity="0.55"/>')
        for i, d in enumerate(doan):
            path = 'M' + ' L'.join(f'{P(p)[0]:.0f} {P(p)[1]:.0f}' for p in d['g'])
            tau = key == 'vn' and i == 0 or (key == 'vn' and i in (1, 2))
            s.append(f'<path d="{path}" fill="none" stroke="#B9A07A" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>')
            s.append(f'<path d="{path}" fill="none" stroke="{"#13254D" if tau else "#FFFDF6"}" stroke-width="2.5" stroke-dasharray="{"6 10" if tau else "14 12"}" stroke-linecap="round"/>')
        # sông biên giới ở Hà Khẩu
        x, y = P(tam['ha-khau'])
        s.append(f'<path d="M{x-90:.0f} {y+2:.0f} q30 -18 60 0 t60 6 t60 -10 t50 14" fill="none" stroke="#6FA8C9" stroke-width="6" stroke-linecap="round"/>')
        s.append(f'<g transform="translate(70 {H-56})"><circle r="26" fill="#FFFDF6" stroke="#13254D" stroke-width="2"/><path d="M0 -20 L7 0 L0 20 L-7 0 Z" fill="#13254D"/><path d="M0 -20 L7 0 L-7 0 Z" fill="#A6492F"/></g>')
        return s
    def svg_chinh():
        s = nen()
        for t in tuyen:
            x, y = P(tam[t]); c = EARTH if t == 'ha-khau' else NAVY
            s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="15" fill="{c}" stroke="#DDB877" stroke-width="5"/>')
        return f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" aria-label="Bản đồ vẽ tay tuyến đi từ cửa khẩu Hà Khẩu qua {E(", ".join(TRAM[t]["ten"] for t in tuyen[1:]))}">' + ''.join(s) + '</svg>'
    def svg_vt(v, ten):
        s = nen()
        for t in tuyen:
            x, y = P(tam[t])
            if t != v: s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="12" fill="#8C93A6"/>')
        x, y = P(tam[v])
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="50" fill="#A6492F" opacity="0.22"/><circle cx="{x:.0f}" cy="{y:.0f}" r="24" fill="#A6492F" stroke="#DDB877" stroke-width="7"/>')
        return f'<svg viewBox="0 0 {W} {H}" width="412" height="280" aria-label="Vị trí {E(ten)} trên tuyến đi">' + ''.join(s) + '</svg>'

    DS = b['diem']; STT = {k: i + 1 for i, k in enumerate(DS)}
    theo_vung = {t: [k for k in DS if DIEMTQ[k]['v'] == t] for t in tuyen}

    # 1 bìa
    S('bia', 'bia', f'''<img class="nen" src="{I('bia')}" alt="{E(b['bia_alt'])}">
<div class="man"></div>
<div class="chu">
<p class="nhan">QUÀ TẶNG TỪ TRIP XIN CHÀO · CẨM NANG MIỄN PHÍ</p>
<h1 style="font-size:96px;">{E(b['h1'])}</h1>
<p class="dan">{E(b['dan'])}</p>
<p class="ghi">Cập nhật tháng 12/2026 · Trang cuối có voucher giảm 10%</p>
</div>
<img class="ngang" src="{I('vien-ngang')}" alt="">''')
    # 2 lời chào
    S('loi-chao', '', f'''<p class="nhan">XIN CHÀO BẠN</p>
<h2>Cuốn cẩm nang này dùng thế nào</h2>
<p class="dan">{E(b['loi'])}</p>
<div class="hang">
<div class="the"><p class="so">Bước 1</p><h3>Xem giấy tờ trước</h3><p>Trang 3 cho biết bạn cần giấy thông hành hay hộ chiếu. Đây là điều quyết định bạn đi được tới đâu.</p></div>
<div class="the xanh"><p class="so">Bước 2</p><h3>Xem bản đồ rồi lật trang</h3><p>Trang 5 là bản đồ tuyến đi. Mỗi điểm đánh số có một trang riêng với ảnh, góc chụp và lưu ý.</p></div>
<div class="the dat"><p class="so">Bước 3</p><h3>Nhận ưu đãi</h3><p>Cuối cuốn có giá tour đã xác nhận, voucher giảm 10% và mã QR để hỏi thêm.</p></div>
</div>''')
    # 3 giấy tờ
    S('giay-to', '', '''<p class="nhan">GIẤY TỜ</p>
<h2>Bạn đã có hộ chiếu chưa?</h2>
<div class="giay">
<div class="the dat"><p class="so">Chưa có hộ chiếu</p><h3>Tuyến biên giới, dùng giấy thông hành</h3><ul>
<li><b>Đi tới đâu:</b> Hà Khẩu. Với Mông Tự, Kiến Thủy, các nguồn chưa thống nhất, chúng tôi xác nhận với cơ quan xuất nhập cảnh trước khi nhận khách.</li>
<li><b>Làm ở đâu:</b> Phòng Quản lý xuất nhập cảnh, Công an tỉnh Lào Cai. Công ty lữ hành thường làm hộ.</li>
<li><b>Mang gì:</b> căn cước, ảnh thẻ. Trẻ em cần giấy khai sinh, mỗi bé một giấy riêng.</li>
<li><b>Mất bao lâu:</b> nguồn tham khảo ghi một đến ba ngày làm việc.</li></ul></div>
<div class="the cham"><p class="so" style="color:#13254D">Đã có hộ chiếu</p><h3>Tuyến đi sâu, cần thị thực đoàn</h3><ul>
<li><b>Đi tới đâu:</b> Côn Minh, Đại Lý, Lệ Giang, Shangri-La.</li>
<li><b>Hộ chiếu:</b> còn hạn từ 6 tháng. Ảnh trong hộ chiếu phải giống gương mặt hiện tại.</li>
<li><b>Thị thực:</b> công ty lữ hành xin thị thực đoàn. Vào và ra cùng đoàn, không tách đoàn.</li>
<li><b>Gửi hồ sơ:</b> nguồn tham khảo ghi trước ngày đi năm đến bảy ngày làm việc.</li></ul></div>
</div>
<p class="ghi">Thủ tục có thể đổi mà không báo trước, và cho qua hay không là quyền của cơ quan xuất nhập cảnh hai nước. Thông tin tra ngày 05/12/2026 từ nguồn tham khảo, chưa phải văn bản chính thức.</p>''')
    # 4 tiền, mạng, giờ
    S('tien-mang', '', '''<p class="nhan">BỐN ĐIỀU KHÁC Ở NHÀ</p>
<h2>Tiền, mạng, giờ giấc và ngôn ngữ</h2>
<div class="hang">
<div class="the"><h3>Tiền</h3><p>Bên đó dùng nhân dân tệ và rất quen thanh toán bằng quét mã. Khách lần đầu nên đổi sẵn tiền mặt mệnh giá nhỏ và hỏi đoàn về cách trả tiền.</p></div>
<div class="the xanh"><h3>Mạng</h3><p>Một số ứng dụng quen dùng ở Việt Nam không vào được. Hỏi công ty lữ hành về SIM hoặc gói chuyển vùng trước khi đi.</p></div>
</div>
<div class="hang" style="margin-top:28px;">
<div class="the dat"><h3>Giờ giấc</h3><p>Trung Quốc nhanh hơn Việt Nam một giờ. Giờ hẹn của đoàn và giờ tàu đều tính theo giờ bên đó.</p></div>
<div class="the cham"><h3>Ngôn ngữ</h3><p>Tải sẵn ứng dụng dịch có chế độ chụp ảnh. Lưu tên và địa chỉ khách sạn bằng chữ Hán trong điện thoại.</p></div>
</div>''')
    # 5 bản đồ
    lab = []
    for t in tuyen:
        x, y = P(tam[t]); so = ', '.join(str(STT[k]) for k in theo_vung[t])
        txt = f'<b>{TRAM[t]["ten"]}</b>' + (f' · điểm {so}' if so else '')
        trai = x > W - 330
        st = f'left:{x-30-len(TRAM[t]["ten"])*14-(120 if so else 0):.0f}px' if trai else f'left:{x+26:.0f}px'
        lab.append(f'<p class="ten" style="{st}; top:{y-20:.0f}px;">{txt}</p>')
    xl, yl = P(tam['ha-khau'])
    lab.append(f'<p class="chu-thich" style="left:{xl-60:.0f}px; top:{yl+30:.0f}px;">Lào Cai, Việt Nam</p>')
    lab.append(f'<p class="chu-thich" style="left:106px; top:{H-70}px; font-style:normal;">Bắc</p>')
    cot = ''
    for t in tuyen:
        if not theo_vung[t]: continue
        km = TU_CK[t]
        cot += f'<h3>{TRAM[t]["ten"]}</h3><p>{"Ngay bên kia cầu" if km == 0 else f"Cách cửa khẩu khoảng {km:.0f} km".replace(",", ".")}. ' + ' · '.join(f'{STT[k]} {DIEMTQ[k]["ten"].split(",")[0]}' for k in theo_vung[t]) + '</p>'
    S('ban-do', 'bando tq', f'''<p class="nhan">BẢN ĐỒ VẼ TAY</p>
<h2>Tuyến đi và các điểm đánh số</h2>
<div class="khung">{svg_chinh()}
{chr(10).join(lab)}
</div>
<div class="cot">
<p style="font-size:26px; color:#3F4962;">Tìm số của từng điểm, rồi lật tới trang có cùng số.</p>
{cot}
<p class="ghi">Đường đi vẽ theo tuyến thật, thu nhỏ. Không dùng để dẫn đường.</p>
</div>''')
    # 6 lịch trình theo vùng
    mau = ['dat', 'cham', 'xanh', '', 'dat']
    vung_co = [t for t in tuyen if t in T2['tqLich'] and (theo_vung[t] or t == 'ha-khau') and not (key == 'vn' and t == 'ha-khau')]
    nhom = [vung_co] if len(vung_co) <= 3 else [vung_co[:2], vung_co[2:]]
    for gi, g in enumerate(nhom):
        the = ''
        for t in g:
            i = vung_co.index(t); L = T2['tqLich'][t]
            li = ''
            for ten_b, nd in L['buoi']:
                nd = re.sub(r'\{([a-z-]+)\}', lambda m: f'khoảng {DIEMTQ[m.group(1)]["km"]:.0f} km', nd)
                li += f'<li><b>{E(ten_b)}:</b> {E(nd)}</li>'
            the += f'<div class="the {mau[i % 5]}"><h3>{TRAM[t]["ten"]}</h3><p style="font-size:24px; color:#A6492F; font-weight:600;">{E(L["dai"])}</p><ul style="font-size:24px; list-style:none; padding-left:0;">{li}</ul></div>'
        ten_h2 = 'Mỗi nơi nên dành bao lâu' if len(nhom) == 1 else ('Côn Minh và Đại Lý nên dành bao lâu' if gi == 0 else 'Lệ Giang và Shangri-La nên dành bao lâu')
        S('lich-trinh' + ('' if gi == 0 else '-2'), '', f'''<p class="nhan">LỊCH TRÌNH GỢI Ý</p>
<h2>{ten_h2}</h2>
<div class="hang" style="margin-top:26px; gap:22px;">{the}</div>''')
    # các điểm
    def so_dong(ds, cpl=64): return sum((len(x) + cpl - 1) // cpl for x in ds)
    for k in DS:
        n = ND[k]; d = DIEMTQ[k]; v = d['v']
        ma = META[n['a']]
        goc = ''.join(f'<li>{E(x)}</li>' for x in n['goc']); luu = ''.join(f'<li>{E(x)}</li>' for x in n['luuy'])
        kb = k + '-b' if (k + '-b') in A else k + '-a'
        S(f'd{STT[k]:02d}', 'diem', f'''<img class="lon" src="{I(k+'-a')}" alt="{E(d['ten'])}">
<img class="nho" src="{I(kb)}" alt="{E(d['ten'])}, một góc chụp khác">
<div class="vt"><p>Vị trí trên tuyến đi</p>{svg_vt(v, d['ten'])}</div>
<p class="nguon-anh" style="left:72px; top:586px;">Ảnh: {E(ma['tg'])} · {E(ma['gp'])}</p>
<div class="noi">
<p class="nhan">ĐIỂM {STT[k]:02d} · {TRAM[v]['ten'].upper()}</p>
<h2>{E(d['ten'])}</h2>
<p class="tom">{E(n['tom'])}</p>
<p class="muc">GÓC CHỤP ĐẸP</p><ul>{goc}</ul>
<p class="muc luu">LƯU Ý THẬT</p><ul>{luu}</ul>
<p class="di"><b>Đi lại:</b> {E(n['dilai'])}</p>
</div>''')
    # năm điều hỏi kỹ
    S('hoi-ky', '', '''<p class="nhan">NÓI TRƯỚC CHO KHỎI MẤT LÒNG</p>
<h2>Năm điều nên hỏi kỹ trước khi đặt tour</h2>
<table>
<tr><th style="width:30%">Câu hỏi</th><th>Vì sao cần hỏi</th></tr>
<tr><td><b>Có ghé cửa hàng mua sắm không</b></td><td>Có chương trình ghi rõ hai điểm mua sắm, có chương trình không ghé. Hãy hỏi và đề nghị ghi vào hợp đồng.</td></tr>
<tr><td><b>Giá chưa gồm những gì</b></td><td>Thường là tiền bồi dưỡng hướng dẫn viên, phòng đơn, phụ thu ngày lễ, xe điện và cáp treo ở vài điểm.</td></tr>
<tr><td><b>Huỷ thì mất bao nhiêu</b></td><td>Vé tàu và thị thực đoàn đã đặt thì khó hoàn. Hỏi rõ mức phí theo từng mốc ngày.</td></tr>
<tr><td><b>Đi ngày nào thì đông</b></td><td>Nên tránh ngày 1 đến 7 tháng 10 và các kỳ nghỉ dài của Trung Quốc. Dịp lễ, cửa khẩu có thể phải chờ nhiều giờ.</td></tr>
<tr><td><b>Đón ở đâu</b></td><td>Phần lớn đoàn xuất phát từ Hà Nội. Nếu bạn đang ở Sa Pa hay Lào Cai, hỏi rõ điểm nhập đoàn tại cửa khẩu.</td></tr>
</table>''')
    # hành lý
    S('hanh-ly', '', '''<p class="nhan">TRƯỚC KHI ĐI</p>
<h2>Danh sách hành lý nên in ra</h2>
<div class="hang" style="margin-top:30px;">
<div class="the"><h3>Giấy tờ</h3><ul><li>Giấy thông hành hoặc hộ chiếu của từng người</li><li>Căn cước, ảnh thẻ dự phòng</li><li>Giấy khai sinh của trẻ, giấy uỷ quyền nếu trẻ không đi cùng cha mẹ</li><li>Ảnh chụp mọi giấy tờ, lưu trong điện thoại</li></ul></div>
<div class="the xanh"><h3>Tiền và liên lạc</h3><ul><li>Nhân dân tệ tiền mặt mệnh giá nhỏ</li><li>SIM hoặc gói chuyển vùng đã bật sẵn</li><li>Ứng dụng dịch đã tải dữ liệu ngoại tuyến</li><li>Số điện thoại trưởng đoàn và địa chỉ khách sạn bằng chữ Hán</li></ul></div>
<div class="the dat"><h3>Quần áo và thuốc</h3><ul><li>Áo khoác, vì cao nguyên chênh nhiệt ngày đêm lớn</li><li>Giày đi bộ đã quen chân, mũ, kính râm, kem chống nắng</li><li>Thuốc say xe và thuốc riêng của từng người</li><li>Sạc dự phòng và ổ cắm chuyển đổi nếu cần</li></ul></div>
</div>
<p class="ghi">Không mang hộ đồ cho người lạ qua cửa khẩu. Hỏi đoàn về những thứ không được mang theo.</p>''')
    # ưu đãi
    g0, g1 = b['gia']
    S('uu-dai', 'dem', f'''<div class="trai">
<p class="nhan">QUÀ THỨ HAI DÀNH CHO BẠN</p>
<h2>Muốn có người lo trọn chuyến này?</h2>
<p class="dan">Trip Xin Chào ở ngay Lào Cai, cùng đối tác lữ hành tổ chức tuyến này từ cửa khẩu.</p>
<ul style="margin-top:26px;">
<li>Báo giá ghi rõ đã gồm gì và chưa gồm gì</li>
<li>Rà giấy tờ của từng người trước ngày đi</li>
<li>Một đầu mối người thật trả lời bạn trước, trong và sau chuyến</li>
</ul>
</div>
<div class="ve">
<p style="font-size:24px; letter-spacing:3px; font-weight:600;">VOUCHER TẶNG KÈM CẨM NANG</p>
<p class="lon2">Giảm 10%</p>
<p class="ma">{b['ma']}</p>
<p><b>{E(b['tour'])}</b></p>
<p>Giá niêm yết: {tien(g0)} – {tien(g1)} một khách</p>
<p>Giá sau voucher: <b>{tien(round(g0*0.9))} – {tien(round(g1*0.9))}</b></p>
<p class="ghi">{E(b['ghi_tour'])} Hạn dùng tới [__/__/2027]. Mỗi đơn một mã, không cộng dồn.</p>
</div>''', 'Hạn dùng voucher đang để trống chờ công ty điền.')
    # liên hệ
    S('lien-he', '', f'''<p class="nhan">BƯỚC TIẾP THEO</p>
<h2>Quét mã để nhận tư vấn và giữ voucher</h2>
<img class="qr" src="{I('qr')}" alt="Mã QR mở trang để lại thông tin trên tripxinchao.com, kèm mã {b['ma']}">
<div class="ben-qr">
<div class="hang" style="margin-top:0; gap:24px;">
<div class="the"><p class="so">1</p><p>Quét mã bằng máy ảnh điện thoại hoặc Zalo.</p></div>
<div class="the xanh"><p class="so">2</p><p>Để lại tên, số điện thoại và ngày bạn định đi.</p></div>
<div class="the dat"><p class="so">3</p><p>Trong [__ giờ] có người gọi lại, kèm mã {b['ma']}.</p></div>
</div>
<p style="margin-top:36px;"><b>Website:</b> tripxinchao.com</p>
<p><b>Zalo:</b> [số Zalo chính thức] · <b>Điện thoại:</b> [số hotline]</p>
<p class="ghi">Trip Xin Chào · Công ty TNHH Innersa Global · Lào Cai</p>
</div>''', 'Số Zalo, hotline và thời gian gọi lại đang để trống chờ công ty điền.')
    # nguồn
    dung = [b['bia']] + [ND[k]['a'] for k in DS] + [ND[k]['b'] for k in DS if ND[k]['b'] != ND[k]['a']]
    theo_tg = {}
    for x in dung: theo_tg.setdefault((META[x]['tg'], META[x]['gp']), 0); theo_tg[(META[x]['tg'], META[x]['gp'])] += 1
    ds = [f'{tg} ({gp}, {n} ảnh)' for (tg, gp), n in theo_tg.items()]
    nua = (len(ds) + 1) // 2
    S('nguon', '', f'''<p class="nhan">NGUỒN VÀ NGÀY CẬP NHẬT</p>
<h2>Cuốn cẩm nang này được làm thế nào</h2>
<div class="hang" style="margin-top:26px;">
<div class="the"><h3>Thông tin</h3><p>Tổng hợp trong tháng 12/2026. Thủ tục và giá có thể đổi, hãy xác nhận lại trước khi đi.</p></div>
<div class="the xanh"><h3>Bản đồ</h3><p>Vẽ tay theo tuyến đường thật, thu nhỏ để dễ hình dung. Không dùng để dẫn đường.</p></div>
</div>
<p class="muc" style="font-size:24px; letter-spacing:2px; font-weight:600; color:#176B50; margin-top:26px;">TÁC GIẢ ẢNH (WIKIMEDIA COMMONS, FLICKR, UNSPLASH, PEXELS)</p>
<div class="cot2"><p>{E(" · ".join(ds[:nua]))}</p><p>{E(" · ".join(ds[nua:]))}</p></div>''')

    for sid, h in SL: open(os.path.join(RA, 'slides', sid + '.html'), 'w', encoding='utf-8').write(h)
    open(os.path.join(RA, 'deck.css'), 'w', encoding='utf-8').write(CSS)
    href = "https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Be+Vietnam+Pro:wght@400;600;700&display=swap"
    deck = {"v": 5, "createdOnFiles": {"v": 1, "at": "2026-12-11T19:30:00Z"}, "lists": "css", "format": {"v": 1, "shared": ["project/deck.css"]},
            "title": b['ten'] + ' – Quà tặng Trip Xin Chào', "order": [s for s, _ in SL], "cover": "bia",
            "sections": {"s1": {"description": "Mở đầu: bìa, cách dùng, giấy tờ và những điều khác ở nhà.", "start": "bia"},
                         "s2": {"description": "Bản đồ tuyến đi, lịch trình và từng điểm đến.", "start": "ban-do"},
                         "s3": {"description": "Điều nên hỏi kỹ và hành lý.", "start": "hoi-ky"},
                         "s4": {"description": "Ưu đãi 10%, mã QR liên hệ và nguồn.", "start": "uu-dai"}},
            "faces": {"playfair-display": {"family": "Playfair Display", "href": href}, "be-vietnam-pro": {"family": "Be Vietnam Pro", "href": href}}, "designSystems": []}
    json.dump(deck, open(os.path.join(RA, 'deck.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    inv = {v: k for k, v in A.items()}
    tai = lambda h: re.sub(r'/_blob/([0-9a-f]{32})', lambda m: f'up-{key}/' + EXT[inv[m.group(1)]], h)
    page = [f'<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><link rel="stylesheet" href="{href}">',
            '<style>@page{size:1920px 1080px;margin:0} html,body{margin:0;padding:0} h1,h2,h3,p,ul,ol{margin:0} table{border-collapse:collapse} th,td{padding:0.35em 0.6em;border-bottom:1px solid #D8CFB8;vertical-align:top} section{position:relative;width:1920px;height:1080px;overflow:hidden;box-sizing:border-box;page-break-after:always;break-after:page} section>*{box-sizing:border-box} aside{display:none} img{display:block}',
            CSS, '</style></head><body>'] + [tai(h) for _, h in SL] + ['</body></html>']
    open(os.path.join(GOC, f'xem-{key}.html'), 'w', encoding='utf-8').write('\n'.join(page))
    print(len(SL), 'slide')
    R = os.path.join(GOC, 'deck-' + key) + '/'
    print(json.dumps([{'as': 'project/slides/%s.html' % s, 'path': R + 'project/slides/%s.html' % s} for s, _ in SL[1:]]))

if __name__ == '__main__':
    {'prep': prep, 'build': build}[sys.argv[1]](sys.argv[2])
