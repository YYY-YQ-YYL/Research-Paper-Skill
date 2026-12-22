"""Draw editable drafts and interval charts. See production.md for inputs."""
import csv
import math
import sys
from html import escape
from pathlib import Path

COLORS = [('#29696E','#3F8084','#CEEBF0'), ('#365E8A','#547BA4','#DBE8F6'),
          ('#994F36','#B47152','#FFE2D7')]


def diagram(mode, labels, path):
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 340" width="960" height="340">',
           '<defs><marker id="tip" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto"><path d="M0 0L6 3L0 6Z" fill="#42484C"/></marker></defs>',
           '<rect width="960" height="340" fill="white"/>']
    if mode == 'overview':
        nodes = [(125,95,0),(360,95,1),(595,95,2),(830,95,0),(595,255,1)]
        edges = ['M215 95H270','M450 95H505','M685 95H740','M595 217V133']
    else:
        nodes = [(135,85,0),(135,255,2),(480,170,1),(820,170,0)]
        edges = ['M225 85H302V153H390','M225 255H302V187H390','M570 170H730']
    if len(labels) != len(nodes):
        raise ValueError(f'Expected {len(nodes)} labels')
    for j,(x,y,k) in enumerate(nodes):
        title,edge,fill = COLORS[k]
        label = labels[j].strip()
        if not label or sum(1 if ord(c)<128 else 2 for c in label)>14:
            raise ValueError('Use short labels, then edit the SVG')
        svg.append(f'<g id="node{j}" transform="translate({x},{y})"><rect x="-90" y="-38" width="180" height="76" rx="7" fill="{fill}" stroke="{edge}" stroke-width="2"/><text y="7" text-anchor="middle" font-family="serif" font-size="19" font-weight="bold" fill="{title}">{escape(label)}</text></g>')
    for edge in edges:
        svg.append(f'<path d="{edge}" stroke="#42484C" stroke-width="2" fill="none" marker-end="url(#tip)"/>')
    path.write_text('\n'.join(svg+['</svg>']), encoding='utf8')


def chart(source, xlabel, ylabel, base):
    from matplotlib import pyplot as plt
    rows = []
    with open(source, encoding='utf-8-sig', newline='') as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            values = [float(row[k]) for k in ('x','observed','median','low','high')]
            x, _, mid, lo, hi = values
            if not all(map(math.isfinite,values)) or not lo <= mid <= hi or (rows and x <= rows[-1][0]):
                raise ValueError(f'Check row {reader.line_num}')
            rows.append(values)
    if len(rows)<2:
        raise ValueError('Need at least two observations')
    x,y,m,l,h = zip(*rows)
    plt.rcParams.update({'svg.fonttype':'none','pdf.fonttype':42,'font.size':9})
    fig,ax=plt.subplots(figsize=(6.4,3.1), constrained_layout=True)
    ax.fill_between(x,l,h,color=COLORS[0][2],label='Interval')
    ax.plot(x,y,color='#202A2D',label='Observed')
    ax.plot(x,m,'--',color=COLORS[2][0],label='Median')
    ax.legend(loc='lower center',bbox_to_anchor=(.5,1),ncol=3,frameon=False)
    ax.set(xlabel=xlabel,ylabel=ylabel)
    for ext in ['svg','pdf','png']:
        fig.savefig(base+'.'+ext,dpi=400)
    plt.close(fig)


if __name__ == '__main__':
    mode,base,*args=sys.argv[1:]
    if mode in ('overview','module'):
        diagram(mode,args,Path(base+'.svg'))
    elif mode=='data' and len(args)==3:
        chart(*args,base)
    else:
        raise SystemExit('See production.md for usage')
