# Correct dual dimension vectors and retain column exclusions

Date: 2026-10-15T08:18:11+09:00
Agent: /root
Status: proved/agent; constructing-agent correction, not an independent audit
or owner check.
Scope: the handedness error in several single-path crossed-context notes,
replacement right-model arithmetic for claims126--127, and the precise
remaining exceptional coefficient. No counterexample is obtained.

## 1. The convention error

Use traversal-order paths and

    B=k(0 --a_0,a_1--> 1 --b--> 0)/(ba_0,ba_1,a_1b).

Its right projectives have dimension vectors (2,2) and (1,1).
Its LEFT projectives have vectors (2,1) and (2,1). Consequently

    dim(DB)_right=(4,2),       dim(_B DB)=(3,3).          (1)

These follow directly from the path basis e_0,e_1,a_0,a_1,b,a_0b:
D(B e_i) is the ith right injective. The vectors were interchanged
in the notes named below. The right/left socle of DB still contains
exactly one copy of each simple; that fact was used correctly.

The stronger both-infinite assertion in claim126 must be narrowed at
ell=1,N=e_1B. Claim125 already proves GSC for that coefficient by a
free dg cross-module, but the invalid arithmetic did NOT prove both
regular dimensions infinite there. Its actual finite-versus-infinite
value is again left open. This is a dimension-28 family whose regular
finiteness remains symmetric, so it is not reopened as a GSC candidate.

All higher preprojectives, and claim127's zero-or-injective reverse-action
exclusion, retain their stated conclusions by the replacement arguments
below. The finite source, ordinary simple-kernel theorem, unbalanced-N
Euler obstruction, and the two exact dimension-67 splitting certificates
in the [recent checkpoint](2026-10-15-080046-preinjective-simple-obstructions-and-certified-injective-returns.md)
do not use the reversed DB dimensions and remain unchanged.

## 2. Corrected preprojective right-model arithmetic

Retain the proved three-cell shape, maps and socle bound from
[the arbitrary-right-action note](2026-10-15-072355-all-right-actions-on-preprojective-left-columns.md).
Here the left factor has dimension (ell+1,ell), r=dim Ne_0,
s=dim Ne_1>0, n=r+s, and

    p=(ell+1)kappa, q=ell kappa, z=(ell+1)n,
    d=(ell+1)z-ell h >=0,
    N^d/S_0^kappa embeds in DB,
    c d<=1, where c=dim ker(b:Ne_1->Ne_0)>=s-r.

The bottom S_0^kappa is injected into N^d, so kappa<=rd.
Equation (1) replaces that note's two right-dimension equations by

    4=rd-kappa+q+h-z,
    2=sd+2q-p+h-(ell+2)n.

Their correct difference is

    (s-r)d=n-2.                                         (2)

For ell>=2 these equations still exclude every s>0.

If n>2, (2) makes s>r and d>0. The socle bound gives
n-2=(s-r)d<=cd<=1. Thus n=3, s-r=d=1, and (r,s)=(1,2).
Then h-z=3+2/ell, so the first dimension equation would read

    4=4+2/ell+(ell-1)kappa,

which is impossible.

If n=1, necessarily (r,s)=(0,1), and (2) gives d=-1.

If n=2 and (r,s)=(0,2), then d=kappa=p=q=0. The first equation
would give 4=h-z=2+2/ell<=3.

Finally suppose n=2 and (r,s)=(1,1). Substituting d=(ell+1)z-ell h
into the first equation gives

    d+ell kappa=2.

Since kappa<=d and ell>=2, this forces kappa=0,d=2.
But then N^2 embeds in DB. Every nonzero N has a simple socle
summand, whereas DB has each simple in its socle only once. This
is impossible.

Thus the right dual is nonperfect for ell>=2 and s>0. The opposite
proof uses socle supports and multiplicities and is unchanged. For
ell=1 use claim125: both regular dimensions are infinite unless
N=e_1B; that last coefficient has symmetric regular finiteness.
For s=0 retain only the already proved symmetry from the primitive
corner. These are the corrected full conclusions of claim126.

This also repairs the right-dimension part of
[the earlier zero-reverse-action note](2026-10-15-071511-preprojective-left-columns-and-zero-reverse-actions.md).
Its left proof and its ordinary simple recurrences do not depend on
(1)'s numerical values.

## 3. Corrected higher-preinjective arithmetic

For [the higher-preinjective note](2026-10-15-073745-preinjective-left-columns-require-an-intermediate-reverse-rank.md),
retain its notation with left factor (ell,ell+1), ell>=2, and its
bottom-cokernel and three-cell arguments. The terminal N^d embeds
in the right DB. Its dimension equations are now

    4=rd+2q-p+h-ell n,
    2=sd+2q-p+h-(ell-1)n,

and therefore

    (r-s)d=n+2.                                         (3)

If Nb=0, the socle bound sd<=1 and s>0 force s=d=1.
Equation (3) then becomes r-1=r+3, impossible.
If b is injective, write sigma=dim soc(N)e_0>=r-s. The same
embedding gives sigma d<=1, while (3) gives
n+2=(r-s)d<=sigma d<=1. This is again impossible.
Thus claim127's right-dual exclusion is retained.

In the LEFT proof, the r=0 subcase must use the vertex-1 dimension
THREE of the left DB. Its displayed bound becomes ell d<=3,
with d=(2ell+1)s^2. Since ell>=2 and s>0, the left side is at
least ten, so the contradiction remains. The remaining left proof
uses socle multiplicities, not the mistaken dimension vector.

## 4. Replace the regular-row dimension comparison by socle support

Four regular-row notes incorrectly compare the left dimensions
(4,2) of DB and (dim N,dim N) of K:

- [Finite regular source and recurring coefficient](2026-10-15-055124-single-path-regular-rows-and-recurring-source-summands.md), Section 4;
- [Kernel quotient and singular lift](2026-10-15-062537-regular-row-kernel-quotients-and-the-singular-lift-obstruction.md), end of Section 4;
- [Independent primitive lifts](2026-10-15-070043-independent-regular-row-lifts-retain-a-simple-syzygy.md), Section 4;
- [Reverse-source injective projection](2026-10-15-071917-regular-row-injective-syzygies-expose-the-reverse-source.md), Section 3.

That numerical comparison cannot be used; for dim N=3 the correct
vectors actually agree. The local conclusion in each occurrence has
a direct replacement. Its right socle is sincere, so claim89 would
identify a hypothetical perfect left dual with E[-1], hence identify
DB with K as left modules. But in these regular-row data a_0:v(N)->w(N)
is an isomorphism and bK=0. Thus soc(_B K)=w(N) is supported ONLY
at vertex0. The left DB has a nonzero vertex-1 socle. They cannot
be isomorphic, regardless of their dimension vectors.

This repairs these specific opposite-side obstructions. It does not
claim an independent audit of any other argument in those notes.
Their constructing-agent provenance is preserved.

## Canonical implications

Correct claim126's exceptional coefficient and add this replacement
proof to claims123,126,127. Add notices to the seven historical notes
containing the mistaken vectors; retain their original text and filenames.
Keep the full GSC exclusions at their corrected scopes. The active
intermediate-rank preinjective range remains open, and no finite regular
side is established for a possible counterexample.
