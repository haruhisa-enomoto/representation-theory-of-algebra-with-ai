# Left Hom relations with a finite family of relative projectives

Date: 2026-12-23T05:02:29+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let (C,V) be a complete hereditary pair in finite left modules over
an Artin algebra A, with basic core T. Write p=s(A), i=|T| and
b=(p−i)/2. Use a(X,Y) for base-ring length of Hom. Fix H in C
with A in add H and use the following notation.

* The sequence K_M → H_M → M is the kernel sequence of a minimal
  right add H-approximation. In particular it is short exact. Write
  K(C) for the class of these kernels on C, with additive closure.
* W(M,N) is the subgroup of Ext¹(M,N) of extensions split on every
  pullback from H. Call such sequences proper.
* U consists of the modules X such that all maps X→C factor through
  add H, where the target ranges over C.
* Q consists of the modules X with W(X,C)=0 for every target in C.
* Sub H denotes the submodules of finite sums of H. Let D be any
  torsion class containing K(C).

Use the following meaning of persistence on a class. Prescribe any
finite list of ambient tests and any finite exclusions of indecomposables.
Every sufficiently large finite set B of allowed indecomposables in
the class, ordered by inclusion, has at least b independent rational
rows on B for which

    u(N) = Σ_{X∈B} c_X a(X,N) = 0

on B, on the tests and on all of C. Isomorphic vertices are counted once.

## Statement

Assume b>0. There is persistence on each of the following classes.

1. Q and add(H ∪ K(Q)).
2. U and U ∩ Sub H, in either case also after intersection with D.

The class add(H ∪ K(Q)) consists precisely of the objects K of
U ∩ Sub H for which every nonzero class of Ext¹(H,K) has nonzero
pushout along some map K→H. For H=A this last test is vacuous,
recovering the [first perpendicular and syzygy theorem](2026-12-23-022100-left-relations-from-the-first-perpendicular.md).
For general H we make no assertion that this pushout test can be
combined with the torsion restriction.

If A is finite as a set, one can also find lists and rows with the
same vanishing, exclusions and number of independent rows as follows.

* In Q, every nonzero class of Ext¹(X,S) for a list member X and
  simple S survives pullback along some map from C.
* In U, the same detection holds with pullbacks from K(C). In U∩D
  one can require this for all simples S belonging to D.

These are existence assertions for lists. In the first case, for
a special C-precover C_X→X the map from its kernel to C_X is
injective on tops. Indeed every map from C to X lifts to C_X, so
the pullback Ext¹(X,S)→Ext¹(C_X,S) is injective. Equivalently all
maps from the kernel to S extend, for all simples S.

## Cost of the tests on C

Let r=(p+i)/2 and m be the number of indecomposables in add H.
Then the rational rank of the exact Grothendieck group of C for
proper conflations is r+m−p. In fact the map from this group to
the ordinary exact group of C has a free kernel of rank m−p.

Here are details of the bound. For an ordinary conflation
ξ=(L→M→N) in C take the defect

    D_ξ = coker(Hom(H,M) → Hom(H,N))

as a finite right End(H)-module. It vanishes at the projective
summands of H. A nonzero defect has a simple submodule, generated
by the class of a map f:H_j→N from an indecomposable summand
after taking the corresponding component. Pull back ξ along f.
The defect of this pullback is the indicated simple. The map
M⊕H_j→N combining the original epimorphism with −f has that
pullback middle term as kernel and has defect the quotient of
D_ξ by the simple. The two Euler relations sum to the original
one. All terms belong to C by extension closure.

Relations with simple defect obtained at the same H_j agree modulo
proper relations. For two such epimorphisms M₁,M₂→H_j the images
on Hom(H,−) are both the radical of Hom(H,H_j), the unique maximal
submodule. Thus the two projections of their fiber product give
proper sequences with respective kernels the kernels of the other
epimorphism. Subtract their relations. This proves the agreement.
Induction on defect length now shows that going from proper to
ordinary conflations imposes at most m−p more relations. The
[ordinary rank](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md)
is r, proving the bound.

For the reverse bound, for each nonprojective H_j take the sum of
a projective cover of H_j and maps H→H_j generating the radical
of Hom(H,H_j). This is an epimorphism with kernel in C. Its defect
is the simple at H_j since the projective cover is radical. The
lengths a(H_k,−) descend to the proper group. On these relations
they give a diagonal matrix with nonzero diagonal, the lengths of
the residue division rings. Thus the m−p relations are independent
and generate the kernel integrally.

For X∈U the functor Hom(X,−) is exact on proper conflations of C
by the factorization property. On any finite list in U containing
the m types of add H, the equations u(C)=0 therefore cost at most
r+m−p dimensions and already include m tests on the list.
The remaining tests on the list leave at least p−r=b dimensions.

## The two approximations

We have add H ⊆ Q ⊆ U. For the second inclusion pull back a proper
sequence K_N→H_N→N for N∈C along a map X→N with X∈Q. The kernel is
in C since C is resolving.

For a minimal left C-approximation g:L→C₀ the map
Ext¹(C₀,C')→Ext¹(L,C') is injective for C'∈C. In fact, a lift of g
to the middle of the extension factors through g by extension closure.
The resulting endomorphism of C₀ is invertible by minimality, giving
a section. The approximations exist by
[functorial finiteness](../CLAIMS.md).

For a module M, push out K_M→H_M→M along a minimal left
C-approximation K_M→C₀. This gives

    0 → C₀ → Q_M → M → 0,           Q_M∈Q.                     (1)

It is proper by construction. For a proper extension of Q_M by
C'∈C its restriction to C₀ vanishes. Indeed it vanishes on K_M
by lifting from H_M and we have the injectivity just proved.
Hence it pulls back from an extension of M by C'. The latter
splits on H_M, so is a pushout from K_M. The map K_M→C' factors
through C₀, making the pullback to Q_M split as claimed. Every
map to M from Q lifts in (1) by the definition of Q.

Alternatively take a minimal left C-approximation g:M→C¹ and form
the pullback U_M of H_(C¹)→C¹ along g. We have

    0 → K_(C¹) → U_M → M → 0,       U_M∈U.                     (2)

Indeed every map from U_M to C'∈C extends over M⊕H_(C¹), by the
injectivity above applied to g. The M-component factors through g,
so on U_M it factors through H_(C¹). All maps to M from U lift by
their factorization property applied after g. If M∈Sub H, also
U_M∈Sub H. If M∈D, also U_M∈D.

Thus for the Q lists and the U lists respectively, u(M) is given
by u(Q_M) or u(U_M) once u(C)=0. This enforces arbitrary finite
tests by fixed additions to the starting list. This works also
in U∩Sub H. For any test M, embed M in an injective I, take a
right add H-approximation H_I→I, and let N be the inverse image
of M with L the kernel of N→M. Every map from a member of Sub H
to M lifts to N by first extending to a sum of H with values in I.
Hence u(M)=u(N)−u(L) on Sub H, and both N,L belong to Sub H.
Now apply (2) to both.

The [finite tests excluding a coefficient](2026-12-16-065356-extensions-and-support-of-hom-relations.md)
allow the excluded vertices to be dropped after imposing the tests.
This proves persistence on Q, U and U∩Sub H.

## Transfer to kernels

For X in Q, the inclusion K_X→H_X is a left C-approximation by the
description of W as pushouts from K_X. Thus K_X belongs to U∩Sub H,
and properness makes Ext¹(H,K_X)→Ext¹(H,H_X) injective, giving the
pushout test. Conversely the minimal left add H-approximation K→H'
of an object passing the conditions in the statement is monic and
is a left C-approximation. In its cokernel sequence the pushout test
implies properness, since all maps K→H extend. Every proper extension
of the cokernel by C'∈C comes by pushout from K and hence splits.
The cokernel belongs to Q. Off add H these operations give inverse
bijections on indecomposables. A redundant summand in either
approximation splits off the opposite end, and an add H summand
at either end splits off the middle by the approximation properties.

For X,Y in Q count maps H_X→H_Y carrying K_X into K_Y by the
restriction to kernels and the induced map on quotients. Both
comparisons are onto by the approximation properties. This gives

    a(K_X,K_Y) = a(X,Y) + a(H_X,K_Y) − a(X,H_Y).

For any fixed N, one also has

    a(K_X,N) = a(H_X,N) − a(X,N) + length W(X,N).

The [fixed-test identities for add H](2026-12-23-011429-torsion-and-extension-detection-on-hom-relations.md#passing-to-r)
express the multiplicities in H_X and the last length for fixed N
as combinations of a(X,N') with fixed N'. They use only right
approximation and the definition of W. Cancel the H_X in the split
group using these tests. The last length vanishes identically on
C-targets since X∈Q. The two formulas transfer the rows, all required
tests and persistence under enlargement, using the inverse bijection
and assigning zero coefficients to any added summands of H.

## Torsion restriction

Let t be the torsion radical for D and F(M)=M/tM. Then (2) gives
F(U_M)≅F(M), since K_(C¹) belongs to D and the preimage of tM
belongs to D by extension closure. The
[submodule elimination](2026-12-23-022100-left-relations-from-the-first-perpendicular.md#restriction-to-the-torsion-class)
now applies on U and on U∩Sub H. More explicitly, in the active
list take the quotient of F(X) by the images of the incoming
radical maps on F and then by its torsion radical, obtaining I_X.
If anything is active some I_X is nonzero by the radical filtration
of the sum. For such X take L=ker(X→I_X) and add the summands of
U_L. Here L stays in Sub H in the restricted case. The maps from
the active list used to form I_X lift to U_L. Their F-images generate

    F(U_L) ≅ F(L) = ker(F(X)→I_X)

up to a quotient in D, exactly as required in the cited elimination.
Thus the strict decrease, no return of removed vertices and vanishing
of their coefficients apply verbatim. In particular the comparison
u(L)=u(U_L) uses (2). This proves the two assertions with D.

## Simple extensions over finite rings

Use one of the three classes Q, U or U∩D. By persistence fix a
starting list, including every excluded object among the prescribed
tests. In the third case restrict M below to D. Write
P(M)→M for (1) in the first case and (2) otherwise. For sufficiently
large n take the summands of P(M) on all M with top of length at
most n. There are only finitely many such modules since A is finite.
For each X in the class the map P(X)→X splits by its lifting
property, so these lists eventually contain the starting list.
Drop the fixed exclusions, chosen also to include add H if desired.
For any row on the list we still have u(M)=u(P(M))=0 on all these M.

Fix a permitted simple S and consider classes in Ext¹(X,S) killed by
pullback from C in the first case, from K(C) otherwise. If this
contravariant subfunctor is nonzero somewhere on the row support,
there is a nonzero class ξ at a support member X killed by all
radical maps from the support, by nilpotence of the radical of the
endomorphism ring of its sum. Extend ξ by zero to P(M)=X⊕X' for
an M on the bounded list. It vanishes on the kernel of P(M)→M.
Hence it descends to a nonsplit extension of M by S with middle
M'. The simple kernel lies in the radical of M', so M' still has
the same top bound. In the third case it stays in D by extension
closure. For the pullback E to P(M) we get u(E)=u(M')=0 since
E→M' has kernel in C and all maps from the class lift along it
by the pullback property. But counting Hom into the extension gives

    u(E)=u(S)+u(P(M))−c_X length(End(X)/rad End(X)).

Here u(S)=0 by the list and the last term is nonzero. This is
the desired contradiction, as in the
[bounded-top argument](2026-12-20-055029-simple-extension-detection-on-quotients.md).
Discard vertices unused by the entire space of rows.

## Canonical implications

The smaller-core obstruction permits any finite family of projectives
for the proper exact structure on C. The loss in the rank bound is
covered by the extra summands on the starting list. Neither these
restrictions nor the simple tests give the count equality.
