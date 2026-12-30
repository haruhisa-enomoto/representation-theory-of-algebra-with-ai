"""Exact semibrick-polynomial screen of capped cyclic Nakayama presentations.

Capping Kupisch lengths at the number of simples preserves every brick.
QPA computes the rational Hom table; the remaining work enumerates cliques.
"""
import argparse
import qpa,json,time,sys
from math import comb
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

def gamma(h):
 n=len(h)-1;r=list(h);g=[]
 for i in range(n//2+1):
  g.append(r[i])
  for j in range(n-2*i+1):r[i+j]-=g[-1]*comb(n-2*i,j)
 assert not any(r),(h,r)
 return g

def run(n):
 start=time.monotonic();F=qpa.Field.rational();arrows=[(str(i),str((i+1)%n),f'a{i}') for i in range(n)]
 A=qpa.QuotientAlgebra.truncated(F,qpa.Quiver(list(map(str,range(n))),arrows),n)
 mods=[];types=[]
 for top in range(n):
  for length in range(1,n+1):
   dims=[int((i-top)%n<length) for i in range(n)]
   acts=[(f'a{(top+i)%n}',[[1]]) for i in range(length-1)]
   mods.append(A.module_from_integer_matrices(dims,acts));types.append((top,length))
 H=[[len(a.hom_basis_to(b)) for b in mods] for a in mods]
 assert all(H[i][i]==1 for i in range(n*n))
 adj=[sum(1<<j for j in range(n*n) if i!=j and not H[i][j] and not H[j][i]) for i in range(n*n)]
 @lru_cache(None)
 def poly(mask):
  if not mask:return (1,)
  v=(mask&-mask).bit_length()-1;rest=mask^(1<<v);a=poly(rest);b=poly(rest&adj[v]);out=list(a)+[0]*max(0,len(b)+1-len(a))
  for i,c in enumerate(b):out[i+1]+=c
  return tuple(out)
 rows=[];seen=set();polys=set();near=None;bad=[]
 def visit(c):
  if len(c)==n:
   if c[0]<c[-1]-1:return
   c=tuple(c);canon=min(c[i:]+c[:i] for i in range(n))
   if c!=canon:return
   mask=sum(1<<i for i,(t,l) in enumerate(types) if l<=c[t])
   h=poly(mask);g=gamma(h);ratio=min(Fraction(h[i]**2,h[i-1]*h[i+1]) for i in range(1,n))
   row={'kupisch':c,'h':h,'gamma':g,'ratio':str(ratio)}
   rows.append(row);polys.add(h)
   nonlocal near
   if near is None or ratio<near[0]:near=(ratio,row)
   if ratio<1 or min(g)<0:bad.append(row);print('FAIL',row,flush=True)
   return
  for v in range(max(2,c[-1]-1) if c else 2,n+1):visit(c+[v])
 visit([])
 out={'n':n,'field':'Q','scope':'all capped cyclic Kupisch series with 2<=c_i<=n and c_(i+1)>=c_i-1, modulo rotation','cases':len(rows),'distinct_polynomials':len(polys),'nearest':near[1],'bad':bad,'rows':rows,'seconds':time.monotonic()-start}
 (OUTPUT/f'nakayama-{n}.json').write_text(json.dumps(out))
 print({k:v for k,v in out.items() if k not in ('rows','bad')},'cached',poly.cache_info(),flush=True)
if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--ranks',nargs='+',type=int,default=list(range(2,11)))
 parser.add_argument('--output-dir',type=Path,default=Path('data/brick-conjectures/cyclic-nakayama-positivity'))
 args=parser.parse_args();OUTPUT=args.output_dir;OUTPUT.mkdir(parents=True,exist_ok=True)
 for n in args.ranks:
  if n<2:parser.error('Ranks must be at least two.')
  run(n)
