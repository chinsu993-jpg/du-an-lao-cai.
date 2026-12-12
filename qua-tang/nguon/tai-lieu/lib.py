import html, os, json
E_ = html.escape
CSS = """
@page{size:794px 1123px;margin:0}
*{box-sizing:border-box} body{margin:0;font-family:'Be Vietnam Pro',sans-serif;color:#13254D;background:#FBF7EC}
h1,h2,h3{font-family:'Playfair Display',serif;margin:0;color:#13254D}
.page{position:relative;width:794px;height:1123px;overflow:hidden;page-break-after:always;background:#FBF7EC;padding:70px 64px 90px}
.page .band{position:absolute;left:0;top:0;width:794px;height:23px;object-fit:cover}
.nhan{font-size:13.5px;letter-spacing:2.5px;font-weight:600;color:#A6492F;margin:0 0 6px}
h2{font-size:36px;line-height:1.2;margin-bottom:18px} h3{font-size:21px;margin:16px 0 8px}
p{font-size:17.5px;line-height:1.6;margin:0 0 14px;color:#2E3A5C} ul{margin:0 0 10px;padding-left:20px} li{font-size:17.5px;line-height:1.55;margin-bottom:9px;color:#2E3A5C}
table{width:100%;border-collapse:collapse;margin:8px 0 12px} th{background:#13254D;color:#FBF7EC;font-size:15px;text-align:left;padding:10px 11px} td{font-size:15.5px;padding:10px 11px;border-bottom:1px solid #D8CFB8;vertical-align:top;line-height:1.45}
.cho{background:#FFF4C7;color:#6b4e00;padding:0 4px;border-radius:3px}
.luu{background:#F3EAD3;border-left:5px solid #A6492F;padding:14px 18px;margin:16px 0;border-radius:4px} .luu p{margin:0}
.xanh{background:#E3EFE7;border-left-color:#176B50}
.luoi{display:flex;gap:14px} .the{flex:1;background:#F3EAD3;border-top:4px solid #176B50;padding:10px 14px;border-radius:4px} .the h3{margin-top:0}
.chan{position:absolute;left:64px;right:64px;bottom:34px;display:flex;justify-content:space-between;font-size:11px;color:#7a8199}
.bia{padding:0;background:#13254D} .bia img.nen{position:absolute;inset:0;width:100%;height:1123px;object-fit:cover;opacity:.55}
.bia .chu{position:absolute;left:64px;right:64px;bottom:150px} .bia h1{color:#FBF7EC;font-size:50px;line-height:1.12} .bia .nhan{color:#DDB877} .bia p{color:#F3EAD3;font-size:17px}
.bia .band{top:auto;bottom:0}
.anh{width:100%;height:230px;object-fit:cover;border-radius:6px;margin:6px 0 12px}
"""
def blk(b):
    k=b[0]
    if k=='p': return f'<p>{b[1]}</p>'
    if k=='h3': return f'<h3>{b[1]}</h3>'
    if k=='ul': return '<ul>'+''.join(f'<li>{x}</li>' for x in b[1])+'</ul>'
    if k=='tb':
        h=b[1]; rows=b[2]
        return '<table><tr>'+''.join(f'<th>{c}</th>' for c in h)+'</tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</table>'
    if k=='luu': return f'<div class="luu"><p>{b[1]}</p></div>'
    if k=='ok': return f'<div class="luu xanh"><p>{b[1]}</p></div>'
    if k=='img': return f'<img class="anh" src="{b[1]}">'
    if k=='the': return '<div class="luoi">'+''.join(f'<div class="the"><h3>{t}</h3>{x}</div>' for t,x in b[1])+'</div>'
    return ''
def build(name, ten, phu, bia, pages, cuoi):
    out=[f'<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Be+Vietnam+Pro:wght@400;600;700&display=swap"><style>{CSS}</style></head><body>']
    out.append(f'<section class="page bia"><img class="nen" src="{bia}"><div class="chu"><p class="nhan">QUÀ TẶNG TỪ TRIP XIN CHÀO</p><h1>{ten}</h1><p>{phu}</p><p style="font-size:13px">Cập nhật tháng 12/2026 · Trip Xin Chào, Công ty TNHH Innersa Global · Lào Cai</p></div><img class="band" src="vien-ngang.png"></section>')
    n=2
    for p in pages:
        out.append(f'<section class="page"><img class="band" src="vien-ngang.png"><p class="nhan">{p["e"]}</p><h2>{p["t"]}</h2>'+''.join(blk(b) for b in p['b'])+f'<div class="chan"><span>Trip Xin Chào · {ten}</span><span>{n:02d}</span></div></section>')
        n+=1
    out.append(cuoi(n)); out.append('</body></html>')
    open(f'{name}.html','w',encoding='utf-8').write('\n'.join(out))
def cuoi_ma(ma, tour):
    def f(n):
        return f'''<section class="page"><img class="band" src="vien-ngang.png"><p class="nhan">BƯỚC TIẾP THEO</p><h2>Muốn có người lo trọn chuyến?</h2>
<p>Trip Xin Chào ở Lào Cai, cùng đối tác lữ hành tổ chức các chuyến đi từ Lào Cai. Bạn tặng mình vài phút, mình gửi báo giá ghi rõ giá đã gồm và chưa gồm.</p>
<div class="luu xanh"><p><b>Voucher giảm 10%</b> cho {tour}. Mã: <b>{ma}</b>. Giảm thật 10% trên giá niêm yết, mỗi đơn một mã, không cộng dồn. Hạn dùng tới <span class="cho">[__/__/2027]</span>.</p></div>
<div style="display:flex;gap:24px;align-items:center;margin-top:18px"><img src="qr.png" style="width:190px;height:190px;border:1px solid #D8CFB8"><div><p><b>Quét mã</b> bằng máy ảnh điện thoại hoặc Zalo, để lại tên và số điện thoại.</p><p>Website: tripxinchao.com</p><p>Zalo: <span class="cho">[số Zalo chính thức]</span><br>Điện thoại: <span class="cho">[số hotline]</span></p><p>Trong <span class="cho">[__ giờ]</span> làm việc có người gọi lại.</p></div></div>
<div class="chan"><span>Trip Xin Chào</span><span>{n:02d}</span></div></section>'''
    return f
