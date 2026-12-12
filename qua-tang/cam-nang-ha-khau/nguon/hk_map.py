import json,math
T2=json.load(open('tq2.json'))
D={d['id']:d for d in T2['tqDiem']}
LON0,LAT0,KX,KY=102.45,24.22,540*math.cos(math.radians(23.1)),540
def P(lon,lat,ox=0,oy=0): return (ox+(lon-LON0)*KX, oy+(LAT0-lat)*KY)
def path(pts,ox=0,oy=0): return 'M'+' L'.join('%.1f,%.1f'%P(a,b,ox,oy) for a,b in pts)
def hk_map():
    W,H=1300,1000
    reg=''
    cols={'ha-khau':'#E3CFA0','mong-tu':'#CFDDB3','kien-thuy':'#E8C9AA'}
    names={'ha-khau':('HÀ KHẨU','河口'),'mong-tu':('MÔNG TỰ','蒙自'),'kien-thuy':('KIẾN THỦY','建水')}
    for k,c in cols.items():
        v=T2['tqVung'][k]
        for poly in v['ranh']:
            ring=poly[0]
            d=path(ring)+' Z'
            reg+=f'<path d="{d}" fill="{c}" stroke="#fff" stroke-width="10" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="#B9A57A" stroke-width="2" stroke-dasharray="7 6"/>'
        tx,ty=P(*v['tam']) if 'tam' in v and isinstance(v['tam'],list) else (0,0)
    lines=''
    for n in T2['tqNoi']:
        if (n['tu'],n['den']) in [('ha-khau','mong-tu'),('mong-tu','kien-thuy')]:
            d=path(n['g'])
            lines+=f'<path d="{d}" fill="none" stroke="#fff" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="#DDB877" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="#A6492F" stroke-width="3" stroke-dasharray="2 12" stroke-linecap="round"/>'
    # river Nam Thi / Hong (approx along border SE of Ha Khau)
    rv=[(103.70,22.40),(103.85,22.46),(103.965,22.505),(104.06,22.58),(104.20,22.62)]
    lines=f'<path d="{path(rv)}" fill="none" stroke="#9CCBDD" stroke-width="14" stroke-linecap="round" opacity=".85"/>'+lines
    return W,H,reg,lines
