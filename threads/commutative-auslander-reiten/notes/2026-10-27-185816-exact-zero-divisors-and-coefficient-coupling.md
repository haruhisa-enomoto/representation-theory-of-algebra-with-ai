# A changed coefficient module and an exact-zero-divisor coupling boundary

Date: 2026-10-27T18:58:16+09:00
Agent: /root/structural_route; monogenic-tower extension by /root.
Status: new constructions and deductions are `proved/agent`, not
independently audited or owner-checked. Identified source assertions
retain `proved/literature`. No novelty claim is made.

The task asks whether every projective-free module N over the fixed
eight-dimensional JS coefficient ring with Ext_B^{>0}(N,B)=0 must have
the known two-layer form and the fixed three-arrow normalization. The
normalization assertion is false. The remaining Loewy-length issue is
reduced below to a precise possible discrepancy in the first Betti
number, but not settled.

## 1. An explicit exact pair

Work over Q and specialize the JS parameter to alpha=2. Thus

    B=Q[v,x,y,z]/(v²,z²,xy,vx+2xz,vy+yz,vx+y²,vy−x²).

Write p=vx, q=vy and r=vz for the degree-two basis. Set

    ell=v+x−z,
    h=−6v+2x−y−6z.

Their product is zero. Multiplication from B_1 to B_2, in the ordered
bases (v,x,y,z) and (p,q,r), has the respective matrices

    mult_ell = [ 1   3/2  0  −1/2 ]
               [ 0    1   2    0  ]
               [−1    0   0    1  ],

    mult_h   = [ 2   −3   1   −1 ]
               [−1    2   0    1 ]
               [−6    0   0   −6 ].

The minors in the x,y,z columns are 3 and 12. Both maps are
surjective. Therefore the ideals (ell) and (h) have dimension four,
each consisting of its one-dimensional degree-one part and all of B_2.
The annihilator of either element also has dimension four. The
inclusions resulting from ell*h=0 are consequently equalities:

    Ann_B(ell)=(h),    Ann_B(h)=(ell).                     (1)

This is an exact pair of zero divisors, established by the displayed
hand calculation, not by a bounded Ext computation.

Put C=B/(ell) and N=C. Its resolution is the exact minimal complex

    ... → B --ell→ B --h→ B --ell→ B → N → 0.             (2)

Dualizing (2) again gives an exact alternating complex in every
positive degree. Hence

    Ext_B^i(N,B)=0    for every i>0.                       (3)

The two-sided alternating complex is totally acyclic, so this example
is even totally reflexive. It is nonprojective and projective-free:
its length is four, whereas a nonzero free B-module has length at least
eight. All of its Betti numbers are one.

Since (ell) contains B_2, the ring C is

    C=Q direct_sum Qx direct_sum Qy direct_sum Qz,
    (rad C)²=0,

with v=z−x. In particular H_N=1+3t. The fixed normalization in the
earlier Filt(L) argument is

    Phi_N:(top N)^3 → rad N,
    (a,b,c) ↦ xa+yb+(v−z)c.

Its third arrow equals minus its first arrow, so its rank is two rather
than three. The nonzero vector (1,0,1) is in its kernel. Thus (3) does
not imply that this particular normalization is invertible.

The module is outside the additive normalized positive-L filtration
class: every nonzero member of that class has even top dimension.
Choosing x,y,z instead does normalize N, but the remaining v-action is
the scalar triple (−1,0,1). Its generated algebra is Q, which has a
nonzero commutative quotient. Consequently the commutator-ideal
hypothesis in the earlier normalization obstruction is also absent;
changing the normalization does not restore that proof.

The image of h in C is

    h_bar=8x−y−12z ≠0.                                   (4)

It has square zero. From (2), the positive self-Ext of N over B is

    Ext_B^(2i+1)(N,N)=rad C,
    Ext_B^(2i+2)(N,N)=C/h_bar C,

both of dimension three, for i≥0. This is a new coefficient input,
not an ARC counterexample.

## 2. A nonvanishing lemma for an exact pair

Let (S,n) be any commutative Artinian local algebra over a field, and
let ell,h be an exact pair of zero divisors in S. Assume both ell and h
belong to n but not n². Let M,Y be finite S-modules. Suppose there are

* a minimal generator m of M with ell*m=0;
* a minimal generator y of Y with ell*y=h*y=0.

Then

    Tor_i^S(M,Y)≠0 for every i≥0.                         (5)

Here “minimal generator” means an element outside the radical of the
module. The elements need not generate M or Y by themselves.

### Proof

The homomorphism S/(ell)→M taking 1 to m lifts to a map from the
alternating rank-one free resolution of S/(ell) to a minimal free
resolution P of M. Write f_i:S→P_i for its components. Each f_i(1)
is a minimal generator of P_i. This follows inductively: f_0(1) is
minimal by the choice of m; if f_i(1) is minimal, then multiplying it by
the next differential, ell or h, gives an element not in n²P_i. Its
preimage f_(i+1)(1) cannot lie in nP_(i+1), since the matrix of the
minimal differential of P has entries in n.

After tensoring with Y, f_i(1) tensor y is a cycle because both ell
and h kill y. It has nonzero image modulo n(P_i tensor Y), whereas
every boundary lies in n(P_i tensor Y), again by minimality of P.
This proves (5).

This proof is the one-element refinement of the proof in Petter
Andreas Bergh, Olgur Celikbas and David A. Jorgensen, *Homological
algebra modulo exact zero-divisors*,
[arXiv:1012.3010v2](https://arxiv.org/abs/1012.3010v2), local source

    references/items/arxiv/1012.3010v2/source/arxiv-source.tex
    lines 257–280.

The source statement assumes ell*M=0 and ell*Y=h*Y=0. The argument
above spells out why just the indicated two generators suffice; the
refinement, rather than the source's stronger assumptions, is used
below. Its conventions are commutative Noetherian local rings, stated
at lines 130 and 166.

## 3. Every pure C-free coupling is nonrigid when the pair remains minimal

Let S be a finite free commutative local B-algebra. Assume that the
images of ell and h are minimal generators of rad S. Suppose a nonzero
finite S-module M has

    M restricted to B ≅ C^a,    a≥1.                     (6)

Then

    Ext_S^i(M,M)≠0 for every i≥1.                         (7)

There is no assumption on the commuting action, its number of
generators, grading, coefficient corrections, or Frobenius property.
In particular this assertion covers arbitrary multiplicities in (6),
not just the cyclic case a=1. It does not say that M is periodic over S.

### Proof

Flatness preserves (1), so ell,h remain an exact pair in S. The module
M is annihilated by ell, and is free over C. Put

    G=S/m_B S,    W=M/m_C M,    U=m_C.

Since U²=0 and M is C-free, there is a natural isomorphism

    m_C M ≅ U tensor_Q W.

The S-action on the right factors through G and acts on W; it acts
trivially on the coefficient factor U. In particular

    soc_S(m_C M)=U tensor_Q soc_G(W).                     (8)

On the other hand, by (4),

    hM=Q*h_bar tensor_Q W,
    hM intersect soc_S(m_C M)
       =Q*h_bar tensor_Q soc_G(W).                       (9)

The nonzero finite module W over the Artinian local ring G has a
nonzero socle. Since dim_Q U=3 while Q*h_bar has dimension one,
(8) is not contained in hM. Thus soc_S M is not contained in hM.

Let D denote Q-linear duality. The equality

    rad_S(DM) = {f in DM : f(soc_S M)=0}

shows that DM contains an element y outside its radical which vanishes
on hM: choose a linear functional vanishing on hM but not on a socle
vector supplied by (8)–(9). Then hy=0; also ell*y=0 because ell*M=0.
Every minimal generator m of M is killed by ell. Apply (5) with Y=DM,
and use the finite-dimensional duality

    D Tor_i^S(M,DM) ≅ Ext_S^i(M,M).

This proves (7).

The minimality hypothesis is substantive. For example a finite-free
extension adjoining a square root of ell can put ell in (rad S)².
The argument does not cover that situation, even though exactness of
the pair persists by flatness. This is a precise ramification boundary
for the new coefficient input.

For mixed restrictions B^p direct_sum C^a, a direct application of the
same lemma still works whenever

    Ann_M(ell) is not contained in (rad S)M,
    soc_S M is not contained in hM.                      (10)

The second condition gives the required generator of DM. No assertion
is made that (10) always holds for mixed actions; free-to-nonfree
generation can defeat the first condition. Under pair minimality, any
rigid mixed action must fail at least one condition in (10).

## 4. The exact interface when pair minimality is lost

Retain finite B-freeness of S and (6), but do not assume minimality of
ell,h. Set T=S/(ell). The exact pair gives

    Hom_S(T,S)=(h)≅T,    Ext_S^{>0}(T,S)=0.

Derived adjunction therefore gives the all-degree regular-target
comparison

    Ext_S^i(M,S) ≅ Ext_T^i(M,T)    (i≥0).                 (11)

For self-Ext, however, the appropriate change-of-rings spectral
sequence has terms

    E2^(p,q)=Ext_T^p(M,H_q) => Ext_S^(p+q)(M,M),

where

    H_0=M,
    H_q=Ann_M(h) for positive odd q,
    H_q=M/hM for positive even q.

The source gives these coefficient groups and the spectral sequence
at lines 166–187 and 284–320. Its low-degree exact sequence is

    0 → Ext_T^1(M,M) → Ext_S^1(M,M)
      → Hom_T(M,Ann_M h) --d2→ Ext_T^2(M,M).              (12)

Thus the possible loss of the odd coefficient contribution is the
specific transgression d2 in (12); it must be allowed in a ramified
construction. The nonzero vector space Hom_T(M,Ann_M h) alone does
not prove nonrigidity. Nor does the periodic B-resolution prove that
M has a periodic S-resolution. Formula (11) is a valid regular-target
transfer, while an actual construction outside Section 3 must control
(12) and the higher differentials rather than assume they vanish.

## 5. What follows for arbitrary regular-orthogonal B-modules

There is a useful source-supported constraint that stops short of the
proposed universal classification. Let N be any nonfree finite
B-module with Ext_B^{>0}(N,B)=0, and set K=Omega N. Every indecomposable
summand of K is torsionless, nonprojective and semi-Gorenstein-projective.
For such modules Ringel–Zhang prove constant syzygy dimension vectors.
Precisely, Theorem 1.4(1) of

    Claus Michael Ringel and Pu Zhang,
    Gorenstein-projective modules over short local algebras,
    arXiv:1912.02081v6 (https://arxiv.org/abs/1912.02081v6),
    references/items/arxiv/1912.02081v6/source/arxiv-source.tex,
    lines 112–134, 168–174, and 305–314,

applies over B: its Hilbert type is (e,a)=(4,3), and it is not
self-injective. The source assumes a finite-dimensional local
k-algebra with residue field k. It does not require commutativity or
total reflexivity, but its torsionless hypothesis must be retained.

Write u=beta_1(N) and t=beta_0(N). The theorem gives

    H_K=(u,3u),    beta_i(N)=u for every i≥1.              (13)

The module K has no simple direct summand, since such a summand would
contradict its positive regular-target Ext vanishing. In the present
ring one can see Ext_B^1(k,B)≠0 directly: the top-to-socle maps from
m_B to B already form a space of dimension 12, while the restriction
image from B has dimension at most seven. Thus soc K=m_B K. In its
embedding K⊂m_B B^t, we obtain

    dim(m_B² N)=3t−dim(K intersect m_B²B^t)=3(t−u).

Together with length N=8t−4u this proves the complete radical-layer
identity

    H_N=(t,4t−u,3(t−u)),    t≥u.                         (14)

In particular the Betti sequence is constant from degree one, and N
has Loewy length two exactly when t=u. If N=B^f direct_sum N_0 with
N_0 projective-free, then t−u decreases by f on removing the free
summand. The argument does not establish that the remaining difference
must be zero. Formula (14) has the same numerical shape as

    u*(1+3z)+(beta_0(N)−u)*(1+4z+3z²),

but a Hilbert-series equality is not a splitting theorem.

Consequently the precise unresolved classification question is whether
a projective-free regular-orthogonal B-module can have
`beta_0(N)>beta_1(N)`. The current source does not settle it: its remark
at lines 329–335 explicitly warns that semi-Gorenstein-projectivity
alone can allow Loewy length three over short local algebras. Those
examples are not asserted here to occur over the fixed commutative B.
No finite prefix of Ext vanishing is substituted for the all-degree
hypothesis in (13)–(14).

## 6. Monogenic ramification cannot restore rigidity

This section is a new deduction by /root from the previously proved
[monogenic restriction bound](2026-10-27-182159-monogenic-extensions-and-first-ext.md).
Let A be a finite-dimensional local k-algebra, and let
S=A[t]/(g(t)) be local with the same residue field k, where t is central
and g is central monic. For every finite S-module M,

    Ext_S¹(M,M)=0 implies Ext_A¹(M,M)=0.                  (15)

To prove this, subtract the scalar residue of t and write U for the
resulting action on M. It is nilpotent, say U^n=0, since it is induced
by an element of rad S. On V=Ext_A¹(M,M), the commuting source and
target actions U^*,U_* both have nth power zero. Therefore
(U_*−U^*)^(2n−1)=0, over any characteristic. If V is nonzero, this
nilpotent endomorphism has nonzero kernel. The monogenic bound gives

    dim Ext_S¹(M,M)≥dim ker(U_*−U^* on V)>0.

This proves (15). It iterates through every finite tower of such local
monogenic extensions; no vanishing into the regular module is used.
The common-residue-field hypothesis is part of this statement.

Now let S₀ satisfy Section 3, and form any such tower S₀→S₁→...→S_d.
Every S_d-module whose B-restriction is C^a, a>0, still has nonzero
first self-Ext over S_d: its restriction to S₀ has nonzero first
self-Ext by (7), and (15) propagates nonrigidity up the tower. This
remains true even when adjoining roots makes ell or h nonminimal in
the final ring. Thus that ramification shortcut cannot remove the
obstruction while retaining the pure coefficient input. The argument
does not exclude other nonmonogenic extensions or changed mixed
coefficient restrictions.

## Work record

The parent asked for the exact-pair input and then its finite-free
coupling interface. The pair, fixed-normalization refutation, and the
socle argument in Section 3 were constructed here. The Tor-cycle
argument was adapted with explicit weaker hypotheses from the cited
primary source. The partial classification uses the precise
Ringel–Zhang statement and a new elementary layer count; its remaining
gap is recorded above. Local catalog lookup preceded targeted primary
source use. No native computation or source download was needed.

## Canonical implications

The fixed three-arrow normalization does not classify all regular-Ext-
orthogonal coefficient modules. The exact-pair input supplies a concrete
alternative, together with an all-degree obstruction under pair minimality
and a first-degree obstruction after further local monogenic towers. The
ramified change-of-rings transgression is retained for operations outside
these scopes. For arbitrary regular-orthogonal B-modules, the remaining
initial-rank discrepancy in (14) is an explicit unresolved classification
question, not a splitting or Loewy-length theorem.
