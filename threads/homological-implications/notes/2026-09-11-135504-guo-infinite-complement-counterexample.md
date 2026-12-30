# Infinitely many complements in a 2-rigid generalized cluster category

Date: 2026-09-11T13:55:04+09:00
Agent: /root
Status: proved/agent

Over C, the completed 4-Calabi–Yau completion of the nine-dimensional
algebra A=CQ/(ab), where Q is the oriented triangle

    1 --a--> 2 --b--> 3 --c--> 1,

is 2-rigid in Lingyan Guo's sense. Its generalized cluster category has
a liftable almost complete 2-cluster-tilting object with infinitely many
pairwise nonisomorphic indecomposable complements. This refutes Guo's
Conjecture 7.10, which predicts exactly three for this value of m.

The target is *Almost complete cluster tilting objects in generalized
higher cluster categories*, arXiv:1201.1822v1, `source/arxiv-source.tex`,
lines 2211–2217. It is a formally labelled conjecture newly selected
from literature adjoining the existing Calabi–Yau/silting branch.
It was not an entry in the pre-existing homological-implications list:
the source had been downloaded earlier, but its first durable target
record is this result. This is a separate assertion from universal
silting liftability.

The proof below has a short four-complement contradiction before the
stronger infinite-family calculation. Both arguments are symbolic.
The accompanying rational Rust QPA certificate checks the finite algebra,
the modules and the terminal resolutions.

## Conventions and statement

Modules are right modules and paths multiply in traversal order: ab
first traverses a and then b. Degrees are cohomological, with
X[j]^i=X^(i+j). Write Pi=e_i A and Si=top Pi. For a dg algebra B,
`per B` denotes its perfect derived category, `pvd B` the objects with
finite-dimensional total cohomology, and C_B=per B/pvd B.

Guo calls an object m-cluster-tilting when its defining orthogonality
uses degrees 1 through m. Iyama–Yang and Hanihara–Iyama call the same
object (m+1)-cluster-tilting. Here m=2, the cluster category is 3-CY,
and its dg algebra is 4-CY. We use Guo's terminology for the conjecture
and say explicitly "3-cluster-tilting in the Iyama–Yang convention"
when applying reduction.

Let Π be the completed undeformed 4-CY completion of A, let
T=S3⊕P2⊕P3, and let Z=T⊗_A^L Π, with summands Z1,Z2,Z3 in that
order. Let π:per Π→C_Π be the projection. The almost complete object is

    Y=π(Z1⊕Z2).

It is liftable because Z is silting. An infinite family of complements
is obtained by successive silting mutations of Z at its third
summand, keeping Z1⊕Z2 fixed.

## The finite algebra and its tilting module

A has basis e1,e2,e3,a,b,c,bc,ca,bca, and

    P1=(e1,a),  P2=(e2,b,bc,bca),  P3=(e3,c,ca).

The radical of P1 is S2, the radical of P2 is a copy of P3, and the
radical of P3 is a copy of P1. Consequently the simple projective
dimensions are (2,1,1), and gldim A=2.

The injection P1→P3 given by c has cokernel S3. It is a minimal left
add(P2⊕P3)-approximation: Hom(P1,P3) is spanned by c,
Hom(P1,P2) by bc, and the latter map factors through P3→P2 given by b.
Also End(P3)=C. Thus T is the left silting mutation of A at P1.
It is a classical tilting module of projective dimension one: its
positive self-Ext groups vanish, and the short exact sequence
0→P1→P3→S3→0 recovers the omitted projective from T.

Set M=P3/soc(P3). It has dimension vector (1,0,1), with c acting by
the identity and a,b by zero. Its minimal projective resolution is

    0 → P3 --b--> P2 --ca--> P3 → M → 0.                 (1)

Applying Hom_A(−,M) gives

    End_A(M)=C,  Ext_A^1(M,M)=0,  Ext_A^2(M,M)=C,        (2)

with all other positive groups zero. Moreover

    RHom_A(T,M) is concentrated in degree zero,
    with dimension vector (0,0,1).                      (3)

For the only nonprojective summand S3 of T, applying Hom_A(−,M)
to 0→P1→P3→S3→0 gives an isomorphism
Hom(P3,M)→Hom(P1,M); hence both Hom(S3,M) and Ext^1(S3,M) vanish.
The two projective summands give (3) directly.

## Hochschild homology and cohomology of A

The standard monomial bimodule resolution has terms indexed by vertices,
arrows, and the relation ab, and stops after degree two. The relation
has no overlap with itself, so there are no higher relation terms.
In cohomology its degree-two cochain space is e1 A e3=0. Therefore

    HH^j(A)=0 for every j≥2.                             (4)

After taking the trace, the chain spaces in degrees 0,1,2 have bases

    C0: e1,e2,e3,bca;
    C1: a⊗bc, b⊗ca;
    C2: (ab)⊗c.

Up to a consistent choice of signs the differentials are

    (ab)⊗c ↦ a⊗bc+b⊗ca,
    a⊗bc ↦ −bca,    b⊗ca ↦ bca.

It follows that

    HH_0(A)=C^3,       HH_j(A)=0 for j>0.                (5)

The rational QPA check independently constructs the diagonal A-bimodule,
certifies its projective dimension two, and computes cohomology dimensions
(2,1,0,0) and homology dimensions (3,0,0,0) in degrees 0 through 3.
The terminal resolution, rather than a sampled vanishing range, certifies
the higher vanishing.

## The good completed model and 2-rigidity

First work with the ordinary undeformed completion Π_ord=T_A(Θ), where
Θ is a finite projective bimodule model of A^![3] and
A^!=RHom_(A^e)(A,A^e). The length-two bimodule resolution permits Θ in
degrees −3 through −1. Thus Π_ord is connective and degreewise finite,
and H^0(Π_ord)=A. Tensor length r occurs only in degrees ≤−r.

An explicit good quiver model is obtained from the quasifree dg
resolution of A with a,b,c in degree zero and ρ:1→3 in degree −1,
where dρ=ab. Again, the absence of overlaps makes this a resolution.
Adjoin opposite arrows of degrees −2−|arrow| and a loop of degree −3
at each vertex. Keller's formula gives the cubic potential −ρ*ab,
up to the equivalent sign convention for dual arrows. This is the
undeformed completion: this potential records the original differential,
and no deformation parameter is used.

Keller, arXiv:0908.3499v5, `source/arxiv-source.tex`, lines 2558–2596,
Proposition `CY-completion-htfp`, supplies this formula for a quasifree
dg algebra with nonzero differential. His Morita invariance at
lines 1685–1695 identifies its ordinary model with Π_ord. The base
quiver has degrees in [−1,0], and its potential has degree −1 and
length three. These are precisely Guo's good conditions V1–V2 for m=2
(Guo, lines 1112–1121). Guo's completed Calabi–Yau statement at
lines 1016–1023 therefore applies.

The following positive weight verifies the passage to completion,
including the degree-zero paths. Give a,b,c weight 1, ρ weight 2,
their opposite arrows weights 2,2,2,1, respectively, and the vertex
loops weight 3. Every differential preserves weight. Each weight
complex is finite-dimensional; the ordinary quiver model is their
direct sum and the arrow-adically completed model Π is their product.
These two filtrations agree topologically since all arrow weights
lie between 1 and 3. Local finiteness of H^i(Π_ord), proved using the
finite-A tensor model, implies that only finitely many weights have
nonzero cohomology in each degree i. Products of complexes of vector
spaces are exact. The ordinary-to-completed map is consequently a
quasi-isomorphism, and H^0Π=A.

This comparison also identifies the perfect and cluster categories.
Finite free dg modules over the completed algebra have the same Hom
complexes in the ordinary and continuous settings: their maps are
finite matrices and are continuous. Finite cones and summands then
identify the perfect categories. Objects with finite-dimensional total
cohomology are generated by the three simple H^0-modules using bounded
truncations; these simples are perfect on both sides. The cluster
quotients therefore agree as well.

We next compute low Hochschild homology. Keller's tensor bimodule
resolution (0908.3499v5, lines 1948–1969) gives a trace triangle that
splits by tensor length. Length zero gives the Hochschild complex of A.
For r≥1, the length-r part is the cone of 1 minus cyclic rotation on

    C_r=Θ^(⊗_A^L r) ⊗_(A^e)^L A.

For r≥2, C_r and C_r[1] have no cohomology above degree −2.
For r=1, perfect bimodule duality gives

    C_1 ≅ RHom_(A^e)(A,A)[3].

By (4), C_1 also has no cohomology above degree −2. Therefore its
cone contributes neither H^0 nor H^−1, regardless of the rotation.
Together with (5), this proves

    HH_0(Π_ord)=C^3,          HH_1(Π_ord)=0.             (6)

The same positive weight justifies the continuous Hochschild calculation
for Π. Use the normalized bar complex relative to C^3. At fixed total
weight its bar length is bounded, since each normalized factor has
positive weight. The ordinary and continuous Hochschild complexes are
respectively the direct sum and product of the same weight complexes.
Taking their cohomology degreewise in (6) gives

    HH_0^cont(Π)=C^3,        HH_1^cont(Π)=0.             (7)

The degree-zero classes are exactly the three vertex idempotents.
Equation (7) is Guo's definition of 2-rigidity (lines 2065–2071).
Thus every hypothesis of the conjecture is satisfied.

## A one-vertex Calabi–Yau reduction

Since H^0Π=A, the approximation P1Π→P3Π is still the same minimal
left approximation. Its cone is S3⊗_A^LΠ. Thus Z=T⊗_A^LΠ is basic
silting. Its image πZ is 3-cluster-tilting in the Iyama–Yang convention,
so Y=π(Z1⊕Z2) is a liftable almost complete object as asserted.

Let Γ=REnd_Π(Z), with ordinary composition, so RHom_Π(Z,−) takes
values in right dg Γ-modules. Replace Γ by its connective truncation.
It is smooth 4-CY and has locally finite cohomology. H^0Γ is a
finite-dimensional basic algebra with three primitive vertices.

For finite A-modules U,V inflated along Π→A, there are natural splittings

    Ext_Π^n(U,V) ≅ Ext_A^n(U,V)
                     ⊕ D Ext_A^(4−n)(V,U).             (8)

This exact formula is Keller's lemma `cy-completion-morphisms-between-restrictions`,
part (b), at lines 1723–1768. One can also read it directly from
U⊗_A^LΘ⊗_A^LΠ→U⊗_A^LΠ→U: applying RHom_Π(−,V) kills the first
map because Θ acts by zero on the inflated modules. Inverse Serre
duality identifies the second summand, with its shift −4.

By (3) and adjunction, S=RHom_Π(Z,M) is the third simple Γ-module.
Equations (2) and (8) give

    dim Ext_Γ^n(S,S) = 1,0,2,0,1 for n=0,1,2,3,4,
    and zero for every other n.                        (9)

In particular, Ext^1 is zero. For a connective dg algebra, degree-one
Ext between heart objects agrees with Ext over H^0, so the third
vertex of H^0Γ has no loop.

Let e=e1+e2 and let R=Γ//e be the derived idempotent quotient.
It is connective, with H^0R=H^0Γ/(e). This is a finite-dimensional
basic one-vertex algebra with no loop, hence

    H^0R=C.                                             (10)

Restriction D(R)→D(Γ) is fully faithful, with image the objects
annihilated by e in the derived sense; it contains S. The unique
simple R-module k therefore retains the entire Ext algebra in (9).
In particular

    Ext_R^2(k,k)=C^2.                                   (11)

Derived localization preserves smoothness and the bimodule 4-CY
isomorphism. Silting reduction identifies per R with the quotient
by thick(eΓ), and supplies local finiteness and the relative CY
structure. Finally,

    C_R ≅ the Calabi–Yau reduction of C_Π by add Y.      (12)

Under (12), 3-cluster-tilting objects correspond bijectively to
3-cluster-tilting objects of C_Π containing Y. These are Iyama–Yang,
arXiv:1408.2678v3, `source/arxiv-source.tex`, lines 346–359 and
1933–1971. The corresponding silting reduction takes mutations at
the remaining summand to shifts of the rank-one silting object R.

## Already four complements contradict the conjecture

The four objects R,R[1],R[2],R[3] in C_R are indecomposable
3-cluster-tilting objects, each with endomorphism ring C.
Rigidity separates pairs with shift difference one or two.
If R[3]≅R, the negative-Hom comparison

    Hom_perR(R[i],R) ≅ Hom_CR(R[i],R),  i≥0,

would imply that H^−iR is C when 3 divides i and zero otherwise.
Lift the presumed isomorphism to a cycle t of degree −3 in R.
Every power of t remains nonzero, since its image in C_R is a
composition of isomorphisms. The algebra map C[t]→R would therefore
be a quasi-isomorphism. Here C[t] is the associative one-generator
graded polynomial algebra, not a graded-commutative algebra.
Its augmentation module has Ext only in degrees 0 and 4, contradicting
(11). This is the periodicity argument of Hanihara–Iyama,
arXiv:2508.12836v2, `source/correspondence.tex`, lines 1936–1972;
it uses only the presumed period at this step.

Thus the four objects are pairwise nonisomorphic. The correspondence
(12) gives at least four distinct indecomposable complements to Y,
contradicting m+1=3. No strengthening below is needed for the refutation.

## In fact the complements form an infinite mutation family

Set E=Ext_R^*(k,k). Its degrees and dimensions are (9).
Its minimal strictly unital A-infinity structure has no higher
multiplications: for ℓ≥3, inputs of positive degrees have total
output degree at least 2ℓ+2−ℓ=ℓ+2>4. An input in degree zero is
a scalar multiple of the unit, so strict unitality handles that case.

The 4-CY trace gives a nondegenerate symmetric pairing on E^2.
Inflation of Ext_A^*(M,M) into Ext_Π^*(M,M) is split by restriction
and preserves multiplication. Its nonzero degree-two class has square
zero. Over C, choose a second isotropic vector dual to this one
(subtract half its square pairing times the first vector). Thus

    E ≅ C[x,y]/(x²,y²,xy−yx),     |x|=|y|=2.            (13)

Koszul double duality for the locally finite connective R identifies
R with the cobar dual of (13). The precise double-dual statement is
Fushimi, arXiv:2409.08842v2, `source/main.tex`, lines 1191–1201;
the locally finite nonpositive setting and its Koszul dual are described
at lines 36–78. The possible opposite-algebra convention does not affect
the following symmetric presentation. Consequently R is quasi-isomorphic to

    C⟨p,q,t⟩,  |p|=|q|=−1, |t|=−3,
    dp=dq=0,   dt=pq+qp.                               (14)

For completeness, the projection of (14) to the graded skew plane
B=C⟨p,q⟩/(pq+qp) is a quasi-isomorphism. Give p,q auxiliary weight 1
and t weight 2. Replace each t by pq, and at each fixed weight filter
words by the number of pairs in which p precedes q in this expansion.
The pq term preserves this filtration and the qp term lowers it;
the leading differential is dt=pq.
For any fixed expanded word in p,q, occurrences of pq cannot overlap.
Choices of replacing any of these disjoint occurrences by t give a
tensor product of elementary two-term complexes. It is contractible
if any pq occurs. The surviving normal words are q^i p^j, with zero
differential. The filtration is finite at each weight, so the same
normal words give the cohomology of (14). Hence

    dim H^−n(R)=n+1 for every n≥0.                      (15)

If R≅R[r] in C_R for any r>0, the negative-Hom comparison would make
the dimensions in (15) periodic, a contradiction. Therefore all shifts
R[i], i∈Z, are pairwise nonisomorphic indecomposable 3-cluster-tilting
objects of C_R. Through (12), they yield infinitely many complements
to Y, all arising from silting mutations with the other two summands fixed.

## Source comparison, verification and limits

The target source was in the local catalog before selection. Its current
arXiv record still provides only v1. Focused searches for the exact
conjecture and its hypotheses found no matching resolution. The
forward-citation check correctly resolved OpenAlex to 1201.1822 and
retrieved its three raw citations. Semantic Scholar instead conflated
the target with Guo's different 1005.3564 paper, despite reporting
success. Its 55-record response is not a coverage certificate for this
conjecture. The returned relevant sources inspected do not provide this
refutation. Publication novelty is unassessed.

The [independent proof audit](2026-09-11-135504-guo-complement-independent-audit.md) checks
the completed model, continuous Hochschild calculation, conventions,
reduction, four-complement contradiction and infinite-family strengthening.
The constructing agent separately read the load-bearing source passages.
This evidence is proved/agent and has not been owner-checked.

The finite certificate and its scope are recorded in
[the computation manifest](../../../results/homological-implications/guo-infinite-complements.md).
Generate and check it from the repository root with

```bash
uv run python experiments/homological-implications/guo_infinite_complements.py --write-certificate
```

Rust QPA 0.1.0, through its Python binding, verifies the fixed algebra
over Q, the exact mutation sequence and approximation, all displayed
finite module invariants and terminal resolutions, and the Hochschild
groups. A changed module matrix is rejected. The dg and infinite-family
conclusions are proved above; they are not outputs of a bounded search.
No GAP computation was used.

The theorem is stated over C. The finite algebra calculation descends
to Q and base-changes to C. No complex geometry is used; characteristic
zero and algebraic closure keep the CY presentation and the middle
pairing in the stated conventions. No assertion about all fields is
needed for this refutation.

## Canonical implications

Guo's Conjecture 7.10 is refuted at m=2. In this example 2-rigidity
does not force the predicted finite complement count: one liftable
almost complete object has infinitely many complements. This completes
the freely pivoting goal set after the universal liftability result.
It does not add a resolution of a classical finite-dimensional
homological conjecture, and creates no new thread or manuscript.
