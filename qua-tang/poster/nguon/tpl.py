from icons import *

def ico_svg(d):
    return f'<svg viewBox="-36 -36 72 72" width="64" height="64"><circle r="34" fill="#fff" stroke="{Y}" stroke-width="3"/>{d}</svg>'
def mk_cards(L):
    o=''
    for t,cd,c,img,ds in L:
        li=''.join(f'<li><span class="so" style="background:{c}">{n}</span>{x}</li>' for n,x in ds)
        o+=f'<div class="ngay"><div class="tab"><span class="nt" style="background:{c}">{t}</span><span class="cd">{cd}</span></div><img src="{img}"><ul>{li}</ul></div>'
    return o
def mk_pol(L): return ''.join(f'<div class="pol" style="transform:rotate({r}deg)"><img src="{f}"><p>{t}</p></div>' for f,t,r in L)
def render(out,C):
    HTML=f'''<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;800&family=Be+Vietnam+Pro:wght@400;600;700&family=Dancing+Script:wght@700&display=swap">
<style>
*{{box-sizing:border-box;margin:0;padding:0}} body{{width:1240px;background:{P};font-family:'Be Vietnam Pro',sans-serif;color:{N}}}
#p{{position:relative;width:1240px;background:{P};overflow:hidden;padding-bottom:0}}
.hero{{position:absolute;right:0;top:0;width:760px;height:400px;object-fit:cover;-webkit-mask-image:linear-gradient(to right,transparent 0,#000 55%),linear-gradient(to bottom,#000 70%,transparent 100%);-webkit-mask-composite:source-in;mask-composite:intersect}}
.dau{{position:relative;padding:44px 48px 0;height:372px}}
.nho{{font-size:22px;letter-spacing:8px;font-weight:600}}
.to{{font-family:'Playfair Display',serif;font-weight:800;font-size:150px;line-height:1;letter-spacing:2px}}
.vi{{font-family:'Dancing Script',cursive;font-size:92px;color:{R};line-height:.95;margin-top:-6px}}
.rb{{display:inline-block;background:{N};color:{P};font-size:17px;letter-spacing:3px;font-weight:600;padding:9px 22px;margin-top:16px;clip-path:polygon(0 0,100% 0,97.5% 50%,100% 100%,0 100%,2.5% 50%)}}
.hang{{display:flex;gap:22px;padding:0 40px;margin-top:18px}}
.bd{{width:780px;height:580px;border-radius:22px;box-shadow:0 6px 18px rgba(19,37,77,.18);border:4px solid #fff}}
.hop{{flex:1;background:#fff;border-radius:22px;padding:22px 20px;box-shadow:0 6px 18px rgba(19,37,77,.12);display:flex;flex-direction:column}}
.hop h3{{font-family:'Playfair Display',serif;font-size:27px;text-align:center}}
.bon{{display:grid;grid-template-columns:1fr 1fr;gap:12px 6px;margin-top:14px;text-align:center;font-size:15px;font-weight:600}}
.cg{{margin-top:16px;border-top:2px dashed {Y};padding-top:14px}} .cg p{{font-size:16px;margin-bottom:9px;display:flex;align-items:center;gap:10px}}
.vach{{width:44px;height:0;border-top:5px dotted}} .tay{{font-family:'Dancing Script',cursive;font-size:30px;color:{R};text-align:center;margin-top:auto;line-height:1.1}}
.ngay{{flex:1;background:#fff;border-radius:20px;padding:14px 14px 16px;box-shadow:0 6px 18px rgba(19,37,77,.12)}}
.tab{{display:flex;align-items:center;gap:10px;margin-bottom:10px}} .nt{{color:#fff;font-weight:700;font-size:17px;padding:6px 13px;border-radius:8px;letter-spacing:1px}} .cd{{font-family:'Playfair Display',serif;font-size:21px;font-weight:700}}
.ngay img{{width:100%;height:190px;object-fit:cover;border-radius:12px}}
.ngay ul{{list-style:none;margin-top:12px}} .ngay li{{font-size:17.5px;display:flex;align-items:center;gap:10px;margin-bottom:9px}}
.so{{flex:none;width:27px;height:27px;border-radius:50%;color:#fff;font-weight:700;font-size:14px;display:flex;align-items:center;justify-content:center}}
.pols{{display:flex;gap:16px;align-items:center;padding-top:8px}} .pol{{background:#fff;padding:9px 9px 4px;box-shadow:0 5px 14px rgba(19,37,77,.22);width:196px}} .pol img{{width:178px;height:170px;object-fit:cover;display:block}} .pol p{{font-family:'Dancing Script',cursive;font-size:24px;text-align:center;color:{N}}}
.meo{{width:270px;background:#FFF6DA;border-radius:20px;padding:16px 18px;border:2px dashed {Y}}} .meo h3{{font-family:'Playfair Display',serif;font-size:24px;text-align:center;margin-bottom:8px}} .meo li{{font-size:16px;line-height:1.35;margin:0 0 7px 18px}}
.ve{{position:relative;margin:26px 40px 0;background:{N};color:{P};border-radius:20px;display:flex;align-items:center;padding:22px 34px;gap:28px;-webkit-mask-image:radial-gradient(circle 20px at 0 50%,transparent 98%,#000),radial-gradient(circle 20px at 100% 50%,transparent 98%,#000);-webkit-mask-composite:source-in}}
.ve .lon{{font-family:'Playfair Display',serif;font-weight:800;font-size:76px;color:{Y};line-height:1}} .ve .ma{{display:inline-block;border:3px dashed {Y};padding:6px 20px;font-size:32px;font-weight:700;letter-spacing:6px;margin-top:8px}}
.ve p{{font-size:18px;line-height:1.5}} .ve .qr{{width:150px;height:150px;border-radius:10px;border:6px solid #fff;margin-left:auto}} .ngan{{align-self:stretch;border-left:3px dashed rgba(251,247,236,.5)}}
.cuoi{{margin-top:22px;position:relative;height:74px}} .cuoi img{{position:absolute;left:0;bottom:0;width:1240px;height:36px;object-fit:cover}} .cuoi{{height:auto;padding-bottom:46px}} .cuoi p{{text-align:center;font-size:13.5px;line-height:1.5;color:#5a6480;padding:6px 60px 0}}
.tde{{font-family:'Dancing Script',cursive;font-size:38px;color:{R};padding:22px 48px 0}}
</style></head><body><div id="p">
<img class="hero" src="{C["hero"]}">
<div class="dau"><p class="nho">HÀNH TRÌNH</p><p class="to" style="font-size:{C.get("to_size",150)}px">{C["to"]}</p><p class="vi">{C["vi"]}</p><p class="rb">{C["rb"]}</p></div>
<div class="hang"><div class="bd">{C["map"]}</div>
<div class="hop"><h3>{C["hop"]}</h3>
<div class="bon">{C["bon"]}</div>
<div class="cg">{C["cg"]}</div>
<img src="{C["hop_img"]}" style="width:100%;height:150px;object-fit:cover;border-radius:12px;margin-top:10px"><p class="tay">{C["tay"]}</p></div></div>
<div class="hang">{C["cards"]}</div>
<p class="tde">Góc chụp mang về</p>
<div class="hang" style="margin-top:4px;align-items:stretch"><div class="pols">{C["pol"]}</div>
<div class="meo" style="margin-left:auto"><h3>Mẹo nhỏ</h3><ul>{C["meo"]}</ul></div></div>
<div class="ve"><div><p style="letter-spacing:4px;font-weight:600;font-size:15px">VOUCHER TẶNG KÈM</p><p class="lon">GIẢM 10%</p></div><div class="ngan"></div>
<div>{C["ve"]}<p class="ma">{C["ma"]}</p><p style="font-size:15px;margin-top:8px;opacity:.85">Hạn dùng: ____ / ____ / 2027</p></div>
<div style="margin-left:auto;text-align:right"><p style="font-weight:700;font-size:20px">Quét để giữ voucher</p><p>tripxinchao.com</p></div><img class="qr" src="{C["qr"]}" style="margin-left:0"></div>
<div class="cuoi"><p>{C["chan"]}</p><img src="vien-ngang.png"></div>
</div></body></html>'''
    open(out+'.html','w',encoding='utf-8').write(HTML)

