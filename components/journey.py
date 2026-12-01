"""Connective flow chart: every page as a node on one glowing route; done=yellow, current=red pulse, next=dim."""
def journey_html(steps,edges,cur,done,big=False):
    n=len(steps);W=1200;H=250 if big else 124
    xs=[70+i*(W-140)/(n-1) for i in range(n)]
    amp=26 if big else 13
    ys=[H*.42+(amp if i%2 else -amp) for i in range(n)]
    s=[]
    for i in range(n-1):
        mid=(xs[i]+xs[i+1])/2
        col="#FFC93C" if done[i] else "#3a3452"
        flow=" class='fl'" if steps[i]==cur else ""
        s.append(f"<path{flow} d='M{xs[i]},{ys[i]} C{mid},{ys[i]} {mid},{ys[i+1]} {xs[i+1]},{ys[i+1]}' stroke='{col}' stroke-width='3' fill='none'/>")
        if big: s.append(f"<text x='{mid}' y='{(ys[i]+ys[i+1])/2-14}' class='ed' text-anchor='middle'>{edges[i]}</text>")
    for i,t in enumerate(steps):
        is_cur=(t==cur)
        fill="#FFC93C" if done[i] else ("#E63946" if is_cur else "#0b0b16")
        stroke="#FFC93C" if done[i] else ("#E63946" if is_cur else "#3a3452")
        pulse="<animate attributeName='r' values='16;21;16' dur='1.6s' repeatCount='indefinite'/>" if is_cur else ""
        tc="#05060A" if done[i] else "#EDEAF5"
        s.append(f"<g><circle cx='{xs[i]}' cy='{ys[i]}' r='16' fill='{fill}' stroke='{stroke}' stroke-width='3'>{pulse}</circle>"
                 f"<text x='{xs[i]}' y='{ys[i]+5}' class='nm' fill='{tc}' text-anchor='middle'>{i+1:02d}</text>"
                 f"<text x='{xs[i]}' y='{ys[i]+(46 if big else 40)}' class='lb' text-anchor='middle' fill='{'#FFC93C' if (done[i] or is_cur) else '#8f8aa6'}'>{t.upper()}</text></g>")
    css=("body{margin:0;background:transparent;height:100vh}svg{width:100%;height:100%}.nm{font:400 13px Italiana,serif}"
         ".lb{font:700 15px 'Cormorant Garamond',serif;letter-spacing:.18em}.ed{font:600 14px 'Cormorant Garamond',serif;fill:#B8B4C8;font-style:italic}"
         ".fl{stroke-dasharray:10 8;animation:d 1s linear infinite;stroke:#E63946}@keyframes d{to{stroke-dashoffset:-18}}")
    fonts="<link href='https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;0,700;1,600&family=Italiana&display=swap' rel='stylesheet'>"
    return f"<html><head>{fonts}<style>{css}</style></head><body><svg viewBox='0 0 {W} {H}' preserveAspectRatio='xMidYMid meet'>{''.join(s)}</svg></body></html>"
