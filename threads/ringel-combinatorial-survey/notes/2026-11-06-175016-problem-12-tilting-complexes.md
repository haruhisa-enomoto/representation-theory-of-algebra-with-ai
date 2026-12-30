# Ordinary tubes under tilting complexes

Date: 2026-11-06T17:50:16+09:00
Agent: Codex

Status: proved/agent. This extends the construction in the
[tilting-sheaf note](2026-11-06-140553-problem-12-tilting-sheaves.md).
It is not independently audited or owner-checked, and no historical novelty
is asserted. Problem 12 remains unresolved for general tame targets.

## 1. Statement

Let X be a weighted projective line over an algebraically closed field k,
let D=Dᵇ(coh X), and let T be a tilting complex in D. Thus T generates D
as a thick subcategory and Hom_D(T,T[j])=0 for j≠0. Put B=End_D(T),
using right modules and precomposition, and Φ=RHom(T,−).

Suppose Φ(S_x[n]) is concentrated in degree zero for at least one
ordinary point x and one n≥1. Then there is a fully faithful k-linear
exact functor

```text
F: mod K(2) → mod B
```

whose essential image contains Φ(S_y[m]) for every ordinary point y
and every m≥1. These are modules, and for each y they form an entire
homogeneous Auslander–Reiten tube, with quasi-length m. In particular,
F restricted to Ringel's subcategory L has zero control class.

Write T=V⊕Z, where V is the sum of its vector-bundle summands and Z
the sum of its shifted finite-length summands. The hypothesis forces V
to be an unshifted vector bundle. If e is the projection onto Z, then

```text
ann_B Φ(S_y[m]) = BeB                 for every ordinary y and m≥2.
```

The hypothesis is equivalent to requiring all vector-bundle summands of
T to occur in degree zero. Tame representation type is not needed.
The statement concerns ordinary derived tubes which meet the module
heart; it does not classify all module-category homogeneous tubes.

## 2. A missing composition factor for shifted rigid objects

Let H be the standard tube of rank p, realized as finite-dimensional
nilpotent representations of the cyclic quiver with arrows i→i+1,
where indices lie in Z/pZ. Suppose

```text
U = ⊕ Z_i[t_i] ∈ Dᵇ(H),       Hom(U,U[j])=0 for every j>0.
```

Then the union of the simple composition factors of the Z_i omits
at least one simple of H. This assertion allows different shifts and
does not assume that the unshifted direct sum ⊕Z_i is rigid.

It suffices to take indecomposable summands. Each Z_i is rigid, since
Ext¹(Z_i,Z_i)=Hom_D(Z_i[t_i],Z_i[t_i+1])=0. Consequently its length
is less than p: for an indecomposable of length at least p there is
a nonzero map to its Auslander–Reiten translate and hence a self-extension.
For p=1 there are no nonzero summands, and the assertion follows.

For p>1, encode Z_i by its proper cyclic interval of composition factors
[a_i,b_i], with top at a_i and socle at b_i. Assume, for contradiction,
that these intervals cover the cycle. Discard repeated intervals and
intervals contained in another one. At least two remain. Order the
remaining starts cyclically, and lift them to integers so that

```text
a_1 < a_2 < ⋯ < a_r < a_1+p,
b_i = a_i + length(Z_i) − 1.
```

Use periodic notation a_(i+r)=a_i+p and b_(i+r)=b_i+p. Absence of
containment gives b_i<b_(i+1), including the cyclic boundary. Coverage
gives a_(i+1)≤b_i+1; otherwise the vertex immediately after b_i is
uncovered. Thus

```text
a_i+1 ≤ a_(i+1) ≤ b_i+1 ≤ b_(i+1).
```

The translate τZ_i has interval [a_i+1,b_i+1]. There is a nonzero
map Z_(i+1)→τZ_i: it maps the initial segment of Z_(i+1) onto the
suffix of τZ_i starting at a_(i+1), and kills the rest. The displayed
inequalities ensure that this respects the arrows. Serre duality yields
Ext¹(Z_i,Z_(i+1))≠0.

This extension is a nonzero morphism

```text
Z_i[t_i] → Z_(i+1)[t_(i+1)][1+t_i−t_(i+1)].
```

The positive-degree vanishing forces t_(i+1)≥t_i+1. Following the
whole cycle would give t_1≥t_1+r, a contradiction. This proves the
missing-factor assertion. It also applies after τ, which preserves the
vanishing hypothesis.

## 3. The heart condition fixes every bundle shift

Because coh X is hereditary, every indecomposable of D is a sheaf
shift. Its underlying sheaf is either a bundle or a finite-length
sheaf. No ordinary torsion sheaf can be a summand of a tilting complex,
because every such indecomposable has a self-extension.

For a nonzero bundle E and an ordinary torsion sheaf S_x[n],

```text
Hom_X(E,S_x[n]) ≠ 0,       Ext¹_X(E,S_x[n]) = 0.
```

The first space has dimension n·rank(E); the second vanishes by Serre
duality and the absence of maps from torsion to bundles. Thus a summand
E[s] of T contributes nonzero cohomology to Φ(S_x[n]) precisely in
degree s. Finite-length summands of T have exceptional support and
contribute nothing. Concentration in degree zero is therefore equivalent
to every bundle shift being zero, and then it holds for all ordinary
points and all lengths.

The bundle part V is nonzero: finite-length sheaves and their shifts
cannot generate a vector bundle in D. Also Ext¹_X(V,V)=0, by the tilting
condition. The finite-length part has the form Z=⊕ Z_i[t_i].

At each exceptional point apply section 2 to the corresponding summands
of τZ. Choose a missing simple at that point. Exactly as in section 3
of the tilting-sheaf note, a line bundle L can be chosen with these local
characters, independently at the exceptional points. Consequently

```text
Hom_X(Z_i,L(mc)) = Ext¹_X(Z_i,L(mc)) = 0
```

for every i and every integer m. Here c is the common degree of the
weighted-point generators, so twisting by c does not change the local
characters. Equivalently Hom_D(Z,L(mc)[j])=0 for all m,j. This is the
perpendicularity needed for the construction, regardless of the shifts
t_i.

## 4. The exact Kronecker embedding

The bundle argument in section 2 of the tilting-sheaf note applies to
the rigid bundle V*⊗L. Its underlying ordinary bundle is

```text
E = O(s)^u ⊕ O(s+1)^v.
```

Put a=−s and Q_0=L((a−1)c), Q_1=L(ac). These form the same strong
exceptional Kronecker pair as before and give a fully faithful functor
Ψ:Dᵇ(mod K(2))→D. With dim P_n=(n,n+1) and dim I_n=(n+1,n),

```text
Ψ(P_n) = L((a+n−1)c),
Ψ(I_n) = L((a−n−2)c)[1],
Ψ(R_(y,m)) = S_y[m]                 for ordinary y.
```

All summands of Z are right perpendicular to the triangulated image
of Ψ, by section 3. The bundle contribution to ΦΨ(P_n) is computed
by O(n−1)^u⊕O(n)^v, which has zero H¹ for n≥0. The unshifted bundle
in Ψ(I_n) gives O(−n−2)^u⊕O(−n−1)^v, whose H⁰ is zero for n≥0;
the shift [1] therefore puts the remaining cohomology in degree zero.
For regular Kronecker modules Ψ gives finite-length sheaves, so Ext¹
from V vanishes. This includes parameters at weighted points: their
Z contribution vanishes by perpendicularity to the entire image of Ψ.

Thus ΦΨ sends every Kronecker module to a B-module. Its restriction
F is fully faithful and exact, since both derived functors are fully
faithful and the images of short exact sequences are triangles with
all three terms in the module heart. As in the earlier construction,
full faithfulness also forces u,v>0.

The ordinary torsion almost split sequences and all their terms map
to modules. Their images are Auslander–Reiten triangles under the
equivalence Φ and hence give almost split sequences in mod B. They
identify the claimed whole homogeneous tubes, as in section 5 of the
tilting-sheaf note.

## 5. The annihilator with shifted torsion summands

For an indecomposable finite-length sheaf Y and a bundle V, hereditary
vanishing and Hom_X(Y,V)=Ext¹_X(V,Y)=0 imply

```text
Hom_D(V,Y[t]) can be nonzero only for t=0;
Hom_D(Y[t],V) can be nonzero only for t=−1.
```

Therefore every endomorphism of V factoring through Z is zero. The
two maps in such a factorization decompose through the individual
summands Y[t], and for each summand one of the two Hom spaces vanishes.
In particular, the V,V corner of BeB is zero and

```text
B/BeB ≅ End_X(V).
```

For ordinary y, Hom_D(Z,S_y[m])=0, so the action on Φ(S_y[m]) is
the precomposition action of End_X(V) on Hom_X(V,S_y[m]). Section 6
of the tilting-sheaf note proves that this action is faithful when m=2:
the underlying bundle of V has two adjacent splitting degrees, hence
has no nonzero map to its twist by −2y. A map acting trivially on the
length-two neighborhood would factor through precisely that twist.
The inclusions S_y[2]→S_y[m] extend faithfulness to every m≥2.
This proves the stated annihilator formula.

## 6. Dependencies and remaining gap

The weighted-projective-line and derived-category inputs are those
identified in section 7 of the tilting-sheaf note. The new argument is
the missing-factor lemma for shifted objects, the heart criterion, and
the treatment of the factorization ideal through shifted torsion.
No new computational evidence or data output is used.

The theorem does not say that an arbitrary homogeneous tube in mod B
comes from an ordinary torsion tube under Φ. In particular, module
Auslander–Reiten translation cannot simply be identified with derived
Auslander–Reiten translation for every module. Establishing that a
chosen tube has the required derived description remains a separate
task. Nor does tameness of B alone identify a suitable weighted projective
line and tilting complex.

## Canonical implications

Claim 9 now covers ordinary tubes meeting the module heart under an
arbitrary tilting complex, including complexes whose finite-length
summands occur in different degrees. These tubes have full exact
Kronecker embeddings and annihilators detected at quasi-length two.
The tilting-sheaf statement is a special case. Other positive classes
in the catalog are not subsumed, and the general Problem 12 remains open
within this campaign.
