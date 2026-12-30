# The three-cohomology rank pattern (1,2,1) is impossible

Date: 2026-09-09T00:02:24+09:00
Agent: /root/phantom_presilting; independently audited by /root
Status: proved/agent; no global Boundedness resolution.

## Exact statement

Let X be a smooth connected projective surface over C with

    H^1(O_X)=H^2(O_X)=0.

There is no nonzero class-zero presilting object P with exactly three
consecutive nonzero cohomology sheaves, all torsion-free, of ranks
(1,2,1) in increasing cohomological degree.

In particular the statement applies to the Krah--Mattoo rational surface.
It allows nonsplit and unstable middle sheaves, not just sums of line
bundles. It is one more intrinsic cohomology stratum, not a resolution
of Boundedness or of the whole phantom question.

## Normalize the cohomology

Every individual cohomology sheaf of a presilting object on a smooth
surface is rigid, by permanence of the p=1 hyper-Ext column. A rigid
torsion-free sheaf on a smooth complex surface is locally free; see the
[local-freeness proof and source check](2026-09-08-234425-two-low-rank-cohomology-sheaves-excluded.md).
Thus the outside sheaves are line bundles and the middle sheaf is a
rank-two bundle.

Twist by the inverse of the first line bundle and shift so that

    H^0(P)=O, H^1(P)=E, H^2(P)=D.

Here E is a rank-two bundle and D is a line bundle. Class zero gives

    [E]=[O]+[D],  det E=D,  c_2(E)=0.

The adjacent classes are

    u in Ext^2(E,O)=H^2(E^vee),
    w in Ext^2(D,E)=H^2(E tensor D^-1).

Rank-two wedge duality identifies E tensor D^-1 with E^vee. Thus
both classes may be viewed as elements u,v of V=H^2(E^vee).

## Numerical consequences of the exact hyper-Ext test

Write

    s=h^2(E), t=h^0(E), d=h^0(D),
    e=dim End(E), v_0=h^2(E^vee).

The forward Ext^1 vanishing and the extreme second-Ext vanishing imply

    h^1(E)=h^1(D)=Ext^1(E,E)=h^2(D)=0.

The d_2 isomorphism is

    H^0(D) -> H^2(E) direct-sum H^2(E),

so d=2s. The d_1 isomorphism, using H^2(O)=0 at both ends, is

    H^0(E) direct-sum H^0(E) -> Ext^2(E,E),

so dim Ext^2(E,E)=2t. Euler characteristics now give

    t+s=chi(E)=1+chi(D)=1+d,
    t=s+1,
    e+2t=chi(E,E)=2+chi(D)+chi(D^-1),
    e=chi(D^-1).

The d_0 surjection has domain k direct-sum End(E) direct-sum k,
and target V direct-sum V. The simultaneous identity lies in its
kernel. Therefore

    2v_0 <= e+1.

On the other hand chi(E^vee)=1+e, so

    h^0(E^vee)=1+e+h^1(E^vee)-v_0
       >= (e+1)/2+h^1(E^vee)>0.

Hence E has both a nonzero global section (t=s+1>=1) and a nonzero
global cosection E->O.

## The wedge-product kernel

Every wedge a=s_1 wedge s_2 of two global sections of E lies in the
kernel of the d_2 map above. Indeed, for any z in H^2(E^vee), the
rank-two exterior-algebra identity expresses multiplication by a as

    a J(z) = z(s_2)s_1-z(s_1)s_2 in H^2(E),

up to the fixed convention for the isomorphism
J:E^vee->E tensor D^-1. Both contractions z(s_i) lie in H^2(O)=0.
The two components of d_2(a) are precisely the corresponding
multiplications of a with u and v (up to signs), so they vanish.
Since d_2 is injective, all wedges of global sections are zero.

Thus the evaluation image of H^0(E) has generic rank exactly one.

## A section cannot pair nontrivially with a cosection

If a section O->E and a cosection E->O had nonzero composite, that
composite would be an invertible scalar, and E would split as O+ D.
The wedge condition would give h^0(D)=0, hence s=0 and t=1.
The d_1 dimension equation would then give

    h^2(D^-1)=dim Ext^2(E,E)=2,

since h^2(O)=h^2(D)=0. Also

    e=2+h^0(D^-1),  v_0=2.

The d_0 inequality gives 4<=3+h^0(D^-1), so D^-1 is effective.
But an effective D^-1 makes

    H^2(D^-1)=H^0(K_X tensor D)^*=0:

the latter space injects into H^0(K_X)=0 by multiplication with a
nonzero section of D^-1. This contradicts h^2(D^-1)=2.

Therefore every cosection annihilates every global section.

## The line-bundle filtration and Mukai's lemma

Saturate the evaluation image inside E. This gives a line subbundle
O(L), with L effective, and a torsion-free rank-one quotient. Local
freeness of the saturated rank-one subsheaf follows from the depth
lemma: E has depth two and the quotient has depth at least one, so
the submodule has depth two and is reflexive; rank-one reflexive
sheaves on the smooth surface are line bundles.

A nonzero cosection vanishes on O(L), because global sections span
that line generically. It descends to the rank-one quotient. Taking
double duals of that quotient gives a nonzero map of its line-bundle
double dual to O. Thus there is an effective divisor T and an exact
sequence

    0 -> O(L) -> E -> I_Z(-T) -> 0,                 (1)

where Z is a zero-dimensional subscheme. To justify extension of the
cosection through the double dual, one can use Hom(I_Z,O)=O, which
follows from Hom(O_Z,O)=Ext^1(O_Z,O)=0 on the smooth surface.

First T cannot be zero. If it were zero, H^2(O(L))=H^2(I_Z)=0,
using effectiveness of L and p_g=0. Thus h^2(E)=s=0. But det E=O(L)
has a nonzero section, contradicting h^0(D)=2s=0.

Now T is nonzero effective, so L+T is nonzero effective. Both conditions
for Mukai's rigidity lemma in (1) hold:

    Hom(O(L),I_Z(-T))=H^0(I_Z(-L-T))=0;
    Ext^2(I_Z(-T),O(L))
       =Hom(O(L),I_Z(K_X-T))^*
       =H^0(I_Z(K_X-L-T))^*=0.

The first vanishing is negativity of a nonzero effective divisor on a
connected projective variety. The second follows by injection into
H^0(K_X)=0. Mukai's lemma gives

    ext^1(E,E)>=ext^1(O(L),O(L))+ext^1(I_Z(-T),I_Z(-T)).

Since E is rigid, I_Z(-T) is rigid. The rigid torsion-free local-freeness
lemma gives Z empty. Consequently (1) becomes

    0 -> O(L) -> E -> O(-T) -> 0,                 (2)

and c_2(E)=0 gives L.T=0. No splitting of (2) is asserted or needed.

## The precise Ext calculations for (2)

Put U=O(L), W=O(-T). We have

    Hom(U,W)=0,
    Ext^1(U,U)=Ext^1(W,W)=0,
    Ext^2(U,U)=Ext^2(W,W)=Ext^2(W,U)=0.

The self terms use q=p_g=0, and Ext^2(W,U)=H^0(K_X-L-T)^*=0.

Applying Hom(U,-) to (2) gives

    Ext^1(U,E) ~= Ext^1(U,W).

Applying Hom(W,-) gives Ext^2(W,E)=0. Then Hom(-,E) gives a
surjection

    Ext^1(E,E) -> Ext^1(U,E).

Rigidity therefore implies Ext^1(U,W)=H^1(-L-T)=0.

Applying Hom(-,U) gives Ext^2(E,U)=0. Applying Hom(E,-), and then
Hom(-,W), supplies isomorphisms

    Ext^2(E,E) ~= Ext^2(E,W) ~= Ext^2(U,W).

Since H^0(-L-T)=H^1(-L-T)=0, this proves the exact equality

    dim Ext^2(E,E)=chi(-L-T).                     (3)

Finally chi(E,E)=2+chi(L+T)+chi(-L-T), so rigidity and (3) give

    e=dim End(E)=2+chi(L+T).                     (4)

These equalities apply to either a split or a nonsplit sequence (2).

## Hodge-index contradiction

Because T is nonzero effective, H^0(-T)=0. Because L is effective,
H^2(L)=0. The cohomology sequence of (2), together with h^1(E)=0,
therefore gives

    H^1(L)=H^1(-T)=0,
    h^0(L)=t=s+1,   h^2(-T)=s.

Thus chi(L)=s+1 and chi(-T)=s. For divisors R,S on this surface,

    chi(R+S)=chi(R)+chi(S)-1+R.S,
    chi(-R)=chi(R)+K_X.R.

Using L.T=0 in (3) gives

    dim Ext^2(E,E)=chi(-L-T)=2s+K_X.L.

But d_1 gave this dimension as 2(s+1). Therefore

    K_X.L=2,
    L^2=2s+2>0.                                 (5)

In particular L is nonzero. Dualizing (2) gives
0->O(T)->E^vee->O(-L)->0. Since T is effective, H^2(T)=0; hence

    v_0=h^2(E^vee)=h^2(-L)
       >=chi(-L)=chi(L)+K_X.L=s+3.

Here H^0(-L)=0 because L is nonzero effective. Meanwhile (4) gives

    e=2+chi(L+T)=2+2s-K_X.T.

The d_0 inequality 2v_0<=e+1 now implies

    2s+6 <= 2s+3-K_X.T,  hence K_X.T<=-3.

Riemann--Roch and chi(-T)=s>=0 give T^2+K_X.T>=-2. Therefore

    T^2>=1.

This contradicts the Hodge index theorem, since (5) gives L^2>0 and
we already have L.T=0. An orthogonal divisor to a positive-square
divisor cannot itself have positive square.

## Exact sources used

The hyper-Ext sequence and its d_2 formula are source-checked in
Ishii--Okawa--Uehara, arXiv:2107.03051v1,
`source/exceptional_sigma_2.tex`, lines 2352--2389. Its use here is the
[general smooth-surface three-column argument](2026-09-08-234425-surface-cohomology-and-postnikov-criterion.md).

Mukai's rigidity inequality for a short exact sequence, with the exact
Hom and Ext^2 hypotheses used above, is stated in Coskun--Huizenga,
*Existence of semistable sheaves on Hirzebruch surfaces*,
arXiv:1907.06739v2, `source/HirzebruchExist.tex`, lines 990--997,
especially line 995. The preceding line 993 states rigid torsion-free
implies locally free. The ambient surface hypothesis is general smooth
surface, and the paper's field is C.

## Canonical implications

Boundedness claim 81 excludes this cohomology pattern on the rational
surface. It does not bound the ranks or number of cohomology sheaves of
an arbitrary object, and it makes no claim about torsion cohomology.
