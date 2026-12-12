# Poster bản đồ hoạt hình "3 ngày Sa Pa"
N='#13254D'; G='#176B50'; Y='#DDB877'; R='#A6492F'; P='#FBF7EC'
D1,D2,D3=R,N,G
def mtn(x,y,s=1,c='#9CC3A5',snow=True):
    w=70*s;h=80*s
    o=f'<path d="M{x-w} {y} Q{x-w*0.45} {y-h*0.55} {x-w*0.12} {y-h*0.95} Q{x} {y-h*1.08} {x+w*0.12} {y-h*0.95} Q{x+w*0.5} {y-h*0.5} {x+w} {y} Z" fill="{c}" stroke="{N}" stroke-width="3" stroke-linejoin="round"/>'
    if snow: o+=f'<path d="M{x-w*0.3} {y-h*0.7} Q{x-w*0.1} {y-h*1.0} {x} {y-h*1.03} Q{x+w*0.1} {y-h*1.0} {x+w*0.3} {y-h*0.7} l{-w*0.12} {h*0.1} l{-w*0.1} {-h*0.08} l{-w*0.1} {h*0.1} l{-w*0.1} {-h*0.08} l{-w*0.08} {h*0.06} Z" fill="#fff" stroke="{N}" stroke-width="2.5" stroke-linejoin="round"/>'
    return o
def pine(x,y,s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-3" y="0" width="6" height="10" fill="#8A5A3B"/><path d="M0 -34 L13 -14 L7 -14 L17 2 L-17 2 L-7 -14 L-13 -14 Z" fill="{G}" stroke="{N}" stroke-width="2" stroke-linejoin="round"/></g>'
def cloud(x,y,s=1,o=1):
    return f'<g transform="translate({x} {y}) scale({s})" opacity="{o}"><path d="M-40 10 a16 16 0 0 1 8 -30 a22 22 0 0 1 40 -6 a18 18 0 0 1 30 14 a12 12 0 0 1 -4 22 Z" fill="#fff" stroke="{N}" stroke-width="2.5" stroke-linejoin="round"/></g>'
def house(x,y,s=1,roof=R):
    return f'<g transform="translate({x} {y}) scale({s})" stroke="{N}" stroke-width="2.5" stroke-linejoin="round"><path d="M-16 0 v14 M16 0 v14 M-6 0 v14 M6 0 v14" fill="none"/><rect x="-20" y="-18" width="40" height="18" fill="#F3D9A4"/><path d="M-28 -18 L0 -42 L28 -18 Z" fill="{roof}"/><rect x="-5" y="-12" width="10" height="12" fill="#8A5A3B"/></g>'
def church(x,y,s=1):
    return f'<g transform="translate({x} {y}) scale({s})" stroke="{N}" stroke-width="2.5" stroke-linejoin="round"><rect x="-22" y="-22" width="44" height="22" fill="#D9D2C3"/><path d="M-26 -22 L-4 -38 L18 -22 Z" fill="#B9B0A0"/><rect x="6" y="-58" width="18" height="58" fill="#E6DFD0"/><path d="M4 -58 L15 -80 L26 -58 Z" fill="#8C8577"/><path d="M15 -92 v14 M10 -87 h10" fill="none"/><path d="M-12 0 v-10 a6 6 0 0 1 12 0 v10 Z" fill="#8A5A3B"/><circle cx="15" cy="-42" r="4" fill="#9CC8DD"/></g>'
def cabin(x,y,s=1):
    return f'<g transform="translate({x} {y}) scale({s})" stroke="{N}" stroke-width="2"><path d="M0 -12 v6" /><rect x="-9" y="-6" width="18" height="14" rx="4" fill="#E2574C"/><rect x="-6" y="-3" width="12" height="6" rx="1" fill="#CDE8F5"/></g>'
def fall(x,y,s=1):
    return f'<g transform="translate({x} {y}) scale({s})" stroke="{N}" stroke-width="2.5" stroke-linejoin="round"><path d="M-30 30 Q-34 -10 -14 -40 L14 -40 Q34 -10 30 30 Z" fill="#A9A294"/><path d="M-10 -40 Q-14 0 -12 30 L12 30 Q14 0 10 -40 Z" fill="#DFF3FB"/><path d="M-3 -32 v50 M4 -30 v54" stroke="#7FBBD6" stroke-width="2" fill="none"/><ellipse cx="0" cy="32" rx="26" ry="7" fill="#9CD3EA"/></g>'
def gate(x,y,s=1):
    return f'<g transform="translate({x} {y}) scale({s})" stroke="{N}" stroke-width="2.5" stroke-linejoin="round"><rect x="-22" y="-26" width="8" height="30" fill="#D9D2C3"/><rect x="14" y="-26" width="8" height="30" fill="#D9D2C3"/><path d="M-32 -26 Q0 -44 32 -26 L28 -20 Q0 -34 -28 -20 Z" fill="{R}"/><path d="M-26 -14 h52" fill="none"/></g>'
def terrace(x,y,s=1):
    o=f'<g transform="translate({x} {y}) scale({s})" stroke="{N}" stroke-width="2.2" stroke-linejoin="round">'
    for i,c in enumerate(['#E9C75B','#C9D36A','#A6CC72','#86BF7A']):
        yy=i*13
        o+=f'<path d="M{-46+i*5} {yy+12} Q{-20} {yy-6} 0 {yy+4} Q{22} {yy+12} {46-i*5} {yy-2} L{48-i*4} {yy+14} Q{22} {yy+26} 0 {yy+18} Q{-22} {yy+8} {-46+i*5} {yy+26} Z" fill="{c}"/>'
    return o+'</g>'
def lake(x,y,s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 0 Q-34 -16 -10 -18 Q16 -24 30 -8 Q38 8 14 14 Q-14 20 -30 0 Z" fill="#9CD3EA" stroke="{N}" stroke-width="2.5"/><path d="M-12 -4 q6 -4 12 0 M2 4 q6 -4 12 0" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/></g>'
def lantern(x,y,s=1):
    return f'<g transform="translate({x} {y}) scale({s})" stroke="{N}" stroke-width="2.2"><path d="M-24 -22 Q0 -12 24 -22" fill="none"/><ellipse cx="-14" cy="-8" rx="7" ry="9" fill="#E2574C"/><ellipse cx="2" cy="-4" rx="7" ry="9" fill="#F2B544"/><ellipse cx="17" cy="-9" rx="7" ry="9" fill="#E2574C"/><path d="M-22 16 h44 l-4 -10 h-36 Z" fill="#F3D9A4"/></g>'
def hill(x,y,s=1):
    return f'<g transform="translate({x} {y}) scale({s})" stroke="{N}" stroke-width="2.5" stroke-linejoin="round"><path d="M-34 10 Q-20 -30 -2 -34 Q4 -44 12 -32 Q30 -22 34 10 Z" fill="#B7D9A8"/><path d="M-6 -30 l6 -16 l5 12 l6 -8 l2 18 Z" fill="#A9A294"/><circle cx="-16" cy="-4" r="4" fill="#F29BB5" stroke-width="1.5"/><circle cx="14" cy="0" r="4" fill="#F29BB5" stroke-width="1.5"/><circle cx="0" cy="-10" r="4" fill="#F7C6D4" stroke-width="1.5"/></g>'
def wheel(x,y,s=1):
    o=f'<g transform="translate({x} {y}) scale({s})" stroke="{N}" stroke-width="2.2"><circle r="14" fill="#F3D9A4"/><circle r="3" fill="{N}"/>'
    for a in range(0,360,45): o+=f'<path d="M0 0 L14 0" transform="rotate({a})"/>'
    return o+'</g>'
def flag(x,y):
    return f'<g stroke="{N}" stroke-width="2.2"><path d="M{x} {y} v-30" /><path d="M{x} {y-30} l20 6 l-20 7 Z" fill="#E2574C"/></g>'
def pin(x,y,n,c):
    return f'<g><path d="M{x} {y+20} Q{x-17} {y+2} {x-17} {y-8} a17 17 0 1 1 34 0 Q{x+17} {y+2} {x} {y+20} Z" fill="{c}" stroke="#fff" stroke-width="3"/><text x="{x}" y="{y-2}" text-anchor="middle" font-family="Be Vietnam Pro" font-weight="700" font-size="17" fill="#fff">{n}</text></g>'
def lab(x,y,t,anchor='start'):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Dancing Script" font-weight="700" font-size="25" fill="{N}" stroke="{P}" stroke-width="5" paint-order="stroke">{t}</text>'


def tower(x,y,s=1):
    return f'<g transform="translate({x} {y}) scale({s})" stroke="{N}" stroke-width="2.5" stroke-linejoin="round"><rect x="-30" y="-16" width="60" height="22" fill="#C2473A"/><path d="M-8 6 v-10 a8 8 0 0 1 16 0 v10 Z" fill="#5A2A22"/><rect x="-20" y="-30" width="40" height="14" fill="#E9D3A6"/><path d="M-30 -30 Q0 -42 30 -30 L24 -24 H-24 Z" fill="#4E5B6E"/><rect x="-13" y="-42" width="26" height="12" fill="#E9D3A6"/><path d="M-22 -42 Q0 -58 22 -42 L17 -37 H-17 Z" fill="#4E5B6E"/></g>'
def bridge(x,y,s=1):
    return f'<g transform="translate({x} {y}) scale({s})" stroke="{N}" stroke-width="2.5" stroke-linejoin="round"><path d="M-44 8 Q0 20 44 8" fill="none" stroke="#7FBBD6" stroke-width="10"/><path d="M-40 0 H40 V-8 H-40 Z" fill="#D9D2C3"/><path d="M-34 0 a8 8 0 0 1 16 0 M-12 0 a8 8 0 0 1 16 0 M10 0 a8 8 0 0 1 16 0" fill="#9CD3EA"/><rect x="-9" y="-24" width="18" height="16" fill="#E9D3A6"/><path d="M-15 -24 Q0 -36 15 -24 Z" fill="#4E5B6E"/></g>'
def station(x,y,s=1):
    return f'<g transform="translate({x} {y}) scale({s})" stroke="{N}" stroke-width="2.5" stroke-linejoin="round"><rect x="-24" y="-22" width="48" height="22" fill="#F2C94C"/><path d="M-30 -22 L0 -40 L30 -22 Z" fill="#C2473A"/><rect x="-16" y="-14" width="8" height="10" fill="#fff"/><rect x="8" y="-14" width="8" height="10" fill="#fff"/><rect x="-4" y="-12" width="8" height="12" fill="#8A5A3B"/><path d="M-40 8 H40 M-40 14 H40" fill="none"/><path d="M-32 6 v10 M-16 6 v10 M0 6 v10 M16 6 v10 M32 6 v10" fill="none" stroke-width="2"/></g>'
def pagoda(x,y,s=1):
    def one(dx,h): return f'<path d="M{dx-6} 0 L{dx-4} {-h} L{dx} {-h-10} L{dx+4} {-h} L{dx+6} 0 Z" fill="#F3EAD3"/><path d="M{dx-7} {-h*0.3} h14 M{dx-6} {-h*0.6} h12" fill="none" stroke-width="1.8"/>'
    return f'<g transform="translate({x} {y}) scale({s})" stroke="{N}" stroke-width="2.3" stroke-linejoin="round">{one(-18,30)}{one(0,48)}{one(18,30)}</g>'
def stones(x,y,s=1):
    return f'<g transform="translate({x} {y}) scale({s})" stroke="{N}" stroke-width="2.3" stroke-linejoin="round"><path d="M-26 6 L-22 -26 L-16 -34 L-10 -20 L-8 6 Z" fill="#B9B4A8"/><path d="M-8 6 L-6 -40 L2 -50 L8 -36 L10 6 Z" fill="#CFCABD"/><path d="M10 6 L12 -22 L20 -30 L26 -14 L26 6 Z" fill="#A9A294"/></g>'
def temple(x,y,s=1):
    return f'<g transform="translate({x} {y}) scale({s})" stroke="{N}" stroke-width="2.5" stroke-linejoin="round"><rect x="-30" y="-20" width="60" height="26" fill="#fff"/><rect x="-30" y="-26" width="60" height="8" fill="#9C2F2A"/><rect x="-14" y="-40" width="28" height="14" fill="#9C2F2A"/><path d="M-20 -40 Q0 -54 20 -40 Z" fill="#F2C94C"/><path d="M-20 -8 v8 M-8 -8 v8 M8 -8 v8 M20 -8 v8" stroke-width="3" fill="none"/></g>'
def meadow(x,y,s=1):
    return f'<g transform="translate({x} {y}) scale({s})" stroke="{N}" stroke-width="2.2" stroke-linejoin="round"><path d="M-40 10 Q-10 -14 40 6 Q10 22 -40 10 Z" fill="#CFE39A"/><path d="M-12 2 l4 -12 h10 l4 12 Z" fill="#fff"/><ellipse cx="18" cy="2" rx="8" ry="5" fill="#6B4A34"/><circle cx="26" cy="-2" r="3" fill="#6B4A34"/></g>'
def city(x,y,t,anchor='start'):
    w=len(t)*13+26; x0=x if anchor=='start' else x-w
    return f'<g><rect x="{x0}" y="{y-24}" width="{w}" height="34" rx="17" fill="{N}"/><text x="{x0+w/2}" y="{y}" text-anchor="middle" font-family="Be Vietnam Pro" font-weight="700" font-size="18" fill="#fff">{t}</text></g>'
def svgwrap(inner,MW=780,MH=580,bg="#DCEBD3"):
    return f'<svg viewBox="0 0 {MW} {MH}" width="{MW}" height="{MH}"><defs><clipPath id="c"><rect width="{MW}" height="{MH}" rx="22"/></clipPath></defs><g clip-path="url(#c)"><rect width="{MW}" height="{MH}" fill="{bg}"/>{inner}</g></svg>'
def compass(x,y):
    return f'<g transform="translate({x} {y})"><circle r="26" fill="#fff" stroke="{N}" stroke-width="2.5"/><path d="M0 -20 L7 0 L0 20 L-7 0 Z" fill="{N}"/><path d="M0 -20 L7 0 L-7 0 Z" fill="#E2574C"/><text y="-30" text-anchor="middle" font-family="Be Vietnam Pro" font-weight="700" font-size="14" fill="{N}">B</text></g>'
def road(d,c="#C9B48E"):
    return f'<path d="{d}" fill="none" stroke="#fff" stroke-width="14" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{c}" stroke-width="4" stroke-dasharray="12 10" stroke-linecap="round"/>'
