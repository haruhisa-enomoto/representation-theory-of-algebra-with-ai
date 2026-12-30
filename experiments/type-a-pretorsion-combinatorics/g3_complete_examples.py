"""Complete small examples from interval Hom/images, independently of cutoff compatibility.

Run from repository root with uv run python experiments/type-a-pretorsion-combinatorics/g3_complete_examples.py.
Pure finite combinatorics of Proposition interval-hom, explicitly authorized by the
owner; no general algebra/module engine is reimplemented. Arbitrary field: every
nonzero Hom is one dimensional and its image is independent of the nonzero scalar.
All subsets are additive subcategories; the interval summand-reduction lemma
justifies checking indecomposables. No random choices; fixed display coordinates
lay out the Hasse diagram only and have no role in any mathematical check.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import json
import platform

ROOT = Path(__file__).resolve().parents[2]
PAPER = ROOT / 'paper/type_a_pretorsion_image_closed'
ZERO = frozenset()

def intervals(n):
    return [frozenset(range(a, d+1)) for a in range(1,n+1) for d in range(a,n+1)]

def hom_image(x,y):
    """Nonzero map x -> y: min(y)<=min(x)<=max(y)<=max(x)."""
    if x and y and min(y)<=min(x)<=max(y)<=max(x):
        return x & y
    return ZERO

def subsets(xs):
    return [frozenset(x for j,x in enumerate(xs) if m>>j&1) for m in range(1<<len(xs))]

def closures(c, xs):
    gen=frozenset(y for y in xs if any(hom_image(x,y)==y for x in c))
    cog=frozenset(x for x in xs if any(hom_image(x,y)==x for y in c))
    return gen,cog

def trace(t,x):
    return frozenset().union(*(hom_image(y,x) for y in t))

def reject(f,x):
    r=x
    for y in f:
        r=r-(hom_image(x,y))
    return r

def criterion(t,f,xs):
    for x in xs:
        tx=trace(t,x);rx=reject(f,x)
        if rx!=reject(f,tx) or not rx<=tx or trace(t,x-rx)!=tx-rx:
            return False
    return True

def factors_z(x,y,z):
    return any(hom_image(x,w) and hom_image(w,y) and x&w&y for w in z)

def definition(t,f,xs):
    """Check prekernel/precokernel factorization for canonical maps on all Hom bases.

    Hom is at most one dimensional, so equality of the factorization subspaces
    is equivalent to equality on its nonzero basis. Monic/epic maps ensure uniqueness.
    Additive closure then extends the checks to all modules and morphisms.
    """
    z=t&f
    if any(hom_image(x,y) and not factors_z(x,y,z) for x in t for y in f):
        return False
    for x in xs:
        tx=trace(t,x);rx=reject(f,x);q=x-rx
        if tx and tx not in t or q and q not in f:
            return False
        if hom_image(tx,q) and not factors_z(tx,q,z):
            return False
        for w in xs:
            im=hom_image(w,x)
            if im:
                trivial=not (im-rx) or factors_z(w,q,z)
                if trivial != (im<=tx): return False
            im=hom_image(x,w)
            if im:
                trivial=not (im&tx) or factors_z(tx,w,z)
                if trivial != (not (im&rx)): return False
    return True

def le(p,q): return p[0]<=q[0] and p[1]>=q[1]
def ends(x): return [min(x),max(x)]
def cutoffs(p,n):
    t,f=p
    return ([max([a-1]+[max(x) for x in t if min(x)==a]) for a in range(1,n+1)],
            [min([d+1]+[min(x) for x in f if max(x)==d]) for d in range(1,n+1)])
def mask(c,xs): return sum(1<<i for i,x in enumerate(xs) if x in c)
def mini(n,c): return rf'\ARmini{{{n}}}{{'+','.join(f'{min(x)}/{max(x)}' for x in sorted(c,key=ends))+'}'
def ptmini(n,t,f):
    states=(t-f,f-t,t&f,frozenset(intervals(n))-(t|f))
    assert frozenset().union(*states)==frozenset(intervals(n))
    assert all(not a&b for a,b in combinations(states,2))
    assert states[0]|states[2]==t and states[1]|states[2]==f
    return rf'\PTmini{{{n}}}'+''.join('{'+','.join(f'{min(x)}/{max(x)}' for x in sorted(c,key=ends))+'}' for c in states[:3])
def vec(v): return '('+','.join(map(str,v))+')'

all_results={}; raw={}
for n in range(5):
    xs=intervals(n);cs=subsets(xs)
    closures_by_c={c:closures(c,xs) for c in cs}
    ts=[c for c in cs if closures_by_c[c][0]==c]
    fs=[c for c in cs if closures_by_c[c][1]==c]
    pts=[(t,f) for t,f in product(ts,fs) if criterion(t,f,xs)]
    ics=[c for c in cs if all(not hom_image(x,y) or hom_image(x,y) in c for x,y in product(c,c))]
    assert set(ics)=={c for c in cs if closures_by_c[c][0]&closures_by_c[c][1]==c}
    if n<=3:
        assert set(pts)=={(t,f) for t,f in product(ts,fs) if definition(t,f,xs)}
    bc=Counter(len(t&f) for t,f in pts);cc=Counter(map(len,ics))
    all_results[n]={'n':n,'intervals':[ends(x) for x in xs], 'candidate_subcategories':len(cs),
                    'candidate_component_pairs':len(ts)*len(fs),'pretorsion_count':len(pts),
                    'image_closed_count':len(ics),'B_coefficients':[bc[k] for k in range(len(xs)+1)],
                    'C_coefficients':[cc[k] for k in range(len(xs)+1)]}
    raw[n]=(xs,pts,ics)
assert [all_results[n]['pretorsion_count'] for n in range(5)]==[1,3,17,155,2073]
assert [all_results[n]['image_closed_count'] for n in range(5)]==[1,2,8,56,608]
xs,pts,ics=raw[2]
pts.sort(key=lambda p:(len(p[0]&p[1]),mask(p[0]&p[1],xs),cutoffs(p,2)))
# All order relations computed from subcategory containment; cutoffs are a cross-check only.
order={(i,j) for i,p in enumerate(pts) for j,q in enumerate(pts) if le(p,q)}
assert all(((i,j) in order)==all(a<=b for a,b in zip(sum(cutoffs(p,2),[]),sum(cutoffs(q,2),[])))
           for i,p in enumerate(pts) for j,q in enumerate(pts))
covers=[(i,j) for i,j in sorted(order) if i!=j and not any(k not in (i,j) and (i,k) in order and (k,j) in order for k in range(17))]
# Verify transitive closure of the drawn edges reproduces every comparison.
reach={(i,i) for i in range(17)}|set(covers)
for k in range(17):
    reach|={(i,j) for i in range(17) for j in range(17) if (i,k) in reach and (k,j) in reach}
assert reach==order
# Verify meet and join universal properties for every unordered pair.
meet_join=[]
for i,j in combinations(range(17),2):
    low=[k for k in range(17) if (k,i) in order and (k,j) in order]
    up=[k for k in range(17) if (i,k) in order and (j,k) in order]
    meets=[k for k in low if all((l,k) in order for l in low)]
    joins=[k for k in up if all((k,l) in order for l in up)]
    assert len(meets)==len(joins)==1
    mt=pts[i][0]&pts[j][0]
    mf=frozenset.intersection(*(f for t,f in pts if t==mt and f>=pts[i][1] and f>=pts[j][1]))
    jf=pts[i][1]&pts[j][1]
    jt=frozenset.intersection(*(t for t,f in pts if f==jf and t>=pts[i][0] and t>=pts[j][0]))
    assert pts[meets[0]]==(mt,mf) and pts[joins[0]]==(jt,jf)
    meet_join.append([i+1,j+1,meets[0]+1,joins[0]+1])
groups=defaultdict(list)
for i,(t,f) in enumerate(pts): groups[t&f].append(i)
assert len(groups)==8
marks={};extrema=[]
for z,ids in groups.items():
    least=[i for i in ids if all((i,j) in order for j in ids)]
    greatest=[i for i in ids if all((j,i) in order for j in ids)]
    assert len(least)==len(greatest)==1
    tp=frozenset(x for x in xs if all(not hom_image(x,y) or hom_image(x,y) in z for y in z))
    fm=frozenset(y for y in xs if not trace(tp,y) or trace(tp,y) in z)
    fp=frozenset(y for y in xs if all(not hom_image(x,y) or hom_image(x,y) in z for x in z))
    tm=frozenset(x for x in xs if not x-reject(fp,x) or x-reject(fp,x) in z)
    assert pts[least[0]]==(tm,fp) and pts[greatest[0]]==(tp,fm)
    for i in ids: marks[i]=('least' if i==least[0] else '')+(', greatest' if i==greatest[0] else '')
    extrema.append({'Z':[ends(x) for x in sorted(z,key=ends)],'members':[i+1 for i in ids],
                    'least':least[0]+1,'greatest':greatest[0]+1})
# Fixed drawing coordinates, in centimetres, indexed by the table's row numbers.
# Node 2 lies between 10 and 8; the two long covers use straight segments.
positions={i-1:xy for i,xy in {
    1:(0,0),10:(-3,1.6),6:(2,1.6),
    13:(-2.4,3.2),14:(1,3.2),3:(3.5,3.2),
    2:(-5.5,4.8),7:(-2.4,4.8),17:(0,4.8),9:(2.4,4.8),11:(4.8,4.8),
    15:(-2.4,6.4),4:(0,6.4),16:(3,6.4),
    8:(-3,8),12:(2,8),5:(0,9.6)
}.items()}
positions={i:(x,1.3*y) for i,(x,y) in positions.items()}
assert set(positions)==set(range(17))
assert all(positions[i][1]<positions[j][1] for i,j in covers)
# Conservative frame bounds (cm), also checked in the rendered PDF.
def crosses_frame(a,b,center):
    lo,hi=0.,1.
    for axis,half in [(0,1.08),(1,.56)]:
        direction=b[axis]-a[axis]
        if direction==0:
            if not center[axis]-half<a[axis]<center[axis]+half: return False
        else:
            limits=sorted(((center[axis]-half-a[axis])/direction,
                           (center[axis]+half-a[axis])/direction))
            lo=max(lo,limits[0]);hi=min(hi,limits[1])
    return lo<hi
assert not any(crosses_frame(positions[i],positions[j],positions[k])
               for i,j in covers for k in positions if k not in (i,j))
legend=r'Blue: \(\TT\) only; red: \(\FF\) only; blue top half and red bottom half: \(\TT\cap\FF\); open: neither.'
header=r'\toprule No.&\((\TT,\FF)\)&\(\beta\)&\(\alpha\)&\\\midrule'
table_columns=[list(range(9)),list(range(9,17))]
assert sum(table_columns,[])==list(range(17))
assert all(any(set(ids)<=set(column) for column in table_columns) for ids in groups.values())
lines=[r'\begin{table}[htp]',r'\centering',
 r'\caption{All pretorsion theories of \(\Lambda_2\), grouped by their intersection. '+legend+
 r' L and G mark the least and greatest realization of each intersection.}\label{tab:A2-complete}']
for col,ids in enumerate(table_columns):
    if col: lines.append(r'\hfill')
    lines += [r'\begin{minipage}[t]{.48\textwidth}\centering',r'\begin{tabular}[t]{@{}c c c c l@{}}',header]
    for j,i in enumerate(ids):
        t,f=pts[i];b,a=cutoffs(pts[i],2)
        if j and t&f != pts[ids[j-1]][0]&pts[ids[j-1]][1]: lines.append(r'\midrule')
        mark=marks[i].removeprefix(', ').replace('least','L').replace('greatest','G')
        lines.append(f'{i+1} & {ptmini(2,t,f)} & \\({vec(b)}\\) & \\({vec(a)}\\) & {mark} \\\\')
    lines += [r'\bottomrule\end{tabular}',r'\end{minipage}%']
lines.append(r'\end{table}')
(PAPER/'examples-a2-table.tex').write_text('\n'.join(lines)+'\n')
lines=[r'\begin{figure}[htp]',r'\centering',r'\begin{tikzpicture}[x=1cm,y=1cm]']
for i,(x,y) in sorted(positions.items()):
    t,f=pts[i]
    lines.append(rf'\node[draw,fill=white,rounded corners,inner sep=4pt] (p{i}) at ({x:.2f},{y:.2f}) {{\small {i+1}\;{ptmini(2,t,f)}}};')
lines.append(r'\begin{scope}[on background layer]')
for i,j in covers:
    lines.append(rf'\draw (p{i})--(p{j});')
lines +=[r'\end{scope}',r'\end{tikzpicture}',r'\caption{The Hasse diagram of \(\PT(\Lambda_2)\), increasing upwards; numbers and membership colours are as in Table~\ref{tab:A2-complete}.'+'}',r'\label{fig:PT-A2}',r'\end{figure}']
(PAPER/'examples-a2-hasse.tex').write_text('\n'.join(lines)+'\n')
xs3,_,ics3=raw[3]
ics3.sort(key=lambda c:(len(c),mask(c,xs3)))
lines=[r'\begin{longtable}{c c c c c c c c}',r'\caption{All \(56\) image-closed subcategories of \(\mod\Lambda_3\), grouped by size.}\label{tab:A3-images}\\',r'\toprule Size&\multicolumn{7}{c}{Subcategories}\\\midrule',r'\endfirsthead',r'\toprule Size&\multicolumn{7}{c}{Subcategories}\\\midrule',r'\endhead',r'\bottomrule\endfoot']
for size in range(7):
    cs=[c for c in ics3 if len(c)==size]
    for start in range(0,len(cs),7):
        cells=[mini(3,c) for c in cs[start:start+7]]
        lines.append(('\\('+str(size)+'\\)' if start==0 else '')+' & '+' & '.join(cells+['']*(7-len(cells)))+r'\\')
    lines.append(r'\midrule')
lines.pop();lines.append(r'\end{longtable}')
(PAPER/'examples-a3-images.tex').write_text('\n'.join(lines)+'\n')
lines=[r'\begin{table}[ht]',r'\centering\small',r'\caption{Coefficients in ascending powers of \(q\).}\label{tab:coefficients}',r'\begin{tabular}{c p{.43\textwidth} p{.43\textwidth}}',r'\toprule \(n\)&\(B_{n+1}(1,q)\)&\(C_{n+1}(1,q)\)\\\midrule']
for n,row in all_results.items():
    lines.append(str(n)+' & '+', '.join(map(str,row['B_coefficients']))+' & '+', '.join(map(str,row['C_coefficients']))+r'\\[3pt]')
lines +=[r'\bottomrule\end{tabular}',r'\end{table}']
(PAPER/'examples-coefficients.tex').write_text('\n'.join(lines)+'\n')
# Independently evaluate the polynomial recurrence in Z[q,x] using geometric sums.
from math import comb
def delta(poly):
    result=Counter()
    for (xp,qp),coef in poly.items():
        for i in range(xp):
            for j in range(xp-1-i+1):
                result[(i+j,qp+j)]+=coef*comb(xp-1-i,j)
    return result
b=c=Counter({(0,0):1})
for n in range(5):
    for name,p in [('B',b),('C',c)]:
        qco=Counter()
        for (_,qp),coef in p.items():qco[qp]+=coef
        assert [qco[k] for k in range(n*(n+1)//2+1)]==all_results[n][name+'_coefficients']
    b=delta({(xp+2,qp):v for (xp,qp),v in b.items()})
    dc=delta({(xp+1,qp):v for (xp,qp),v in c.items()});c=Counter(dc)
    for (xp,qp),v in dc.items():c[(xp+1,qp+1)]+=v
out={'scope':'linear A_n over an arbitrary field; n=0..4; definition cross-check n<=3; full order and cover verification n=2',
     'python':platform.python_version(), 'layout':'fixed coordinates; every cover checked to increase upwards','algorithm':'Hom/image enumeration + trace-reject; no staircase-pair criterion',
     'counts_and_coefficients':list(all_results.values()),
     'A2_pairs':[{'id':i+1,'T':[ends(x) for x in sorted(t,key=ends)],'F':[ends(x) for x in sorted(f,key=ends)],'Z':[ends(x) for x in sorted(t&f,key=ends)],'beta':cutoffs((t,f),2)[0],'alpha':cutoffs((t,f),2)[1]} for i,(t,f) in enumerate(pts)],
     'A2_display':[{'id':i+1,'position_cm':positions[i], 'blue':[ends(x) for x in sorted(t-f,key=ends)], 'red':[ends(x) for x in sorted(f-t,key=ends)], 'split':[ends(x) for x in sorted(t&f,key=ends)], 'open':[ends(x) for x in sorted(frozenset(xs)-(t|f),key=ends)]} for i,(t,f) in enumerate(pts)],
     'A2_palette':{'T_only_RGB':[55,126,184],'F_only_RGB':[228,26,28],'intersection':'blue top half, red bottom half','neither':'white; black outline on all dots'},
     'A2_table_columns':[[i+1 for i in ids] for ids in table_columns],
     'A2_groups':extrema,'A2_order':[[i+1,j+1] for i,j in sorted(order)],'A2_covers':[[i+1,j+1] for i,j in covers], 'A2_pairwise_meet_join':meet_join,
     'A2_formula_checks':'least/greatest formulas match all 8 groups; meet/join formulas match all 136 unordered distinct pairs',
     'A3_image_closed':[[ends(x) for x in sorted(c,key=ends)] for c in ics3]}
# Owner explicitly requested the script's output be committed with the paper.
(PAPER/'complete-examples.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'counts':[(n,r['pretorsion_count'],r['image_closed_count']) for n,r in all_results.items()],
                  'A2_groups':len(groups),'A2_covers':len(covers),'A2_comparisons':len(order),'A2_coloured_miniatures':len(positions),
                  'checks':'trace-reject equals definition n<=3; image closure equals Gen cap Cogen n<=4; recurrence coefficients match n<=4; all A2 covers, extrema and joins/meets checked'},indent=2))
