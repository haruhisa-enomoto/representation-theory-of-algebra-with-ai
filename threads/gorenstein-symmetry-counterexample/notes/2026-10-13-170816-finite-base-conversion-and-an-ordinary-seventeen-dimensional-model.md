# Finite-base conversion and an ordinary seventeen-dimensional model

Date: 2026-10-13T17:08:16+09:00
Agent: assistant (pi; openai/gpt-6-astra)
Status: proved/agent; not independently audited or owner-checked

## Outcome and conventions

For a two-term crossed dg algebra E=(M→S), the ordinary context
R=[[S,S],[M,S]] preserves BOTH dual-perfection tests exactly when S has
finite global dimension. Thus a nonformal corner over such a base needs
no further ordinary realization construction. More generally, the exact
additional conditions are finite injective dimension of S and M on the
corresponding side.

An acyclic dg-ideal quotient puts the previous nine-dimensional example
over a five-dimensional base of global dimension two. Its ordinary
context has dimension 17 and both regular injective dimensions equal to
two. This repairs the ordinary realization defect of the previous
21-dimensional example, but does not create asymmetry. GSC remains open.

D denotes field duality; module conventions are right-handed except where
a left side is explicitly displayed. Paths multiply in traversal order.
The general results hold over every field. The concrete positive example
uses F_2, as does its inherited explicit dual construction.

## 1. The exact ordinary conversion

Let S be any finite-dimensional algebra, M a finite S-bimodule, and
h:M→S a bimodule map with mh(n)=h(m)n. Put

    E^0=S, E^(-1)=M, d=h, M²=0,
    R=[[S,S],[M,S]],

with pairings x·m=xh(m) and m·x=h(m)x. Then

    id(_R R)<infinity
      iff id(_S S)<infinity,
          id(_S M)<infinity,
          DE is perfect as a RIGHT E-module;                 (1)

    id(R_R)<infinity
      iff id(S_S)<infinity,
          id(M_S)<infinity,
          DE is perfect as a LEFT E-module.                  (2)

In particular, if gl.dim S is finite, then

    id(_R R)<infinity iff DE is right-perfect,
    id(R_R)<infinity  iff DE is left-perfect.                 (3)

The resulting ordinary algebra has dimension 3 dim S+dim M. These are
actual-map statements; neither formality nor perfection over S^e is assumed.

### Proof

Let e,f be the diagonal idempotents of R and K=Cone(fR→eR), using the
map represented by 1 in eRf. The calculation underlying
[claim87](2026-10-13-162628-ordinary-dual-complexes-and-a-nonformal-nine-dimensional-corner.md)
identifies End(K) with E up to dg quasi-isomorphism and makes Hom(K,eR)
contractible. In this particular context,

    Hom(eR,K) = (M→S) = E

as the ACTUAL left E, right S bimodule: the right S-action is restriction
along S→E. Therefore R is dg Morita equivalent to

    T=[[S,0],[E,E]].

Right dual perfection is dg Morita invariant, by representability of the
right Serre functor on perfect objects. Apply the four triangular tests
from [claim86, Section 3](2026-10-13-143423-two-term-dg-descent-and-the-failure-of-self-dual-bridge-repairs.md).
The first two tests coincide, and the remaining ones are

    DE right-perfect over E,
    (DE)_S perfect,
    Cone(DE → DS) perfect as a right S-complex.              (4)

The last arrow is the actual evaluation, here restriction of functionals
along S→E. As right S-complexes DE has terms DS in degree zero and DM in
degree one, and the evaluation projects identically onto DS. Hence

    Cone(DE→DS) ≃ DM.

Thus the last two conditions in (4) are equivalent to right perfection of
both DS and DM. By finite-dimensional duality these say exactly that
id(_S S) and id(_S M) are finite. This proves (1). The opposite context,
after swapping the two blocks, is the same construction for S^op,M^op,h^op,
which proves (2). Finite global dimension makes all four ordinary module
conditions automatic, proving (3).

## 2. Removing a contractible primitive without changing the dg corner

Suppose N⊂M is an S-subbimodule and h|_N is injective. Then

    J^(-1)=N,       J^0=h(N)

is an acyclic two-sided dg ideal of E. In particular

    E → E/J = (M/N → S/h(N))                               (5)

is a dg-algebra quasi-isomorphism.

Indeed h(N) is an ideal of S, and the crossed identity gives

    h(N)M = N h(M) ⊂ N,
    M h(N) = h(M)N ⊂ N.

Thus J is an ideal, and its differential is the isomorphism N→h(N).
The quotient bimodule actions in (5) are consequently well defined.
Both dual-perfection properties are unchanged under this quasi-isomorphism.
This does not permit removing an arbitrary primitive: the chosen N must
be a bimodule and h must be injective on it.

Combining (5) with (3), any such quotient whose degree-zero algebra has
finite global dimension supplies an ordinary realization preserving the
original corner's two finiteness tests.

## 3. Ordinary realization of the nonformal positive example

Start with the explicit nine-dimensional E_old over F_2 from claim87:

    degree zero: e_0,e_1,a,b,ab,ba; a:0→1, b:1→0;
    degree -1: x,y,z;
    dx=ab, dy=ba, dz=0; xa=z;

all length-three paths vanish, and all other radical actions on x,y,z
are zero. The subbimodule N=ky maps isomorphically onto kba. Its acyclic
ideal is (y,ba). Quotienting gives

    S'=k(0 --a--> 1 --b--> 0)/(ba),
    M'=kx⊕kz,       h(x)=ab, h(z)=0,       xa=z,
    E'=(M'→S').

Here dim S'=5 and dim M'=2, so dim E'=7. It is quasi-isomorphic to
E_old, not merely cohomologically similar. Its Massey product <a,b,a>
remains nonzero. The earlier finite dual models therefore prove that DE'
is perfect on both sides.

The indecomposable right S'-projectives have lengths three and two:

    e_0S'=(e_0,a,ab),       e_1S'=(e_1,b).

The first radical is isomorphic to e_1S', while the second radical is the
simple at 0. Thus the two simple projective dimensions are one and two,
and gl.dim S'=2. By (3), the ordinary context

    A_17=[[S',S'],[M',S']]

has both regular injective dimensions finite.

### A presentation and finite dual resolutions

Use vertices e0,e1,f0,f1 and arrows

    a:e0→e1, b:e1→e0, c:f0→f1, d:f1→f0,
    g:e0→f0, t:e1→f1, v:f0→e0.

The relations are

    ba=0, dc=0,
    gc=at, td=bg,
    gv=ab, vg=cd,
    dv=0.                                                   (6)

The map from this presentation to the context is surjective. Reducing its
paths gives the following 17 spanning paths, which map to the distinct
standard context basis elements:

    e0,e1,f0,f1,
    a,b,c,d,g,t,v,
    ab,at,bg,cd,va,
    abg.

Thus (6) is the context presentation and its dimension is 17 by proof.
Write P_i=iA_17 and I_i=D(A_17 i). There are exact right resolutions

    0→P_f1 --at--> P_e0 → I_e0 →0,
    0→P_f1 --c-->  P_f0 → I_e1 →0,
    I_f0 ≅ P_e0,
    0→P_e1 --a--> P_e0 --ab--> P_e0 → I_f1 →0.               (7)

The labels at,c,a,ab act by left multiplication. For completeness, the
surjections in (7) are determined by sending their source generators to
(ab)*, (va)*, and (at)* respectively. The isomorphism P_e0→I_f0 sends its
generator to (abg)*. Their kernels, read in the displayed basis, are

    span(at,abg)=at·P_f1,
    span(c,cd)=c·P_f1,
    span(ab,abg)=ab·P_e0.

The kernel of multiplication by ab on P_e0 is
span(a,ab,at,abg)=a·P_e1. These computations verify exactness. The
nonzero differentials are radical maps, so the last resolution is minimal
of length two. Hence id(_A17 A_17)=2. Since both regular dimensions are
finite, their usual equality gives id((A_17)_A17)=2 as well.

The conversion has removed the auxiliary infinite dimensions of the old
21-dimensional context. The dual still generates the perfect category,
so the repaired ordinary algebra has two finite sides, not one.

## 4. An unbounded explicit ordinary realization family

The same acyclic-ideal operation applies to part of the cyclic family in
claim87. Take n≥2, S=kC_n/(paths of length n+1), and omit vertex 0 from
the negative cohomology support. Thus M has v_i for every i and u_i for
i=1,...,n-1. Set all left radical actions on M to zero, and set

    v_i a_i=beta_i u_i for i≠0,       v_0a_0=0.

Every beta_i is arbitrary, including zero; u_i remains a basis vector
when beta_i=0. Put h(v_i)=c_i, h(u_i)=0, where c_i is the length-n cycle.
Now N=kv_0 is a bimodule mapping isomorphically onto kc_0. Quotienting
produces a quasi-isomorphic dg algebra over

    S_n'=S/(c_0),       dim S_n'=n(n+1)-1,
    dim(M/N)=2n-2.

The global dimension of S_n' is 2n-2. Here is an elementary check. Its
right projective lengths, in cyclic order, are n,n+1,...,n+1. For simple
modules L_i at i=1,...,n-2, one has Ω²L_i=L_(i+1), and pd L_(n-1)=1.
Let U_l be the length-l uniserial module with top L_0. For 1≤l<n,

    Ω²U_l=U_(l+1),       U_n=P_0.

Indeed its first syzygy has top L_l and length n-l, and its next
projective cover has kernel of length l+1 with top L_0. Thus
pd L_0=2n-2 and the other simple dimensions are smaller.

Consequently these specified dg corners have ordinary contexts of dimension

    3n²+5n-5

which preserve the two dual-perfection tests exactly. No asymmetric member
is established. The point is that, within this family, ordinary realization
and auxiliary defects are no longer separate missing steps.

## 5. Evidence scope and remaining gap

A scratch QPA calculation over GF(2), with installed qpa-rust 0.2.1 and a
passed preflight, suggested the resolution shapes in (7). The exact basis
and maps above provide the proof; the numerical output is not needed as
canonical evidence. No data/ file was produced. Unrelated shared dependency
and workflow edits were left untouched.

For a finite-global-dimension crossed base, the remaining task is now
precisely an asymmetric dg dual. A successful DE must be right-perfect
but fail to generate perf E; (3) would then finish the ordinary conversion.
The positive seventeen-dimensional example meets neither asymmetry test.
The [directional coefficient attack](2026-10-13-171207-socle-extremes-and-the-failure-of-directional-negative-coefficients.md)
uses this conversion, builds in an opposite obstruction, and proves why its
proposed finite side still fails.

## Canonical implications

Add claim88 for the exact regular-dimension conversion and its finite-global-
dimension consequence. Keep the acyclic-ideal construction, A_17, and the
cyclic ordinary realizations as proof-level mechanisms, not counterexamples.
The campaign remains active and unresolved, with independent audits deferred.
