# A twisted periodic algebra with a nonperiodic two-dimensional module

Date: 2026-09-08T22:46:18+09:00
Agent: /root, with independent calculations and audits by
/root/phantom_presilting, /root/boundedness_construction and /root/gsc_n2
Status: proved/agent; not owner-checked

## Statement

Let k be an algebraically closed field containing an element q of infinite
multiplicative order. There is a connected, split basic, 36-dimensional
self-injective k-algebra Λ(q) with the following properties:

1. Every simple right module has least syzygy period four.
2. There is an actual bimodule isomorphism
   Ω⁴_(Λ(q)^e)(Λ(q)) ≅ _1Λ(q)_φ for some k-algebra automorphism φ.
3. For every λ in k*, there is a two-dimensional right module U_λ with
   Ω²(U_λ) ≅ U_(qλ), and Hom(U_λ,U_μ)=0 when λ≠μ.
4. Λ(q) is not periodic as a bimodule.

Thus the unrestricted Periodicity Conjecture is false at proved/agent
status. One may take k=C and q=2, or k an algebraic closure of F_2(t)
and q=t. The latter is the field of the current classical allocation.
The construction, path bases, simple resolutions and module recurrence
below hold over every field and every nonzero q. Algebraic closedness is
used only when applying the exact cited theorem that supplies twisted
bimodule periodicity.

The proof uses elementary path calculations and Green–Snashall–Solberg's
Theorem 1.4. It does not infer an infinite orbit from a finite computation.
Publication priority remains subject to the source assessment below.

## Presentation and conventions

Modules are finite-dimensional right modules; paths multiply in traversal
order. Capital letters below are arrow names. The quiver is

```text
a,A : 1 -> 2,       b,B : 2 -> 3,       c,C : 3 -> 1.
```

The defining relations of Λ(q) are

```text
ab = q^(-1) AbCaB,      AB = q aBcAb,
bc = BcAbC,             BC = bCaBc,
ca = CaBcA,             CA = cAbCa,

abC = bcA = caB = ABc = BCa = CAb = 0.
```

The next two sections prove a slightly more general statement to make the
cyclic structure of the calculation explicit. Write a_1=a, a_2=b, a_3=c
and a_1'=A, a_2'=B, a_3'=C, with indices modulo three. Let f cycle the
lowercase arrows and separately the uppercase arrows, let bar interchange
parallel arrows, and put g=bar f. Thus g=(a B c A b C) is a six-cycle.
Define

```text
L_α = α gα g²α g³α g⁴α,
B_α = α gα g²α g³α g⁴α g⁵α,
H_α = gα g²α g³α g⁴α.
```

Choose nonzero scalars c_α with c_(a_i)c_(a_i')=K independent of i.
Set x_i=c_(a_i), so c_(a_i')=K/x_i. The relations are

```text
α fα = c_(barα) L_(barα),       α fα g(fα)=0.          (1)
```

The displayed one-parameter algebra has K=1, (x_1,x_2,x_3)=(q,1,1).

## An exact path basis

Both kinds of mixed cubic vanish. Indeed

```text
α gα f(gα) = c_(fα) α L_(fα) = 0,
```

because the last expression begins with α fα g(fα). Reducing the first
or last pair in the f-triangle gives

```text
c_(barα) B_(barα) = c_(gα) B_α.                       (2)
```

At vertex i this says

```text
B_(a_i') = (x_i/x_(i+1)) B_(a_i).                    (3)
```

The primed triangle gives the same equality precisely because the products
c_α c_(barα) are constant. A four-arrow f-path vanishes: reducing its
first pair produces a mixed gf cubic at its end. Reducing its middle pair
instead shows B_α α=0, since its nonzero coefficient can be canceled.
These are all length-seven g-paths. Every path that changes between f
and g transitions contains a mixed zero cubic. Consequently all paths of
length at least seven vanish. Pure f-paths of lengths two and three reduce
to g-paths of lengths five and six.

At each vertex i the following twelve elements therefore span e_iΛ:

```text
e_i;
u_l = a_i g(a_i)...g^(l-1)(a_i),      1≤l≤5;
v_l = a_i' g(a_i')...g^(l-1)(a_i'),   1≤l≤5;
ω_i = B_(a_i).
```

Here is a direct independence proof. Take a vector space W_i with these
twelve formal basis vectors, assigning each its indicated end vertex.
Let e_i act on the two outgoing arrows to give u_1,v_1. On each branch,
right multiplication by its next g-arrow advances the index, with terminal
values u_5 -> ω_i and v_5 -> (x_i/x_(i+1))ω_i. The only nonzero
f-continuations are

```text
u_1 f(a_i)  = c_(a_i') v_5,
v_1 f(a_i') = c_(a_i) u_5.
```

All other arrow products are zero. These actions satisfy (1). At the
vertex vector this is their definition. At a branch vector of length one,
the only nonzero relation check is the f-triangle, and it is (2)–(3);
the other case is a mixed cubic, with both sides zero. At a branch vector
of length at least two, the quadratic side has a forbidden mixed
transition or dies after reaching the socle, whereas the length-five side
has a forbidden f-continuation or length at least seven. Both vanish.
The cubic zero relations also vanish: from the vertex vector the f-step
reaches a length-five branch and the next arrow is forbidden; from a
length-one branch the first two further arrows reach the socle or zero;
from a longer branch they give zero. Every product from ω_i is zero.

Thus W_i is an actual right Λ-module, generated by its vertex vector,
and e_iΛ surjects onto W_i. The spanning bound proves independence.
In particular dim Λ=36, dim e_iΛ=12, J⁷=0, J⁶≠0, and
soc(e_iΛ)=kω_i≅S_i. The relations are admissible: J_Q⁷ is contained in
their ideal, which is contained in J_Q². The quiver is connected, so Λ is
indecomposable; its semisimple quotient is k³.

## Exact minimal resolutions of the simple modules

Fix i, put α=a_i, β=a_i', and write α_j=f^jα, β_j=f^jβ.
Let P_j=e_jΛ and

```text
κ_i = c_(gα)/c_α = c_β/c_(fα) = K/(x_i x_(i+1)).
```

Using columns for coordinates, define right-module maps by left
multiplication by the indicated paths:

```text
d1 = (α, β): P_(i+1)^2 -> P_i,

d2 = [ α_1       -c_α H_α ]: P_(i+2)^2 -> P_(i+1)^2,
     [ -c_β H_β   β_1     ]

d3 = (α_2, κ_i β_2)^T: P_i -> P_(i+2)^2.
```

The relation formulas give d1d2=0. They also give d2d3=0, using
κ_i c_α=c_(gα) and κ_i c_(fα)=c_β.

The image of d1 is rad P_i, of dimension eleven. Hence ker d1 has
dimension thirteen. Let v,w denote the columns of d2. Thirteen
independent vectors in its image are obtained as follows:

- v,w themselves have independent degree-one leading entries.
- The five successive g-continuations of v, starting with g(α_1),
  are pure first-coordinate g-paths of lengths two through six beginning
  α_1. Their second coordinates vanish by a mixed cubic.
- The five corresponding continuations of w are pure second-coordinate
  g-paths beginning β_1, again of lengths two through six.
- vα_2 has nonzero length-five paths in the two opposite branches.
  In particular, its first-coordinate branch differs from the five
  first-coordinate paths already listed.

The path basis makes these thirteen vectors independent. Thus
im d2=ker d1 and dim ker d2=24−13=11.

Finally ker d3=kω_i. To see this directly, e_i maps to a vector with
length-one entries. The unprimed length-one basis vector has a unique
length-two second component, and the primed one has a unique length-two
first component. Unprimed branch vectors of lengths two through five
map to pure second-coordinate g-paths of lengths three through six;
primed branch vectors give the corresponding pure first-coordinate paths.
These eleven images are independent, and ω_i is killed. Therefore
im d3=ker d2.

Every entry of the differentials is radical. We have proved an exact
minimal sequence

```text
0 -> S_i -> P_i -> P_(i+2)^2 -> P_(i+1)^2 -> P_i -> S_i -> 0.  (4)
```

The successive syzygy dimensions are 1,11,13,11,1. Thus S_i has least
period four, for all i and every permitted parameter over every field.

## Twisted bimodule periodicity

Green–Snashall–Solberg, Theorem 1.4, proves that a finite-dimensional
indecomposable algebra over an algebraically closed field, all of whose
simple right modules are periodic, is self-injective and has an actual
twisted regular bimodule as a positive bimodule syzygy. Their proof takes
the least common simple period for that syzygy index. Applying (4)
therefore gives

```text
Ω⁴_(Λ^e)(Λ) ≅ _1Λ_φ                                  (5)
```

for an automorphism φ. This is an isomorphism of actual bimodules.
The theorem does not assume symmetry or finite representation type.
Its title mentions finite representation type, but Theorem 1.4 explicitly
removes that restriction. Its twist notation uses the inverse of our
convention, which does not affect the existence assertion (5).

An explicit formula for φ is unnecessary for the refutation. In
particular, the proof does not depend on a provisional Casimir calculation
or on lifting a stable bimodule isomorphism to an actual one.

## A nonperiodic module

Return to (x_1,x_2,x_3)=(q,1,1), K=1. For λ≠0, let U_λ have
dimension vector (1,1,0), with a acting by λ, A by 1, and the other
arrows acting by zero. Put s_1=abc and s_2=bca. The path bases above
may be written

```text
P1: e1,a,A,aB,Ab,aBc,AbC,aBcA,AbCa,aBcAb,AbCaB,s1;
P2: e2,b,B,bC,Bc,bCa,BcA,bCaB,BcAb,bCaBc,BcAbC,s2.
```

The natural cover π:P1->U_λ kills r=a−λA. Left multiplication by r
gives h:P2->P1, with this complete image table:

| Input | Image under h |
|---|---|
| e2 | a−λA |
| b | q⁻¹ AbCaB−λAb |
| B | aB−λq aBcAb |
| bC | −λAbC |
| Bc | aBc |
| bCa | −λAbCa |
| BcA | aBcA |
| bCaB | −λAbCaB |
| BcAb | aBcAb |
| bCaBc | −λq s1 |
| BcAbC | s1 |
| s2 | 0 |

The first nine images and s1 are independent by the path basis: they
occupy the arrow-combination position, both g-branch positions of each
length two through five, and the socle. Hence rank h=10=dim ker π,
so im h=ker π. The extra length-five terms in the second and third
rows do not affect this triangular independence.

Now set

```text
w = BC+qλbc = bCaBc+qλBcAbC.
```

The table shows h(w)=h(s2)=0. The two vectors are nonzero and
independent, and rank h=10 shows that they span its kernel. The
triangle relations and zero cubics give

```text
w a = qλs2,       w A = s2,       s2J=0,
```

using BCA=bca and BCa=bcA=0. Thus ker h=wΛ≅U_(qλ).
It lies in rad P2, so h:P2->ker π is a projective cover. We obtain
the exact minimal sequence

```text
0 -> U_(qλ) -> P2 --left(a−λA)--> P1 -> U_λ -> 0,
```

and therefore

```text
Ω^(2n)(U_λ) ≅ U_(q^nλ)       for every n≥0.            (6)
```

A homomorphism U_λ->U_μ is given by one scalar at each of vertices
1 and 2. Commutation with A=1 makes these scalars equal, and commutation
with a gives (λ−μ)s=0. Consequently End(U_λ)=k and
Hom(U_λ,U_μ)=0 for λ≠μ. Each U_λ is nonprojective because all
indecomposable projectives have dimension twelve.

If q has infinite multiplicative order, (6) gives pairwise nonisomorphic
even syzygies, with no stable isomorphisms between different parameters.
A positive bimodule period p of Λ would induce Ω^p≅Id on the stable
module category: tensor its projective bimodule resolution with a right
module; the resolution is split exact on the left and its terms give
projective right modules. Squaring this stable period would give
U_(q^pλ)≅U_λ stably, contradicting the zero Hom space. Thus Λ has
no positive bimodule period. This proves the statement.

## Sources and exact scope

- E. L. Green, N. Snashall and Ø. Solberg, *The Hochschild cohomology
  ring of a selfinjective algebra of finite representation type*,
  Proc. Amer. Math. Soc. 131 (2003), 3387–3393,
  DOI 10.1090/S0002-9939-03-06912-0. Theorem 1.4 and proof,
  pp. 3390–3391, supply (5) for the least common simple period.
  Right-module and algebraically closed-field conventions occur on
  p. 3387. The local text is
  `references/derived/text/green-snashall-solberg-selfinjective-finite-type-theorem14.txt`;
  PDF pages 4–5 were visually checked against the source.
- A. Chan, E. Darpö, O. Iyama and R. Marczinzik, *Periodic trivial
  extension algebras and fractionally Calabi–Yau algebras*,
  arXiv:2012.11927v4. The source `arxiv-source.tex`, lines 225–248,
  states the unrestricted Periodicity question; lines 589–604 define
  actual twisted bimodule periodicity and its outer-order criterion.
  The source has no symmetry restriction on the question.
- A. Chan, O. Iyama and R. Marczinzik, *Preprojective algebras and
  generalisations: A short survey*, arXiv:2606.25694v1 (June 24, 2026),
  source `mainversion2april2026_1_.tex`, lines 769–775, still records
  the general implication from twisted periodicity to periodicity as open.
- J. Haugland and M. Sandøy, *Higher Koszul algebras and the
  (Fg)-condition*, arXiv:2503.14098v2, source `main.tex`, lines
  724–726, likewise states the unrestricted conjecture. This source
  is a paper about higher Koszul algebras, not the FD Atlas.

The construction deforms the scalar conditions of weighted surface
algebras. The proof above establishes the new parameter presentation
directly; no symmetric weighted-surface theorem is applied to it.

For q≠1 the algebra is not symmetric. Indeed, any linear functional τ
with τ(xy)=τ(yx) has τ(abc)=τ(bca) and τ(ABC)=τ(BCA).
The equalities ABC=qabc and BCA=bca then imply τ(abc)=0.
But kabc is a nonzero right ideal, so the pairing τ(xy) is degenerate.
This also explains why a theorem restricted to symmetric algebras cannot
settle the present example.

The source comparison separates the present assertion from known methods.
Erdmann's *Algebras with non-periodic bounded modules*, arXiv:1601.07480v1,
`arxiv-source.tex`, lines 538–553, already proves scalar drift
Ω²M(λ)≅M(vλ) for weakly symmetric special biserial band modules. That
mechanism is not claimed as new. The assertion established here is its
coexistence with all simple modules four-periodic in the displayed algebra.

Erdmann–Skowroński's *Weighted surface algebras*, arXiv:1703.02346v3,
`arxiv-source.tex`, lines 2818–2830 and 2852–2873, requires parameters
constant on g-orbits. Here there is one g-orbit, whereas the coefficients
are not constant when q≠1. The same restriction persists in
Skowroński–Skowyrski, *Generalized weighted surface algebras*,
arXiv:2106.15218v3, `GWSA_5Jan2024.tex`, lines 408–415, and Eisele,
*Bijections of silting complexes and derived Picard groups*,
arXiv:2101.06258v2, `silting_reduction.tex`, lines 438–496.
Ladkani's *From groups to clusters*, arXiv:1608.00321v1,
`grpcluster.tex`, lines 3289–3343, also considers f-invariant left
coefficients and f-/g-invariant power series. The present coefficients
vary within the f-cycles too, so this is not merely that extension.

The recent Erdmann–Jaworska-Pastuszak–Skowyrski classification,
*Tame symmetric algebras of period four with small Gabriel quivers*,
arXiv:2603.25581v2, `smallAGQT_FINAL_subm_Symmetry.tex`, lines 188–199,
assumes symmetry and does not cover this example. The relevant 2026
Chan–Iyama–Marczinzik followup, arXiv:2604.19582v1, `Mainnew.tex`,
lines 947–958, concludes twisted periodicity in its higher-preprojective
setting and gives no general untwisting theorem.

On September 8, the CDIM forward-citation query completed both providers:
18 Semantic Scholar and 5 OpenAlex records, with 20 distinct works after
deduplication. Plausible recent followups and the construction literature
were read at the locators above; this was not a full reading of all citing
papers. No matching prior counterexample was found. The negative search
does not certify publication priority; differently named or unpublished
constructions may remain outside its coverage. The machine-readable query
output is listed in the computation record.

## Computation and independent audit

The finite computation supports the explicit algebra and formulas; the
unbounded statement (6) is proved by the kernel table. The reproducible
Rust QPA certificate and verification command are recorded in
[`results/periodicity-conjecture-proof/skew-markov.md`](../../../results/periodicity-conjecture-proof/skew-markov.md).

The lead's Rust QPA pilot over Q,q=2 found dim Λ=36, the simple
syzygy dimensions in (4), and U_1's fourth and eighth syzygies U_4 and
U_16. The same simple-period calculation passed over GF(8) at a
primitive parameter and over GF(2) at q=1; those finite-field tests do
not establish nonperiodicity. A separate Rust QPA regular-bimodule
calculation over Q,q=2 returned successive syzygy dimensions
396,468,396,36, with the fourth syzygy nonisomorphic to the regular
bimodule. This only excludes period four at that specialization; (6)
excludes every positive period.

One reference check in original GAP 4.11.1 / QPA 1.36 over Q,q=2
agreed: all three simple periods were four and the even syzygies of
U_1 had normalized parameters 2,4,8,16. Subsequent checks use the
owner's preferred Rust QPA engine.

/root/phantom_presilting supplied the general path-basis and simple
resolution proof. The lead and /root/gsc_n2 independently checked its
module actions, spanning argument and ranks. /root/boundedness_construction
supplied the exact two-step module sequence; the lead and
/root/phantom_presilting checked every row and the stable Hom obstruction.
Two independent Ext comparison calculations also detect the nontrivial
q² parallel-arrow ratio, but the theorem does not depend on them.

## Canonical implications

- The general Periodicity assertion is refuted at proved/agent status,
  including over C and over an algebraic closure of F_2(t).
- The existing theorem over fields algebraic over a finite field remains
  valid. The present counterexample requires an element of infinite order.
- The counterexample resolves classical allocation 40. The other classical
  conjectures, including Boundedness, are unaffected by this proof.
- A symmetry-restricted Periodicity question is not decided by this note.
  The actual algebra is weakly symmetric and, for q≠1, nonsymmetric.
