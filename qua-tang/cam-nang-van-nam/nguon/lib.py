N='#13254D';G='#176B50';Y='#DDB877';R='#A6492F';P='#FBF7EC';C='#F3EAD3'
def im(n): return f'i/{n}.jpg'
TORN='polygon(0 3%,4% 0,9% 2%,15% 0,22% 3%,30% 1%,38% 3%,46% 0,55% 2%,63% 0,71% 3%,80% 1%,88% 3%,95% 0,100% 2%,99% 12%,100% 24%,98% 37%,100% 50%,99% 63%,100% 76%,98% 88%,100% 97%,94% 100%,87% 98%,79% 100%,70% 97%,61% 100%,52% 98%,43% 100%,34% 97%,25% 100%,16% 98%,8% 100%,0 97%,2% 85%,0 72%,1% 58%,0 45%,2% 32%,0 18%)'
def stamp(txt1,txt2,size=210,col=R,rot=-12,style=''):
    return f'''<svg class="stamp" style="width:{size}px;height:{size}px;transform:rotate({rot}deg);{style}" viewBox="-100 -100 200 200">
<circle r="94" fill="none" stroke="{col}" stroke-width="4"/><circle r="84" fill="none" stroke="{col}" stroke-width="1.5" stroke-dasharray="3 4"/><circle r="52" fill="none" stroke="{col}" stroke-width="1.5"/>
<path id="st{size}{rot}" d="M-68,0 A68,68 0 1,1 68,0" fill="none"/><path id="sb{size}{rot}" d="M-70,8 A70,70 0 0,0 70,8" fill="none"/>
<g fill="{col}" font-family="Be Vietnam Pro" font-weight="700" font-size="15" letter-spacing="3"><text><textPath href="#st{size}{rot}" startOffset="50%" text-anchor="middle">{txt1}</textPath></text>
<text font-size="13"><textPath href="#sb{size}{rot}" startOffset="50%" text-anchor="middle" dominant-baseline="hanging">{txt2}</textPath></text></g>
<path d="M-34,14 L-14,-22 L0,-4 L12,-18 L34,14 Z" fill="none" stroke="{col}" stroke-width="3" stroke-linejoin="round"/><path d="M-40,22 H40" stroke="{col}" stroke-width="3"/><circle cx="22" cy="-26" r="6" fill="none" stroke="{col}" stroke-width="2.5"/></svg>'''
def plane(d,w=1920,h=1080,col='#fff',px=0,py=0,rot=0):
    return f'''<svg class="abs" style="left:0;top:0" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><path d="{d}" fill="none" stroke="{col}" stroke-width="3.5" stroke-dasharray="4 13" stroke-linecap="round"/>
<g transform="translate({px},{py}) rotate({rot}) scale(2.6)" fill="{col}"><path d="M0,-12 L3,-3 L13,3 L13,6 L3,3 L2,10 L5,13 L5,15 L0,13 L-5,15 L-5,13 L-2,10 L-3,3 L-13,6 L-13,3 L-3,-3 Z"/></g></svg>'''
def num(n,s=54,bg=R): return f'<span class="num" style="width:{s}px;height:{s}px;font-size:{int(s*.52)}px;background:{bg}">{n}</span>'
BOOK='CẨM NANG SA PA'
def foot(n,dark=False):
    return f'<div class="foot{" dk" if dark else ""}"><span>TRIP XIN CHÀO · {BOOK}</span><span>{n:02d} / 12</span></div><div class="band"></div>'
def tag(t,bg=N): return f'<span class="tag" style="background:{bg}">{t}</span>'
def note(title,items,style='',rot=0,bg='#FFFDF6'):
    li=''.join(f'<li>{x}</li>' for x in items)
    return f'<div class="note" style="transform:rotate({rot}deg);{style}"><div class="pin"></div><div class="nin" style="background:{bg}"><h4>{title}</h4><ul>{li}</ul></div></div>'
def pol(n,cap,style,rot=0): return f'<div class="pol" style="transform:rotate({rot}deg);{style}"><img src="{im(n)}"><p>{cap}</p></div>'
def rp(n,style,rot=0,extra=''): return f'<div class="rp" style="transform:rotate({rot}deg);{style}"><img src="{im(n)}">{extra}</div>'

CSS=f'''
@page{{size:1920px 1080px;margin:0}} *{{box-sizing:border-box;margin:0;padding:0}} body{{background:#888;font-family:'Be Vietnam Pro',sans-serif;color:{N}}}
.pg{{width:1920px;height:1080px;position:relative;overflow:hidden;background:{P};page-break-after:always;break-after:page}}
.abs{{position:absolute}} .bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.script{{font-family:'Dancing Script',cursive;font-weight:700;line-height:1.05}}
.kick{{font-size:24px;letter-spacing:7px;font-weight:700}}
.h1{{font-family:'Playfair Display',serif;font-weight:900;font-size:124px;line-height:1.02;color:{N}}}
.tag{{display:inline-block;color:#fff;font-size:24px;font-weight:700;letter-spacing:5px;padding:9px 22px;border-radius:40px}}
.num{{display:inline-flex;align-items:center;justify-content:center;border-radius:50%;color:#fff;font-weight:700;flex:none;border:3px solid #fff;box-shadow:0 2px 8px rgba(0,0,0,.25)}}
.band{{position:absolute;left:0;right:0;bottom:0;height:18px;background:url(i/vien-ngang.png) repeat-x left center/auto 18px}}
.foot{{position:absolute;left:100px;right:100px;bottom:34px;display:flex;justify-content:space-between;font-size:18px;letter-spacing:4px;font-weight:600;color:{N};opacity:.6}} .foot.dk{{color:#fff;opacity:.75}}
.stamp{{flex:none}}
.chip{{background:rgba(255,255,255,.14);border:1.5px solid rgba(255,255,255,.55);backdrop-filter:blur(6px);border-radius:18px;padding:12px 22px;color:#fff;display:flex;align-items:center;gap:14px}}
.chip b{{font-family:Anton;font-size:46px;color:{Y};font-weight:400}} .chip span{{font-size:22px;font-weight:600;line-height:1.2;max-width:150px}}
.rp{{border-radius:26px;overflow:hidden;border:7px solid #fff;box-shadow:0 14px 34px rgba(19,37,77,.3);position:relative;flex:none}} .rp img{{width:100%;height:100%;object-fit:cover;display:block}}
.cap{{position:absolute;left:0;right:0;bottom:0;padding:44px 16px 14px;background:linear-gradient(0deg,rgba(19,37,77,.9),rgba(19,37,77,0));color:#fff;display:flex;gap:12px;align-items:center}}
.cap b{{display:block;font-size:26px}} .cap i{{font-style:normal;font-size:19px;opacity:.9;line-height:1.25;display:block}}
.facts{{display:flex;gap:40px;width:1060px}} .facts div{{flex:1;border-top:4px solid {Y};padding-top:14px}} .facts b{{display:block;font-family:'Playfair Display';font-size:38px}} .facts span{{font-size:23px;line-height:1.35;color:#42506b}}
.tip{{background:{Y};color:{N};font-size:24px;font-weight:600;line-height:1.35;padding:16px 24px;border-radius:18px;transform:rotate(-1.5deg)}}
.note{{position:relative;filter:drop-shadow(0 10px 18px rgba(0,0,0,.28))}} .nin{{clip-path:{TORN};padding:44px 34px 38px}}
.note h4{{font-family:'Playfair Display';font-size:38px;color:{R};margin-bottom:8px}} .note ul{{list-style:none}} .note li{{font-size:24px;line-height:1.35;padding:7px 0 7px 26px;position:relative;border-bottom:1.5px dashed #d9c9a3}} .note li:last-child{{border:0}}
.note li:before{{content:'';position:absolute;left:2px;top:19px;width:10px;height:10px;background:{G};transform:rotate(45deg)}}
.pin{{position:absolute;left:50%;top:-6px;width:120px;height:36px;margin-left:-60px;background:rgba(221,184,119,.85);transform:rotate(-3deg);z-index:2}}
.row3{{display:grid;grid-template-columns:repeat(4,1fr);gap:22px}} .row3 div{{border-top:4px solid {Y};padding-top:12px}} .row3 b{{display:block;font-family:'Playfair Display';font-size:30px;color:{N}}} .row3 span{{font-size:21px;line-height:1.35;color:#42506b}}
.col div{{display:flex;gap:20px;align-items:baseline;padding:13px 0;border-bottom:2px dashed #cdb98b}} .col b{{font-family:'Playfair Display';font-size:32px;width:190px;flex:none;color:{G}}} .col span{{font-size:23px;line-height:1.35}}
.dia{{position:absolute;transform:rotate(45deg);overflow:hidden;border:8px solid #fff;box-shadow:0 12px 30px rgba(19,37,77,.3)}} .dia img{{width:142%;height:142%;margin:-21%;object-fit:cover;transform:rotate(-45deg)}}
.pol{{background:#fff;padding:12px 12px 6px;box-shadow:0 12px 26px rgba(19,37,77,.28)}} .pol img{{width:100%;height:230px;object-fit:cover;display:block}} .pol p{{font-family:'Dancing Script';font-size:32px;text-align:center;padding:4px 0;color:{N}}}
.frame{{background:rgba(251,247,236,.95);padding:38px 44px;border:3px solid {Y};outline:3px solid {Y};outline-offset:-16px;border-radius:6px;box-shadow:0 20px 50px rgba(0,0,0,.35)}}
.frame h3{{font-family:'Playfair Display';font-size:50px;color:{R};text-align:center;margin-bottom:10px}}
.fr{{display:flex;gap:18px;padding:13px 0;border-bottom:1.5px dashed #cdb98b;align-items:baseline}} .fr:last-child{{border:0}} .fr b{{font-family:'Playfair Display';font-size:29px;width:200px;flex:none;color:{G}}} .fr span{{font-size:22px;line-height:1.35}}
.gcs{{display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(3,1fr);gap:16px}} .gc{{position:relative;border-radius:18px;overflow:hidden;border:4px solid #fff}} .gc img{{width:100%;height:100%;object-fit:cover;display:block}}
.gc div{{position:absolute;left:0;right:0;bottom:0;padding:38px 14px 10px;background:linear-gradient(0deg,rgba(19,37,77,.92),rgba(19,37,77,0));color:#fff}} .gc b{{display:block;font-size:23px}} .gc i{{font-style:normal;font-size:19px;color:{Y}}}
.days{{display:grid;grid-template-columns:repeat(3,1fr);gap:44px}} .day{{background:#fff;border-radius:28px;padding:0 30px 26px;box-shadow:0 10px 30px rgba(19,37,77,.14);position:relative}}
.arch{{height:290px;margin:0 -30px;border-radius:28px 28px 0 0;overflow:hidden;clip-path:polygon(0 0,100% 0,100% 86%,50% 100%,0 86%)}} .arch img{{width:100%;height:100%;object-fit:cover}}
.dn{{position:absolute;left:30px;top:22px;color:#fff;font-family:Anton;font-size:34px;letter-spacing:3px;padding:6px 20px;border-radius:12px}}
.day h3{{font-family:'Playfair Display';font-size:38px;margin:14px 0 6px;line-height:1.15}} .day ul{{list-style:none}} .day li{{display:flex;gap:16px;padding:12px 0;border-bottom:1.5px dashed #d9c9a3;font-size:24px;line-height:1.3}} .day li:last-child{{border:0}} .day li b{{width:82px;flex:none}}
.gia{{width:100%;border-collapse:collapse;margin-top:14px}} .gia td{{font-size:27px;padding:15px 0;border-bottom:2px dashed #cdb98b}} .gia td:last-child{{text-align:right;font-weight:700;font-family:'Playfair Display';font-size:31px;white-space:nowrap}}
.ve{{display:flex;margin-top:30px;background:{N};color:#fff;border-radius:24px;overflow:hidden;position:relative;-webkit-mask:radial-gradient(circle 22px at 590px 0,transparent 98%,#000) top/100% 51% no-repeat,radial-gradient(circle 22px at 590px 100%,transparent 98%,#000) bottom/100% 51% no-repeat}}
.vl{{width:590px;padding:30px 40px;border-right:3px dashed {Y}}} .vl span{{font-size:22px;letter-spacing:6px;color:{Y};font-weight:700;display:block}} .vl b{{font-family:Anton;font-size:120px;font-weight:400;line-height:1.1;display:block;white-space:nowrap;color:#fff}} .vl i{{font-style:normal;font-size:25px;display:block}}
.code{{margin-top:14px;font-size:27px}} .code u{{text-decoration:none;background:{Y};color:{N};font-weight:700;padding:4px 18px;border-radius:8px;letter-spacing:4px}}
.vr{{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;padding:20px}} .vr img{{width:170px;height:170px;background:#fff;padding:8px;border-radius:12px}} .vr span{{font-size:20px;text-align:center;line-height:1.3}}
.lmk{{filter:drop-shadow(0 6px 10px rgba(80,60,20,.18))}}
.lab{{position:absolute;display:flex;gap:10px;align-items:center;background:#fff;border-radius:16px;padding:8px 18px 8px 8px;box-shadow:0 6px 16px rgba(19,37,77,.2);white-space:nowrap}} .lab b{{display:block;font-size:22px;line-height:1.15}} .lab i{{font-style:normal;font-size:18px;color:{R};font-weight:600}}
.mlab{{font-size:20px;font-style:italic;color:{R};font-weight:600;white-space:nowrap}}
.cks{{margin-top:14px}} .ck{{display:flex;gap:14px;padding:9px 0;border-bottom:1px solid rgba(221,184,119,.35)}} .ck b{{display:block;font-size:23px;color:{Y}}} .ck div span{{display:block;font-size:19px;line-height:1.35;opacity:.92}}
'''

def cap(n,t,s): return f'<div class="cap">{num(n,44)}<div><b>{t}</b><i>{s}</i></div></div>'
def dia(n,style): return f'<div class="dia" style="{style}"><img src="{im(n)}"></div>'
FONTS='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&family=Playfair+Display:wght@700;900&family=Be+Vietnam+Pro:wght@400;600;700&family=Dancing+Script:wght@700&display=swap">'
def assemble(pages,total,out,extra_css=''):
    import re
    H=f'<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8">{FONTS}<style>{CSS}{extra_css}</style></head><body>'+''.join(pages)+'</body></html>'
    ps=H.split('<section');H=ps[0]+''.join('<section'+re.sub(r'\d+ / 12',f'{i:02d} / {total}',x) for i,x in enumerate(ps[1:],1))
    open(out,'w').write(H)
