# Controlled restriction and radical-square-zero tubes

Date: 2026-11-06T17:07:33+09:00
Agent: Codex

Status: proved/agent, using the separated-quiver and hereditary-category
results specified below. This is a constructing-agent proof, not
independently audited or owner-checked. No historical novelty is claimed.
Problem 12 remains unresolved for arbitrary tame algebras.

All algebras are finite dimensional over an algebraically closed field k,
and modules are finite-dimensional right modules. Let K be the Kronecker
algebra with arrows 1→2, and let L be its full exact subcategory of modules
without simple direct summands. Write [C](M,N) for the maps factoring
through finite direct sums of objects of C.

## 1. Statements

Let B be basic, with primitive orthogonal idempotents e_i and radical J.
Partition its vertices into sets E_v and form the unital subalgebra

```text
A = (⊕_v k f_v) ⊕ J  ⊂ B,       f_v = Σ_{i∈E_v} e_i.
```

Thus A identifies vertices of B and has the same radical J. Let
R:mod B→mod A be restriction.

**Transfer theorem.** Suppose F:L→mod B is a k-linear controlled exact
embedding with control class C, and suppose

```text
[B/J](FX,FY) ⊆ [C](FX,FY)       for all X,Y∈L.          (1)
```

Then RF is controlled by add(RC ∪ {A/J}). In particular, if
F₀:mod K→mod B is a fully faithful exact k-linear functor, then
RF₀ restricted to L is controlled by A/J alone.

**Radical-square-zero consequence.** Let A be any finite-dimensional
algebra with (rad A)²=0. Every homogeneous stable tube T in mod A lies
in the image of a k-linear exact embedding L→mod A controlled by
semisimple A-modules. If S_n is the module of quasi-length n in T, then

```text
ann_A(S_2) = ann_A(T).
```

Neither assertion in this consequence requires A to be tame. For tame A
it proves Problem 12. The more general transfer theorem does not require
the radical to have square zero.

## 2. Morphisms after identifying vertices

For B-modules M,N, write M_i=Me_i and N_i=Ne_i. An A-linear map
RM→RN has blocks f_{ji}:M_i→N_j with i,j in the same part E_v.
Commuting with all elements of e_aJe_b gives two kinds of equations:

- The diagonal blocks f_{ii} constitute a B-linear map M→N.
- For i≠j, f_{ji} kills (MJ)e_i and has image in (soc N)e_j.

For the second assertion, use radical elements ending at i to obtain
the first condition, and radical elements starting at j to obtain the
second. Conversely, these conditions on every block imply A-linearity.
They use that J is the same subspace of A and B. Hence there is a
natural vector-space decomposition

```text
Hom_A(RM,RN) = R Hom_B(M,N) ⊕ O(M,N),                 (2)
```

where O consists of the off-diagonal blocks, each of which factors from
(top M)e_i to (soc N)e_j, with i≠j in one part. Every such map factors
through the simple A-module at v. The diagonal part of any map factoring
through a semisimple A-module factors through semisimple B-modules.

We also need the diagonal part of a composite through RZ. If
RM→RZ→RN are A-linear maps, its i,i block is the composite of the two
diagonal B-linear parts plus a sum of terms through Z_j with j≠i.
Each of these extra terms kills (MJ)e_i and lands in (soc N)e_i, so
factors through the simple B-module at i. This conclusion does not
require Z to have no simple direct summand.

Apply these observations to M=FX and N=FY. For
D=add(RC ∪ {A/J}), equation (1) gives

```text
[D](RFX,RFY) = R[C](FX,FY) ⊕ O(FX,FY).               (3)
```

Indeed, the right side factors through D. For the opposite inclusion,
take a factorization through RC or A/J and use the diagonal-composite
calculation: its diagonal lies in [C], while its off-diagonal lies in O.
Equations (2)–(3) and control of F now give

```text
Hom_A(RFX,RFY) = RF Hom_L(X,Y) ⊕ [D](RFX,RFY).
```

Restriction preserves exactness and faithfulness, proving the first
part of the transfer theorem.

## 3. Why a full Kronecker embedding satisfies the condition

Let F₀:mod K→mod B be fully faithful and exact, and put
U=F₀S_1 and V=F₀S_2. These are orthogonal bricks: each endomorphism
ring is k, and both Hom spaces between them vanish. Every F₀X has a
finite filtration with factors U and V.

Suppose a simple B-module S has both

```text
Hom_B(F₀X,S) ≠ 0,       Hom_B(S,F₀Y) ≠ 0.
```

The filtrations imply that there are U',V' in {U,V} with nonzero maps
U'→S and S→V'. Their composite is nonzero, since the first map is
surjective and the second injective. Orthogonality forces U'=V', and
the brick condition makes the composite invertible. Thus S≅U or S≅V.

For X,Y in L neither possibility yields a nonzero factorization. If
S≅U, fullness gives

```text
Hom_B(S,F₀Y) ≅ Hom_K(S_1,Y) = 0,
```

because the common kernel of the two arrows of Y is zero. If S≅V,
then

```text
Hom_B(F₀X,S) ≅ Hom_K(X,S_2) = 0,
```

because the two arrow images of X span its space at vertex 2. Therefore
[B/J](F₀X,F₀Y)=0 for all X,Y∈L. The first part of the theorem applies
with C=0 and proves control by A/J.

The whole-category hypothesis on F₀ matters to this argument: it
supplies U,V and their filtrations. It is not a claim that an arbitrary
controlled functor defined only on L satisfies (1).

## 4. Homogeneous tubes and the separated quiver

We may suppose A is basic; Morita equivalence preserves all the
assertions in the radical-square-zero consequence. Write A=kQ/J_Q²
and let Qˢ be the separated quiver, with vertices i⁺,i⁻ and one arrow
i⁺→j⁻ for each arrow i→j of Q. Put H=kQˢ. The algebra inclusion

```text
A → H,       e_i ↦ e_{i⁺}+e_{i⁻},       a ↦ aˢ       (4)
```

has the form of section 1 and identifies the radicals. Its restriction
functor G is exact: it takes a representation with spaces V_i at i⁺
and W_i at i⁻ to the A-module with space V_i⊕W_i at i and arrows
from the V part to the W part.

The usual separation functor sends an A-module M to the H-module

```text
S(M)_{i⁺} = (M/MJ)e_i,       S(M)_{i⁻} = (MJ)e_i,
```

with the induced arrow maps. Choosing complements to MJ identifies
G S(M) with M. The choice need not be natural; only objectwise
identification is needed here.

First, a stable tube of A contains no simple module. If S is simple
and S→N is an irreducible map to an indecomposable nonsimple module,
its image lies in NJ: a simple submodule outside NJ splits off when
J²=0. A projective cover P→N induces a surjection PJ→NJ between
semisimple modules, so S→N lifts to S→PJ→P→N. If S is not projective,
the map S→P cannot split, and irreducibility forces P→N to split.
Thus N is projective. A simple nonprojective module therefore cannot
lie in a stable tube, whose irreducible successors stay in that
projective-free component.

Auslander–Reiten–Smalø, Proposition X.2.5, shows that S takes an almost
split sequence to an almost split sequence whenever its starting term
is not simple. Proposition X.2.7 and its proof identify a whole
component without simples with a regular component of H. Consequently,
S identifies the chosen T, including its meshes and quasi-lengths,
with a homogeneous tube T' of a connected component H₀ of H.

A connected finite-dimensional hereditary algebra with a stable tube
is Euclidean: Dynkin algebras are representation finite and wild
hereditary regular components have shape Z A∞. Thus H₀ is tame
hereditary even if other components of H, or A itself, are wild.

## 5. The Kronecker embedding and the annihilator

A tame hereditary algebra is tame concealed, hence is the endomorphism
algebra of a tilting bundle on a domestic weighted projective line.
Under this realization every homogeneous tube consists of the modules
Hom(T,S_x[n]) at an ordinary point x. Here is why the chosen tube is
included: the derived equivalence commutes with τ; an indecomposable
object is a shift of a sheaf; and no nonzero vector bundle on a domestic
weighted projective line is τ-periodic, since twisting by the dualizing
element changes its degree by a nonzero multiple of its rank. Periodic
objects therefore come from torsion sheaves. All torsion sheaves lie
in the module heart under Hom(T,−), and rank-one tubes are precisely
the ordinary-point tubes.

Apply [the tilting-bundle construction](2026-11-06-140553-problem-12-tilting-sheaves.md)
to H₀. It supplies a full exact functor F₀:mod K→mod H₀ containing
T', preserving its quasi-length, with the second module of each
ordinary tube faithful over H₀. Extend F₀ by zero to H and then
restrict along (4). Section 3 proves that GF₀|L is controlled by A/J.
Its image contains every module of T because G S(M)≅M for M∈T.
This proves the asserted existence for every radical-square-zero A.

For the annihilator assertion let φ:A→H₀ be (4) followed by projection
to the selected connected component. The second module S'_2 of T'
is faithful over H₀, so

```text
ann_A(S_2) = ker φ.
```

Every module of T is obtained by restricting an H₀-module, hence is
annihilated by ker φ. Conversely, the common annihilator of T is
contained in ann_A(S_2). Equality follows.

## 6. Sources and scope

- Auslander, Reiten and Smalø, *Representation Theory of Artin
  Algebras*, Chapter X, Proposition 2.5, printed p. 350, and
  Proposition 2.7 with its proof, printed p. 351. Original:
  `[local literature archive: an/auslander-reiten-smalo/representation-theory-of-Artin-algebras.pdf]`.
  Reused derivative:
  `references/derived/text/auslander-reiten-smalo-stable-equivalence-x-continued.ocr.txt`.
  PDF pages 360–361 were rendered and visually checked in this turn.
  The hypothesis excluding a simple starting term in Proposition 2.5
  is essential and was verified above for T.
- Barot, Kussin and Lenzing, *Extremal properties for concealed-canonical
  algebras*, [arXiv:1208.3761v2](https://arxiv.org/abs/1208.3761v2),
  `references/items/arxiv/1208.3761v2/source/arxiv-source.tex`, line 269
  and lines 1478–1482: inclusion of tame concealed algebras and their
  realization by tilting bundles on domestic weighted projective
  lines. Lines 1585–1604 give Hübner's explicit hereditary tilting
  bundles, including bipartite orientations. The controlled embedding
  and faithfulness at quasi-length two are supplied by the earlier
  agent proof linked in section 5, not claimed as results of this source.

The passage from H to A here is an explicit exact restriction functor
with a proved morphism decomposition. It does not assume that an
arbitrary stable equivalence transports controlled embeddings.
For a general radical embedding, a chosen A-tube need not lift to a
B-tube. The separated-quiver results establish that step for J²=0;
they have not established it for arbitrary tame algebras. Likewise,
condition (1) must be proved before using the general transfer theorem.
These are genuine remaining conditions, not conclusions of the theorem.

## Canonical implications

All radical-square-zero homogeneous tubes are now positive cases of
Problem 12 and are excluded from the delayed-annihilator search after
quasi-length two. The transfer theorem supplies a further construction
when a tube is already realized over an algebra whose vertices are
being identified and the semisimple factorization condition holds.
The universal tame-algebra target is unchanged and unresolved.
No module computation or new data file is used.
