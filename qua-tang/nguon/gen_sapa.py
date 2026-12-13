# Dựng bộ slide "Cẩm nang Sa Pa" -> deck/project/...
import json, os, html
GOC = os.path.dirname(os.path.abspath(__file__))
RA = os.path.join(GOC, 'deck', 'project')
os.makedirs(os.path.join(RA, 'slides'), exist_ok=True)
A = {
 'bia':'43a01f472571057c9ed9378f9cdf45c9','cat-cat-a':'e9946b63788312453f710312fcd30f56','cat-cat-b':'22c6fb638350305a4b139c88f6c62f36',
 'cho-dem-a':'13055b29903f417d102d53d33aebebfc','cho-dem-b':'542b8cbfc968500005e8e04a3607b53c','fansipan-a':'4cbbb074b364f7feee1cfb0ba3fe0276',
 'fansipan-b':'05267a5f1018a2a19729f0fee8925444','ga-cap-treo-a':'ea2c8b99e4c9c21fff5f267eba88d372','ga-cap-treo-b':'3b9b2b986330cebce1107d7f9dc32864',
 'ham-rong-a':'d2d68683e629131f12bb590da0c71d0a','ham-rong-b':'9981987a9439f60f954e4642c3778795','ho-sa-pa-a':'268975a5ea79b8a070b13f2f985b3edd',
 'ho-sa-pa-b':'7434f652e816ddecf48bcffe46cb8390','lao-chai-a':'59b8e0fa9995569dbdc015540dffe3e3','lao-chai-b':'858c957db329b37d3e4f03cf77f65625',
 'luu-tru-a':'9fc4eb3d98d5fe39ccdab6d2bdb75ee9','luu-tru-b':'35d8c28dccc8841dfde4b826ca66d32a','mua':'cce3e009b68867c138c4719c44ad8335',
 'o-quy-ho-a':'4cccaf9b808c474380812608b105f9bb','o-quy-ho-b':'00ec97d63cb68c3c859a83e84ac7fb5c','qr':'d4ca35c5adc4e4910bcab4bfe019cbac',
 'ta-van-a':'70e7487594ed6968dc4c8d24ce6640bb','ta-van-b':'cd38d4563b69c3de5a5a3c3e9e9fd231','thac-bac-a':'c19252cd51f9ebc4777f95ab4114d81f',
 'thac-bac-b':'b892c40619bed6b09b4bbe3e13666938','thi-tran-a':'28bdbfc663e95724d3ada19f7b1dc154','thi-tran-b':'aefd26a48787e66c178707dd66f65663',
 'tong':'459a2054b6d89a4854d81e4d01360242','vien-ngang':'10bcd831e6be27e7823d5e3204fa9f1d','vien':'bdd62f2a9cbf80168e5605b0446d08f8'}
json.dump(A, open(os.path.join(GOC, 'assets.json'), 'w'))
def I(n): return '/_blob/' + A[n]
E = html.escape
D = json.load(open(os.path.join(GOC, 'diem.json')))
DIEM = sorted(D['diem'], key=lambda d: d['stt'])
NAVY, GREEN, GOLD, EARTH = '#13254D', '#176B50', '#DDB877', '#A6492F'
MAU_NGAY = [EARTH, NAVY, GREEN]
TEN = 'Trip Xin Chào · Cẩm nang Sa Pa'

CSS = """
body { font-family: 'Be Vietnam Pro', Arial, sans-serif; color: #1B2540; }
section { background: #FBF7EC; padding: 128px 128px 160px 184px; color: #1B2540; font-family: 'Be Vietnam Pro', Arial, sans-serif; }
h1, h2, h3 { font-family: 'Playfair Display', Georgia, serif; color: #13254D; font-weight: 700; }
h1 { font-size: 112px; line-height: 1.08; }
h2 { font-size: 60px; line-height: 1.14; }
h3 { font-size: 34px; line-height: 1.25; }
p { font-size: 28px; line-height: 1.45; }
ul, ol { font-size: 26px; line-height: 1.42; padding-left: 34px; }
li { margin-top: 8px; }
.vien { position: absolute; left: 0; top: 0; width: 56px; height: 1080px; }
.chan { position: absolute; left: 184px; top: 992px; width: 1608px; display: flex; justify-content: space-between; }
.chan p { font-size: 24px; color: #6B7389; }
.nhan { font-size: 24px; letter-spacing: 3px; color: #A6492F; font-weight: 600; margin-bottom: 14px; }
.dan { font-size: 30px; color: #3F4962; margin-top: 22px; }
.mo { color: #4C5670; }
.ghi { font-size: 24px; color: #6B7389; margin-top: 22px; }
.hang { display: flex; gap: 32px; margin-top: 40px; }
.the { flex: 1; background: #F3EAD3; border-top: 6px solid #DDB877; padding: 30px 32px 34px; border-radius: 6px; }
.the h3 { margin-bottom: 12px; }
.the p { font-size: 26px; color: #3F4962; }
.the .to { font-family: 'Playfair Display', Georgia, serif; font-size: 72px; line-height: 1.05; color: #176B50; font-weight: 700; margin-bottom: 6px; }
.the .so { font-family: 'Playfair Display', Georgia, serif; font-size: 44px; line-height: 1.1; color: #A6492F; font-weight: 700; margin-bottom: 10px; }
.xanh { border-top-color: #176B50; } .dat { border-top-color: #A6492F; } .cham { border-top-color: #13254D; }

/* bìa và trang nhấn */
.bia { background: #13254D; color: #FBF7EC; }
.bia .nen { position: absolute; left: 0; top: 0; width: 1920px; height: 1080px; object-fit: cover; }
.bia .man { position: absolute; left: 0; top: 0; width: 1920px; height: 1080px; background: linear-gradient(90deg, rgba(19,37,77,0.94), rgba(19,37,77,0.10)); }
.bia .ngang { position: absolute; left: 0; top: 1024px; width: 1920px; height: 56px; }
.bia .chu { position: absolute; left: 128px; top: 190px; width: 1050px; }
.bia h1 { color: #FBF7EC; }
.bia .nhan { color: #DDB877; }
.bia .dan { color: #EDE3CB; font-size: 32px; margin-top: 34px; }
.bia .ghi { color: #DDB877; margin-top: 40px; }
.dem { background: #13254D; color: #FBF7EC; }
.dem h2, .dem h3 { color: #FBF7EC; }
.dem .nhan { color: #DDB877; }
.dem .mo, .dem .dan { color: #D9DDE8; }
.dem .chan p { color: #AEB6CC; }
.dem ul { color: #EDE3CB; }

/* trang có ảnh bên phải */
.anh-phai { padding-right: 860px; }
.anh-phai .anh { position: absolute; left: 1120px; top: 0; width: 800px; height: 1080px; object-fit: cover; }
.anh-phai .chan { width: 880px; }
.nguon-anh { position: absolute; font-size: 24px; color: #FBF7EC; background: rgba(19,37,77,0.62); padding: 4px 14px; border-radius: 4px; }

/* trang địa điểm */
.diem { padding: 0; }
.diem .lon { position: absolute; left: 56px; top: 0; width: 836px; height: 640px; object-fit: cover; }
.diem .nho { position: absolute; left: 56px; top: 652px; width: 412px; height: 428px; object-fit: cover; }
.diem .vt { position: absolute; left: 480px; top: 652px; width: 412px; height: 428px; background: #F3EAD3; }
.diem .vt p { font-size: 24px; color: #6B7389; padding: 14px 0 0 20px; }
.diem .noi { position: absolute; left: 960px; top: 84px; width: 832px; }
.diem .tom { font-size: 26px; color: #3F4962; margin-top: 14px; }
.diem .muc { font-size: 24px; letter-spacing: 2px; font-weight: 600; color: #176B50; margin-top: 22px; }
.diem .luu { color: #A6492F; }
.diem ul { font-size: 24px; line-height: 1.38; margin-top: 2px; }
.diem li { margin-top: 5px; }
.diem .di { font-size: 24px; color: #3F4962; margin-top: 20px; border-top: 2px solid #DDB877; padding-top: 14px; }
.diem .chan { left: 960px; width: 832px; }

/* bản đồ */
.bando { padding-top: 64px; }
.bando h2 { font-size: 52px; }
.bando .khung { position: absolute; left: 184px; top: 218px; width: 1080px; height: 734px; }
.bando .ten { position: absolute; font-size: 24px; line-height: 1.2; white-space: nowrap; background: #FFFDF6; border: 2px solid #A6492F; border-radius: 20px; padding: 3px 14px; color: #1B2540; }
.bando .n2 { border-color: #13254D; } .bando .n3 { border-color: #176B50; }
.bando .chu-thich { position: absolute; font-size: 24px; line-height: 1.2; white-space: nowrap; color: #5B6379; font-style: italic; background: #F3EAD3; padding: 0 6px; }
.bando .cot { position: absolute; left: 1312px; top: 218px; width: 480px; }
.bando .cot h3 { font-size: 30px; margin-top: 18px; }
.bando .cot p { font-size: 24px; line-height: 1.4; color: #3F4962; }

/* bảng */
table { font-size: 25px; color: #1B2540; margin-top: 34px; width: 1608px; }
th { background: #13254D; color: #FBF7EC; font-weight: 600; text-align: left; }
.dai { display: flex; gap: 6px; margin-top: 36px; }
.dai p { flex: 1; font-size: 24px; text-align: center; padding: 12px 0; color: #FBF7EC; font-weight: 600; }

/* ưu đãi */
.ve { position: absolute; left: 1060px; top: 150px; width: 732px; background: #DDB877; border-radius: 10px; padding: 44px 48px 48px; color: #13254D; }
.ve .lon2 { font-family: 'Playfair Display', Georgia, serif; font-size: 112px; line-height: 1; font-weight: 700; color: #13254D; }
.ve .ma { font-size: 40px; font-weight: 700; letter-spacing: 6px; background: #13254D; color: #DDB877; padding: 10px 24px; border-radius: 6px; margin: 22px 0 18px; display: inline-block; }
.ve p { color: #13254D; font-size: 26px; }
.ve .ghi { color: #3A3320; margin-top: 16px; }
.trai { width: 800px; }
.qr { position: absolute; left: 184px; top: 300px; width: 440px; height: 440px; border: 10px solid #DDB877; border-radius: 8px; }
.ben-qr { position: absolute; left: 700px; top: 300px; width: 1092px; }
"""

def chan(n, cls=''):
    return f'<div class="chan"><p>{TEN}</p><p>{n:02d}</p></div>'

SL = []  # (id, html)
def S(sid, cls, body, note=''):
    n = len(SL) + 1
    vien = '' if 'bia' in cls else f'<img class="vien" src="{I("vien")}" alt="">'
    ch = '' if 'bia' in cls else chan(n)
    a = f'\n<aside>{E(note)}</aside>' if note else ''
    SL.append((sid, f'<section id="{sid}" class="{cls}" lang="vi" data-transition="fade">\n{vien}\n{body}\n{ch}{a}\n</section>\n'))

# ---------- toạ độ bản đồ ----------
W, H = 1080, 734
VT = {"luu-tru": [103.8405, 22.3345], "cat-cat": [103.8300, 22.3275], "thi-tran": [103.8419, 22.3353], "cho-dem": [103.8432, 22.3366],
      "ga-cap-treo": [103.8207, 22.3175], "fansipan": [103.7754, 22.3031], "thac-bac": [103.7768, 22.3632], "o-quy-ho": [103.7707, 22.3535],
      "ham-rong": [103.8480, 22.3330], "lao-chai": [103.8720, 22.3050], "ta-van": [103.8900, 22.2930], "ho-sa-pa": [103.8463, 22.3381]}
def xy(k):
    lon, lat = VT[k]
    return round((lon - 103.758) / 0.142 * W), round((22.372 - lat) / 0.0893 * H)
TT = {'luu-tru', 'thi-tran', 'cho-dem', 'ham-rong', 'ho-sa-pa'}
TAM = (646, 300)            # tâm thị trấn trên bản đồ
KINH = (900, 150)           # tâm vòng phóng to
CHAM_TT = {'luu-tru': (812, 222), 'thi-tran': (846, 150), 'cho-dem': (890, 92), 'ham-rong': (996, 214), 'ho-sa-pa': (966, 92)}

def nen_ban_do(nho=False):
    """Phần vẽ tay dùng chung: giấy, núi, đường, suối, ruộng."""
    s = []
    s.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="10" fill="#F3EAD3"/>')
    s.append(f'<rect x="8" y="8" width="{W-16}" height="{H-16}" rx="6" fill="none" stroke="#DDB877" stroke-width="2" stroke-dasharray="2 9" stroke-linecap="round"/>')
    # dãy Hoàng Liên Sơn (tây nam)
    nui = [(40,640,90),(110,600,120),(60,520,80),(200,640,100),(250,580,70),(30,440,70),(150,470,60),(300,660,80),(20,330,60),(90,260,50),(40,200,44),(200,120,46),(60,90,40),(250,200,40),(330,560,54)]
    for (x, y, r) in nui:
        s.append(f'<path d="M{x-r} {y+r*0.55} L{x} {y-r*0.75} L{x+r} {y+r*0.55} Z" fill="#CFE0D2" stroke="#176B50" stroke-width="2.5" stroke-linejoin="round"/>')
        s.append(f'<path d="M{x-r*0.28} {y-r*0.38} L{x} {y-r*0.75} L{x+r*0.3} {y-r*0.36} L{x+r*0.1} {y-r*0.28} L{x-r*0.08} {y-r*0.4} Z" fill="#FFFDF6" stroke="#176B50" stroke-width="1.5" stroke-linejoin="round"/>')
    # ruộng bậc thang quanh Lao Chải – Tả Van
    for (cx, cy) in [(800, 470), (930, 560), (1000, 520), (860, 640), (740, 560)]:
        for i in range(4):
            r = 26 + i * 14
            s.append(f'<path d="M{cx-r} {cy+i*7} Q{cx} {cy-r*0.55+i*7} {cx+r} {cy+i*7}" fill="none" stroke="#7FB08C" stroke-width="3" stroke-linecap="round"/>')
    # suối Mường Hoa
    s.append('<path d="M560 392 C620 430 690 440 740 486 S860 560 900 596 S1000 660 1072 700" fill="none" stroke="#6FA8C9" stroke-width="7" stroke-linecap="round"/>')
    s.append('<path d="M560 392 C620 430 690 440 740 486 S860 560 900 596 S1000 660 1072 700" fill="none" stroke="#FFFDF6" stroke-width="1.5" stroke-dasharray="10 14" stroke-linecap="round"/>')
    # quốc lộ 4D lên Thác Bạc, Ô Quy Hồ
    s.append('<path d="M640 300 C560 250 500 250 430 200 S300 170 240 120 S170 70 143 74 S90 110 97 152" fill="none" stroke="#B9A07A" stroke-width="9" stroke-linecap="round"/>')
    s.append('<path d="M640 300 C560 250 500 250 430 200 S300 170 240 120 S170 70 143 74 S90 110 97 152" fill="none" stroke="#FFFDF6" stroke-width="2" stroke-dasharray="14 12" stroke-linecap="round"/>')
    # đường đi Lào Cai
    s.append('<path d="M650 290 C690 230 680 150 720 90 S740 30 750 4" fill="none" stroke="#B9A07A" stroke-width="9" stroke-linecap="round"/>')
    s.append('<path d="M650 290 C690 230 680 150 720 90 S740 30 750 4" fill="none" stroke="#FFFDF6" stroke-width="2" stroke-dasharray="14 12" stroke-linecap="round"/>')
    # đường xuống Cát Cát, ga cáp treo
    s.append('<path d="M638 306 C600 330 580 350 548 366 S500 420 477 448" fill="none" stroke="#B9A07A" stroke-width="6" stroke-linecap="round"/>')
    # đường xuống Lao Chải, Tả Van
    s.append('<path d="M652 312 C700 380 760 420 800 470 S850 530 867 551 S960 620 1004 649" fill="none" stroke="#B9A07A" stroke-width="6" stroke-linecap="round"/>')
    # cáp treo
    s.append('<path d="M477 448 L132 566" fill="none" stroke="#13254D" stroke-width="3" stroke-dasharray="4 10" stroke-linecap="round"/>')
    for t in (0.3, 0.62):
        x = 477 + (132 - 477) * t; y = 448 + (566 - 448) * t
        s.append(f'<rect x="{x-9:.0f}" y="{y+3:.0f}" width="18" height="13" rx="3" fill="#A6492F"/>')
    # thác nước
    s.append('<path d="M150 40 q-6 14 0 26 q6 12 0 24" fill="none" stroke="#6FA8C9" stroke-width="5" stroke-linecap="round"/>')
    # cây thông rải rác
    for (x, y) in [(380,120),(420,330),(330,300),(520,150),(560,520),(480,560),(980,300),(1010,400),(900,360),(420,640),(840,90)]:
        s.append(f'<path d="M{x} {y-16} L{x+10} {y+4} L{x-10} {y+4} Z M{x} {y-6} L{x+13} {y+16} L{x-13} {y+16} Z" fill="#176B50" opacity="0.55"/>')
    # nhà sàn nhỏ ở các bản
    for (x, y) in [(848,524),(884,566),(990,626),(1024,664),(536,382),(566,372)]:
        s.append(f'<path d="M{x-11} {y} L{x} {y-10} L{x+11} {y} Z" fill="#A6492F"/><rect x="{x-8}" y="{y}" width="16" height="9" fill="#FFFDF6" stroke="#A6492F" stroke-width="1.5"/>')
    # thị trấn: cụm nhà
    for (dx, dy) in [(-18,-8),(0,-14),(16,-4),(-8,8),(12,12)]:
        s.append(f'<rect x="{TAM[0]+dx-7}" y="{TAM[1]+dy-6}" width="14" height="12" rx="2" fill="#FFFDF6" stroke="#13254D" stroke-width="1.5"/>')
    # la bàn
    s.append('<g transform="translate(560 686)"><circle r="26" fill="#FFFDF6" stroke="#13254D" stroke-width="2"/><path d="M0 -20 L7 0 L0 20 L-7 0 Z" fill="#13254D"/><path d="M0 -20 L7 0 L-7 0 Z" fill="#A6492F"/></g>')
    return s

def svg_ban_do():
    s = nen_ban_do()
    # vòng phóng to thị trấn
    s.append(f'<circle cx="{TAM[0]}" cy="{TAM[1]}" r="46" fill="none" stroke="#A6492F" stroke-width="3" stroke-dasharray="6 7"/>')
    s.append(f'<path d="M{TAM[0]+36} {TAM[1]-30} L{KINH[0]-112} {KINH[1]+84}" fill="none" stroke="#A6492F" stroke-width="2" stroke-dasharray="6 7"/>')
    s.append(f'<circle cx="{KINH[0]}" cy="{KINH[1]}" r="140" fill="#FFFDF6" stroke="#A6492F" stroke-width="3"/>')
    s.append(f'<ellipse cx="966" cy="70" rx="30" ry="16" fill="#BFDDEC" stroke="#6FA8C9" stroke-width="2"/>')   # hồ
    s.append(f'<path d="M960 196 l26 -40 l26 40 Z" fill="#CFE0D2" stroke="#176B50" stroke-width="2"/>')             # Hàm Rồng
    s.append(f'<path d="M838 134 v-22 l8 -14 l8 14 v22 Z" fill="#E7DFCB" stroke="#13254D" stroke-width="2"/>')      # nhà thờ
    for d in DIEM:
        k = d['id']; c = MAU_NGAY[d['ngay']]
        if k in TT: x, y = CHAM_TT[k]
        else: x, y = xy(k)
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="13" fill="{c}" stroke="#DDB877" stroke-width="4"/>')
    return f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" aria-label="Bản đồ vẽ tay Sa Pa với 12 điểm đến: thị trấn ở giữa, Fansipan phía tây nam, Thác Bạc và Ô Quy Hồ phía tây bắc, Lao Chải và Tả Van phía đông nam">' + ''.join(s) + '</svg>'

def svg_vi_tri(k):
    s = nen_ban_do()
    for d in DIEM:
        x, y = xy(d['id'])
        if d['id'] != k: s.append(f'<circle cx="{x}" cy="{y}" r="9" fill="#8C93A6"/>')
    x, y = xy(k)
    s.append(f'<circle cx="{x}" cy="{y}" r="46" fill="#A6492F" opacity="0.22"/><circle cx="{x}" cy="{y}" r="22" fill="#A6492F" stroke="#DDB877" stroke-width="7"/>')
    return f'<svg viewBox="0 0 {W} {H}" width="412" height="280" aria-label="Vị trí {E(next(d["ten"] for d in DIEM if d["id"]==k))} trên bản đồ Sa Pa">' + ''.join(s) + '</svg>'

# ============ 1. BÌA ============
S('bia', 'bia', f'''<img class="nen" src="{I('bia')}" alt="Ruộng bậc thang lúa chín vàng dưới nắng sớm ở Sa Pa">
<div class="man"></div>
<div class="chu">
<p class="nhan">QUÀ TẶNG TỪ TRIP XIN CHÀO · CẨM NANG MIỄN PHÍ</p>
<h1>Sa Pa trọn vẹn trong 3 ngày</h1>
<p class="dan">Bản đồ vẽ tay 12 điểm đến. Mỗi điểm có góc chụp đẹp, lưu ý thật và cách đi lại.</p>
<p class="ghi">Cập nhật tháng 12/2026 · Trang cuối có voucher giảm 10%</p>
</div>
<img class="ngang" src="{I('vien-ngang')}" alt="">''', 'Bìa. Ảnh sưu tầm từ Pinterest.')

# ============ 2. LỜI CHÀO ============
S('loi-chao', '', '''<p class="nhan">XIN CHÀO BẠN</p>
<h2>Cuốn cẩm nang này dùng thế nào</h2>
<p class="dan">Trip Xin Chào là người Lào Cai. Chúng tôi viết cuốn này cho người lần đầu tự lo một chuyến Sa Pa cho cả nhà, để bạn không phải mở hai mươi trang web cùng lúc.</p>
<div class="hang">
<div class="the"><p class="so">Bước 1</p><h3>Xem bản đồ</h3><p>Trang 7 là bản đồ vẽ tay. Mười hai điểm được đánh số theo đúng thứ tự đi trong ba ngày.</p></div>
<div class="the xanh"><p class="so">Bước 2</p><h3>Lật tới địa điểm</h3><p>Mỗi số trên bản đồ có một trang riêng: ảnh thật, góc chụp, điều cần lưu ý và cách tới nơi.</p></div>
<div class="the dat"><p class="so">Bước 3</p><h3>Nhận ưu đãi</h3><p>Hai trang cuối có voucher giảm 10% và mã QR, nếu bạn muốn chúng tôi lo trọn chuyến đi.</p></div>
</div>''')

# ============ 3. SA PA MỘT PHÚT ============
S('tong', 'anh-phai', f'''<img class="anh" src="{I('tong')}" alt="Thị trấn Sa Pa nhìn từ trên cao, mây phủ ngang sườn núi">
<p class="nguon-anh" style="left:1140px; top:950px;">Ảnh sưu tầm</p>
<p class="nhan">SA PA TRONG MỘT PHÚT</p>
<h2>Một thị trấn trên mây</h2>
<div class="hang">
<div class="the"><p class="to">1.500 m</p><p>Độ cao khoảng của thị trấn. Mát quanh năm, đêm mùa đông rất lạnh.</p></div>
<div class="the xanh"><p class="to">3.143 m</p><p>Con số trên cột mốc đỉnh Fansipan, nơi cao nhất Đông Dương.</p></div>
</div>
<div class="hang" style="margin-top:28px;">
<div class="the dat"><p class="to">5–6 giờ</p><p>Thời gian đi xe từ Hà Nội, quãng đường hơn 300 km.</p></div>
<div class="the cham"><p class="to">5 dân tộc</p><p>H’Mông, Dao, Tày, Giáy, Xa Phó cùng sống quanh các thung lũng.</p></div>
</div>''')

# ============ 4. MÙA ============
S('mua', '', '''<p class="nhan">CHỌN THỜI ĐIỂM</p>
<h2>Mỗi mùa Sa Pa là một cảnh khác</h2>
<div class="dai">
<p style="background:#13254D">T1</p><p style="background:#13254D">T2</p><p style="background:#A6492F">T3</p><p style="background:#A6492F">T4</p><p style="background:#A6492F">T5</p><p style="background:#176B50">T6</p><p style="background:#176B50">T7</p><p style="background:#176B50">T8</p><p style="background:#B8862B">T9</p><p style="background:#B8862B">T10</p><p style="background:#13254D">T11</p><p style="background:#13254D">T12</p>
</div>
<div class="hang" style="margin-top:30px;">
<div class="the dat"><h3>Tháng 3–5 · Hoa và nước đổ</h3><p>Trời ấm dần, đỗ quyên nở trên dãy Hoàng Liên. Cuối tháng 5 ruộng bắt đầu lấy nước, soi bóng trời.</p></div>
<div class="the xanh"><h3>Tháng 6–8 · Lúa xanh</h3><p>Mát hơn hẳn đồng bằng nhưng mưa nhiều. Đường bản trơn, nên mang áo mưa và giày bám.</p></div>
<div class="the"><h3>Tháng 9–10 · Lúa chín</h3><p>Ruộng bậc thang vàng rực từ khoảng giữa tháng 9. Đẹp nhất và cũng đông nhất, cần đặt sớm.</p></div>
<div class="the cham"><h3>Tháng 11–2 · Săn mây</h3><p>Lạnh, có ngày sương mù kín trời. Bù lại là biển mây, và đôi khi có băng giá trên núi cao.</p></div>
</div>
<p class="ghi">Thời tiết vùng núi đổi nhanh. Xem dự báo ba ngày trước khi đi và để dư một buổi dự phòng cho Fansipan.</p>''')

# ============ 5. ĐƯỜNG ĐI ============
tuyen = '''<svg viewBox="0 0 1608 150" width="1608" height="150" aria-label="Sơ đồ đường từ Hà Nội theo cao tốc lên Lào Cai rồi lên đèo tới Sa Pa">
<path d="M60 110 C300 120 520 60 800 70 S1180 110 1300 80" fill="none" stroke="#B9A07A" stroke-width="10" stroke-linecap="round"/>
<path d="M60 110 C300 120 520 60 800 70 S1180 110 1300 80" fill="none" stroke="#FFFDF6" stroke-width="2" stroke-dasharray="16 14"/>
<path d="M1300 80 C1360 20 1400 100 1450 50 S1520 60 1548 30" fill="none" stroke="#A6492F" stroke-width="8" stroke-linecap="round"/>
<circle cx="60" cy="110" r="16" fill="#13254D" stroke="#DDB877" stroke-width="5"/><circle cx="1300" cy="80" r="16" fill="#13254D" stroke="#DDB877" stroke-width="5"/><circle cx="1548" cy="30" r="18" fill="#A6492F" stroke="#DDB877" stroke-width="5"/>
<path d="M1400 150 L1470 40 L1540 150 Z" fill="#CFE0D2" stroke="#176B50" stroke-width="2.5" opacity="0.7"/>
</svg>'''
S('duong-di', '', f'''<p class="nhan">ĐƯỜNG LÊN SA PA</p>
<h2>Ba cách đi từ Hà Nội</h2>
<div style="position:relative; width:1608px; height:190px; margin-top:26px;">{tuyen}
<p style="position:absolute; left:20px; top:140px; width:300px; font-size:24px; font-weight:600;">Hà Nội</p>
<p style="position:absolute; left:520px; top:100px; width:520px; font-size:24px; color:#6B7389;">Cao tốc Nội Bài – Lào Cai</p>
<p style="position:absolute; left:1230px; top:112px; width:200px; font-size:24px; font-weight:600;">Lào Cai</p>
<p style="position:absolute; left:1490px; top:60px; width:118px; font-size:24px; font-weight:600; color:#A6492F;">Sa Pa</p>
</div>
<div class="hang" style="margin-top:14px;">
<div class="the"><h3>Xe giường nằm, limousine</h3><p>Chạy thẳng tới thị trấn trong 5–6 giờ. Giá tham khảo 300.000–550.000 đ một lượt.</p></div>
<div class="the xanh"><h3>Tàu đêm rồi đi xe</h3><p>Tàu tới ga Lào Cai mất khoảng 8 giờ, sau đó thêm chừng một giờ xe lên Sa Pa.</p></div>
<div class="the dat"><h3>Xe riêng</h3><p>Hợp với nhà có trẻ nhỏ, người lớn tuổi. Tham khảo từ khoảng 2,2 triệu đồng một xe một chiều.</p></div>
</div>
<p class="ghi">Đoạn đèo cuối nhiều cua. Ai hay say xe nên ăn nhẹ, uống thuốc trước 30 phút và ngồi ghế phía trước.</p>''')

# ============ 6. CHI PHÍ ============
S('chi-phi', '', '''<p class="nhan">DỰ TRÙ CHI PHÍ</p>
<h2>Những khoản chính cần tính trước</h2>
<table>
<tr><th style="width:34%">Khoản</th><th style="width:28%">Giá tham khảo</th><th>Ghi chú</th></tr>
<tr><td>Xe Hà Nội – Sa Pa</td><td>300.000–550.000 đ một lượt</td><td>Tuỳ loại xe và ngày đi. Cuối tuần, lễ thường cao hơn.</td></tr>
<tr><td>Cáp treo Fansipan khứ hồi</td><td>Khoảng 850.000 đ người lớn</td><td>Trẻ em có giá riêng theo chiều cao. Hay có ưu đãi theo đợt.</td></tr>
<tr><td>Tàu leo núi Mường Hoa khứ hồi</td><td>Khoảng 200.000 đ</td><td>Đi từ trung tâm tới ga cáp treo, đỡ phải bắt taxi.</td></tr>
<tr><td>Vé Cát Cát, Hàm Rồng, Thác Bạc, Cổng Trời</td><td>Có thu vé, hỏi tại quầy</td><td>Giá đổi theo mùa. Chúng tôi chưa xác minh được con số mới nhất.</td></tr>
<tr><td>Thuê trang phục chụp ảnh</td><td>Hỏi giá trước khi thuê</td><td>Hỏi rõ đã gồm phụ kiện, trang điểm hay chưa.</td></tr>
<tr><td>Ăn uống, đồ nướng chợ đêm</td><td>Hỏi giá trước khi gọi</td><td>Quán niêm yết giá rõ ràng là lựa chọn an toàn.</td></tr>
</table>
<p class="ghi">Giá lấy từ các trang du lịch trong tháng 12/2026 và có thể đã đổi. Hãy xem lại tại quầy vé hoặc trang chính thức trước khi đi.</p>''')

# ============ 7. BẢN ĐỒ ============
NHAN = {  # vị trí nhãn (left, top) trong khung 1080x734
 'thac-bac': (166, 52), 'o-quy-ho': (116, 136), 'ga-cap-treo': (496, 442), 'cat-cat': (380, 300), 'fansipan': (152, 560),
 'lao-chai': (892, 516), 'ta-van': (826, 664)}
NGAN = {'luu-tru': 'Chỗ ở', 'cat-cat': 'Bản Cát Cát', 'thi-tran': 'Nhà thờ đá', 'cho-dem': 'Chợ đêm', 'ga-cap-treo': 'Ga cáp treo', 'fansipan': 'Đỉnh Fansipan',
        'thac-bac': 'Thác Bạc', 'o-quy-ho': 'Ô Quy Hồ', 'ham-rong': 'Hàm Rồng', 'lao-chai': 'Lao Chải', 'ta-van': 'Tả Van', 'ho-sa-pa': 'Hồ Sa Pa'}
NHAN_TT = {k: (v[0] - 22, v[1] + 18) for k, v in CHAM_TT.items()}
lab = []
for d in DIEM:
    k = d['id']; n = ['', ' n2', ' n3'][d['ngay']]
    l, t = (NHAN_TT if k in TT else NHAN)[k]
    lab.append(f'<p class="ten{n}" style="left:{l}px; top:{t}px;"><b>{d["stt"]}</b>{"" if k in TT else " " + NGAN[k]}</p>')
lab += ['<p class="chu-thich" style="left:36px; top:330px;">Dãy Hoàng Liên Sơn</p>',
        '<p class="chu-thich" style="left:586px; top:498px;">Suối Mường Hoa</p>',
        '<p class="chu-thich" style="left:330px; top:150px;">Quốc lộ 4D</p>',
        '<p class="chu-thich" style="left:560px; top:20px;">đi Lào Cai</p>',
        '<p class="chu-thich" style="left:712px; top:300px; color:#A6492F;">Thị trấn (phóng to bên trên)</p>',
        '<p class="chu-thich" style="left:236px; top:446px;">Cáp treo</p>',
        '<p class="chu-thich" style="left:596px; top:672px; font-style:normal;">Bắc</p>']
cot = ''
for i, ng in enumerate(D['tour']['ngay']):
    ds = ' · '.join(f"{d['stt']} {NGAN[d['id']]}" for d in DIEM if d['ngay'] == i)
    cot += f'<h3 style="color:{MAU_NGAY[i]}">{ng["ten"]} · {ng["chu_de"]}</h3><p>{ds}</p>'
S('ban-do', 'bando', f'''<p class="nhan">BẢN ĐỒ VẼ TAY</p>
<h2>Mười hai điểm, đánh số theo thứ tự đi</h2>
<div class="khung">{svg_ban_do()}
{chr(10).join(lab)}
</div>
<div class="cot">
<p style="font-size:26px; color:#3F4962;">Tìm số trên bản đồ, rồi lật tới trang có cùng số để xem chi tiết.</p>
{cot}
<p class="ghi">Vòng tròn bên phải là thị trấn phóng to. Bản đồ vẽ tay, vị trí gần đúng, không dùng để dẫn đường.</p>
</div>''', 'Bản đồ dựng từ toạ độ gần đúng của 12 điểm. Thị trấn được phóng to ở góc trên bên phải.')

# ============ 8. LỊCH TRÌNH ============
cols = ''
for i, ng in enumerate(D['tour']['ngay']):
    li = ''
    for m in ng['muc']:
        if m.get('chang'): li += f'<li><span style="color:#6B7389">{E(m["ten"])}: {E(m["tg"])}</span></li>'
        else:
            d = next(x for x in DIEM if x['id'] == m['diem'])
            li += f'<li><b>{m["gio"]}</b> · {d["stt"]}. {E(d["ten"])}</li>'
    c = ['dat', 'cham', 'xanh'][i]
    cols += f'<div class="the {c}"><p class="so" style="color:{MAU_NGAY[i]}">{ng["ten"]}</p><h3>{E(ng["chu_de"])}</h3><ul style="font-size:24px; list-style:none; padding-left:0;">{li}</ul></div>'
S('lich-trinh', '', f'''<p class="nhan">LỊCH TRÌNH GỢI Ý</p>
<h2>Ba ngày hai đêm, đi thong thả</h2>
<div class="hang" style="margin-top:30px; gap:26px;">{cols}</div>''')

# ============ 9–20. MƯỜI HAI ĐIỂM ============
def so_dong(ds, cpl=64): return sum((len(x) + cpl - 1) // cpl for x in ds)
for d in DIEM:
    k = d['id']
    goc = ''.join(f'<li>{E(x)}</li>' for x in d['goc'])
    luu = ''.join(f'<li>{E(x)}</li>' for x in d['luuy'])
    dong = so_dong(d['goc']) + so_dong(d['luuy']) + so_dong([d['tom']], 60) + so_dong([d['dilai']], 64)
    canh = ''
    if dong + so_dong(d['canh']) <= 12:
        canh = '<p class="muc" style="color:#13254D">CẢNH QUAY NGẮN</p><ul>' + ''.join(f'<li>{E(x)}</li>' for x in d['canh']) + '</ul>'
    cao = f'{d["cao"]:,}'.replace(',', '.')
    body = f'''<img class="lon" src="{I(k+'-a')}" alt="{E(d['ten'])}, ảnh toàn cảnh">
<img class="nho" src="{I(k+'-b')}" alt="{E(d['ten'])}, góc chụp mẫu">
<div class="vt"><p>Vị trí trên bản đồ</p>{svg_vi_tri(k)}</div>
<p class="nguon-anh" style="left:72px; top:586px;">Ảnh sưu tầm</p>
<div class="noi">
<p class="nhan" style="color:{MAU_NGAY[d['ngay']]}">ĐIỂM {d['stt']:02d} · NGÀY {d['ngay']+1} · {d['gio']} · CAO {cao} M</p>
<h2>{E(d['ten'])}</h2>
<p class="tom">{E(d['tom'])}</p>
<p class="muc">GÓC CHỤP ĐẸP</p><ul>{goc}</ul>
{canh}
<p class="muc luu">LƯU Ý THẬT</p><ul>{luu}</ul>
<p class="di"><b>Đi lại:</b> {E(d['dilai'])}</p>
</div>'''
    S(f'd{d["stt"]:02d}', 'diem', body)

# ============ HÀNH LÝ ============
S('hanh-ly', '', '''<p class="nhan">TRƯỚC KHI ĐI</p>
<h2>Danh sách hành lý nên in ra</h2>
<div class="hang" style="margin-top:30px;">
<div class="the"><h3>Giấy tờ và tiền</h3><ul><li>Căn cước của cả nhà, giấy khai sinh của trẻ nhỏ</li><li>Tiền mặt mệnh giá nhỏ để mua ở bản</li><li>Vé xe, xác nhận đặt phòng lưu trong điện thoại</li><li>Bảo hiểm du lịch nếu có</li></ul></div>
<div class="the xanh"><h3>Quần áo</h3><ul><li>Áo khoác gió, thêm áo ấm từ tháng 10 đến tháng 3</li><li>Giày đế bám, đã đi quen chân</li><li>Áo mưa mỏng, mũ, khăn, găng tay mùa lạnh</li><li>Một bộ màu nổi để lên ảnh trên nền xanh</li></ul></div>
<div class="the dat"><h3>Đồ nhỏ hay quên</h3><ul><li>Sạc dự phòng, vì trời lạnh pin tụt nhanh</li><li>Thuốc say xe và thuốc riêng của từng người</li><li>Kem chống nắng, son dưỡng, kem dưỡng ẩm</li><li>Túi chống nước cho điện thoại, bình nước</li></ul></div>
</div>
<p class="ghi">Trên đỉnh Fansipan lạnh hơn thị trấn khoảng 8–10 °C và gió mạnh, kể cả giữa mùa hè.</p>''')

# ============ KHÓ KHĂN ============
S('kho-khan', '', '''<p class="nhan">NÓI THẬT VỚI NHAU</p>
<h2>Sáu khó khăn hay gặp và cách xử lý</h2>
<table>
<tr><th style="width:30%">Khó khăn</th><th>Cách xử lý</th></tr>
<tr><td><b>Sương mù che hết cảnh</b></td><td>Xem dự báo mỗi sáng và sẵn sàng đổi thứ tự các ngày. Fansipan nên đi chuyến sớm.</td></tr>
<tr><td><b>Được mời mua hàng liên tục</b></td><td>Nếu không mua, hãy từ chối nhẹ nhàng ngay từ đầu. Đừng hứa “lát nữa mua”.</td></tr>
<tr><td><b>Say xe trên đèo</b></td><td>Ăn nhẹ, uống thuốc trước 30 phút, ngồi ghế trước và nhìn xa về phía trước.</td></tr>
<tr><td><b>Lạnh và gió trên núi cao</b></td><td>Mặc nhiều lớp mỏng thay vì một áo dày. Người có bệnh tim mạch nên hỏi bác sĩ trước.</td></tr>
<tr><td><b>Đường bản trơn sau mưa</b></td><td>Đi giày đế bám, có thể thuê ủng ở đầu bản. Người đau khớp gối nên chọn chặng ngắn.</td></tr>
<tr><td><b>Đông và giá cao dịp lễ</b></td><td>Đi giữa tuần nếu được. Đặt xe và phòng sớm, luôn hỏi giá trước khi ăn, mua hoặc thuê.</td></tr>
</table>''')

# ============ CHỤP ẢNH ============
S('chup-anh', '', '''<p class="nhan">MẸO CHỤP ẢNH</p>
<h2>Để ảnh đẹp mà vẫn được lòng người bản</h2>
<div class="hang" style="margin-top:30px;">
<div class="the xanh"><h3>Năm mẹo dễ làm</h3><ul><li>Chụp lúc 6–8 giờ sáng và 16–17 giờ 30, nắng xiên và ít người</li><li>Mặc đỏ, vàng hoặc trắng để nổi trên nền núi xanh</li><li>Để người nhỏ trong khung hình, cảnh mới thấy lớn</li><li>Gặp mù thì chuyển sang chụp cận và chân dung</li><li>Lau ống kính thường xuyên vì hơi ẩm bám rất nhanh</li></ul></div>
<div class="the dat"><h3>Phép lịch sự khi chụp</h3><ul><li>Xin phép trước khi chụp cận mặt người dân, nhất là người lớn tuổi</li><li>Cân nhắc trước khi cho tiền hay kẹo để được chụp ảnh trẻ em</li><li>Không bước xuống ruộng lúa, không hái hoa màu để tạo dáng</li><li>Thuê trang phục dân tộc thì mặc ngay ngắn, tôn trọng</li><li>Mua một món nhỏ là cách cảm ơn tự nhiên nhất</li></ul></div>
</div>''')

# ============ ẨM THỰC ============
S('am-thuc', '', '''<p class="nhan">ĂN GÌ Ở SA PA</p>
<h2>Sáu món nên thử một lần</h2>
<div class="hang" style="margin-top:30px;">
<div class="the"><h3>Lẩu cá hồi, cá tầm</h3><p>Cá nước lạnh nuôi ngay vùng núi. Hợp nhất cho bữa tối se lạnh của cả nhà.</p></div>
<div class="the xanh"><h3>Đồ nướng chợ đêm</h3><p>Thịt xiên, trứng, khoai, cơm lam nướng trên than. Vừa ăn vừa sưởi tay.</p></div>
<div class="the dat"><h3>Thắng cố</h3><p>Món truyền thống của người H’Mông, vị khá mạnh. Nên gọi phần nhỏ để thử trước.</p></div>
</div>
<div class="hang" style="margin-top:28px;">
<div class="the cham"><h3>Lợn cắp nách</h3><p>Lợn bản thả rông, thịt săn chắc. Thường quay hoặc nướng, chấm chẩm chéo.</p></div>
<div class="the"><h3>Rau vùng cao</h3><p>Su su, cải mèo, mầm đá khi vào mùa. Đơn giản nhưng ngọt và giòn.</p></div>
<div class="the xanh"><h3>Rượu táo mèo</h3><p>Chua nhẹ, thơm, hay được mua làm quà. Người lái xe xin đừng uống.</p></div>
</div>
<p class="ghi">Hỏi giá và xem thực đơn có niêm yết trước khi gọi món, nhất là hải sản và cá tính theo cân.</p>''')

# ============ ƯU ĐÃI ============
S('uu-dai', 'dem', '''<div class="trai">
<p class="nhan">QUÀ THỨ HAI DÀNH CHO BẠN</p>
<h2>Muốn có người lo trọn chuyến này?</h2>
<p class="dan">Trip Xin Chào tổ chức đúng hành trình trong cuốn cẩm nang, cùng đối tác lữ hành tại Lào Cai.</p>
<ul style="margin-top:26px;">
<li>Báo giá ghi rõ đã gồm gì và chưa gồm gì</li>
<li>Một đầu mối người thật trả lời bạn trước, trong và sau chuyến đi</li>
<li>Lịch trình chỉnh theo nhà có trẻ nhỏ hoặc người lớn tuổi</li>
</ul>
</div>
<div class="ve">
<p style="font-size:24px; letter-spacing:3px; font-weight:600;">VOUCHER TẶNG KÈM CẨM NANG</p>
<p class="lon2">Giảm 10%</p>
<p><b>tối đa 250.000đ mỗi khách</b></p>
<p class="ma">SAPA10</p>
<p><b>Sa Pa 3 ngày 2 đêm</b></p>
<p>Giá niêm yết: [_.___.___ đ] một khách</p>
<p>Giá sau voucher: <b>[_.___.___ đ]</b> một khách</p>
<p class="ghi">Hạn dùng tới [__/__/2027]. Mỗi đơn dùng một mã, không cộng dồn với ưu đãi khác.</p>
</div>''', 'Giá và hạn dùng đang để trống chờ công ty điền sau khi chốt với đối tác.')

# ============ LIÊN HỆ ============
S('lien-he', '', f'''<p class="nhan">BƯỚC TIẾP THEO</p>
<h2>Quét mã để nhận tư vấn và giữ voucher</h2>
<img class="qr" src="{I('qr')}" alt="Mã QR mở trang để lại thông tin trên tripxinchao.com, kèm mã SAPA10">
<div class="ben-qr">
<div class="hang" style="margin-top:0; gap:24px;">
<div class="the"><p class="so">1</p><p>Quét mã bằng máy ảnh điện thoại hoặc Zalo.</p></div>
<div class="the xanh"><p class="so">2</p><p>Để lại tên, số điện thoại và ngày bạn định đi.</p></div>
<div class="the dat"><p class="so">3</p><p>Trong [__ giờ] có người gọi lại, kèm mã SAPA10.</p></div>
</div>
<p style="margin-top:36px;"><b>Website:</b> tripxinchao.com</p>
<p><b>Zalo:</b> [số Zalo chính thức] · <b>Điện thoại:</b> [số hotline]</p>
<p class="ghi">Trip Xin Chào · Công ty TNHH Innersa Global · Lào Cai</p>
</div>''', 'Số Zalo, hotline và thời gian gọi lại đang để trống chờ công ty điền.')

# ============ NGUỒN ============
S('nguon', '', '''<p class="nhan">NGUỒN VÀ NGÀY CẬP NHẬT</p>
<h2>Cuốn cẩm nang này được làm thế nào</h2>
<div class="hang" style="margin-top:30px;">
<div class="the"><h3>Thông tin</h3><p>Tổng hợp trong tháng 12/2026 từ hiểu biết tại địa phương và các trang du lịch. Giá vé là giá tham khảo, có thể đã đổi.</p></div>
<div class="the xanh"><h3>Bản đồ</h3><p>Vẽ tay từ toạ độ gần đúng của từng điểm. Dùng để hình dung hành trình, không dùng để dẫn đường.</p></div>
<div class="the dat"><h3>Hình ảnh</h3><p>Ảnh sưu tầm từ Pinterest, thuộc về tác giả của từng ảnh. Chúng tôi sẽ thay bằng ảnh tự chụp ở bản cập nhật sau.</p></div>
</div>
<p class="ghi">Thấy thông tin nào chưa đúng, xin nhắn cho chúng tôi qua tripxinchao.com. Chúc bạn và cả nhà một chuyến đi bình an.</p>''')

# ---------- ghi tệp ----------
for sid, h in SL:
    open(os.path.join(RA, 'slides', sid + '.html'), 'w', encoding='utf-8').write(h)
open(os.path.join(RA, 'deck.css'), 'w', encoding='utf-8').write(CSS)
order = [s for s, _ in SL]
deck = {"v": 5, "createdOnFiles": {"v": 1, "at": "2026-12-11T18:53:43Z"}, "lists": "css", "format": {"v": 1, "shared": ["project/deck.css"]},
        "title": "Cẩm nang Sa Pa – Quà tặng Trip Xin Chào", "order": order, "cover": "bia",
        "sections": {"s1": {"description": "Mở đầu: bìa và cách dùng cuốn cẩm nang.", "start": "bia"},
                     "s2": {"description": "Chuẩn bị: Sa Pa một phút, mùa đi, đường đi và chi phí.", "start": "tong"},
                     "s3": {"description": "Bản đồ vẽ tay, lịch trình ba ngày và mười hai điểm đến.", "start": "ban-do"},
                     "s4": {"description": "Mẹo: hành lý, khó khăn hay gặp, chụp ảnh và ẩm thực.", "start": "hanh-ly"},
                     "s5": {"description": "Ưu đãi 10%, mã QR liên hệ và nguồn thông tin.", "start": "uu-dai"}},
        "faces": {"playfair-display": {"family": "Playfair Display", "href": "https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Be+Vietnam+Pro:wght@400;600;700&display=swap"},
                  "be-vietnam-pro": {"family": "Be Vietnam Pro", "href": "https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Be+Vietnam+Pro:wght@400;600;700&display=swap"}},
        "designSystems": []}
json.dump(deck, open(os.path.join(RA, 'deck.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---------- bản xem thử / in PDF tại chỗ ----------
inv = {v: k for k, v in A.items()}
import re
def tai_cho(h):
    return re.sub(r'/_blob/([0-9a-f]{32})', lambda m: 'up/' + inv[m.group(1)] + ('.png' if inv[m.group(1)] in ('qr', 'vien', 'vien-ngang') else '.jpg'), h)
page = ['<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Be+Vietnam+Pro:wght@400;600;700&display=swap">',
        '<style>@page{size:1920px 1080px;margin:0} *{box-sizing:content-box} html,body{margin:0;padding:0} h1,h2,h3,p,ul,ol{margin:0} table{border-collapse:collapse} th,td{padding:0.35em 0.6em;border-bottom:1px solid #D8CFB8;vertical-align:top} section{position:relative;width:1920px;height:1080px;overflow:hidden;box-sizing:border-box;page-break-after:always;break-after:page} section>*{box-sizing:border-box} aside{display:none} img{display:block}',
        CSS, '</style></head><body>'] + [tai_cho(h) for _, h in SL] + ['</body></html>']
open(os.path.join(GOC, 'xem-sapa.html'), 'w', encoding='utf-8').write('\n'.join(page))
print(len(SL), 'slide;', max(len(h) for _, h in SL), 'byte lớn nhất')
