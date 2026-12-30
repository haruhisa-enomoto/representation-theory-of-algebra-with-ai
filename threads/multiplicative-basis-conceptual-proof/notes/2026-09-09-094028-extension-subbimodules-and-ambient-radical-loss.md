Date: 2026-09-09T09:40:28+09:00
Agent: Codex

# Extension subbimodules and failure of passage to the whole Ext top

Status: proved/agent; independently audited with notation corrections incorporated. Every module is finite-dimensional. Work over an algebraically
closed field k of arbitrary characteristic, with right modules and path-order
multiplication. The only prior theorem needed is the elementary block extension
construction in [the elementary block extension proof](2026-09-09-091934-extension-embeddings-with-nonscalar-endpoints.md).

## 1. Refinement

Let U,V be nonzero indecomposable right A-modules with Hom_A(U,V)=0. Put
R=End_A(U), S=End_A(V), E=Ext_A^1(V,U), and Lambda=R tensor S^op. Let
E0 be any Lambda-submodule of E. If E0/((rad R)E0+E0(rad S)) has dimension
at least r, choose e_1,...,e_r in E0 independent in this quotient. Then
the same block construction gives an exact faithful representation embedding
rep K_r -> mod A, of length dim(X)length(V)+dim(Y)length(U), with the same
fullness characterization and affine Jordan families for r>=2.

The proof change is confined to the compatibility equation. For a map between
the constructed middle terms, Hom(U,V)=0 ensures preservation of the designated
submodule. Its induced endpoint maps p,s satisfy p_*xi=s^*xi'. Since both
extension classes lie in E0 and E0 is stable under R and S, this equality
is an equality inside E0 tensor Hom(X,Y'). Reduce it modulo
(rad R)E0+E0(rad S), rather than modulo the radical of the whole E.
Independence gives the same scalar Kronecker morphism. The endomorphism-ring
surjection with nilpotent kernel, isomorphism reflection, exactness, and
fullness proofs are unchanged. Thus all asserted conclusions follow directly.

In particular E0 may be (rad Lambda)^j E for j>=0. If E is not uniserial as
a Lambda-module, at least one of its radical layers has dimension >=2.
Indeed, if every nonzero layer has dimension one, any nonzero submodule N is one of
the radical powers: choose j with N subset rad^j E but N not subset rad^(j+1) E.
Then N+rad^(j+1) E=rad^j E, and Nakayama applied to rad^j E/N gives equality
N=rad^j E. The zero submodule is also a radical power by nilpotence. Hence the submodule lattice is a chain. The contrapositive and
the refined criterion show that any such nonuniserial E gives a Kronecker
representation embedding, without requiring the top of E itself to have
dimension two.

The condition transports under an exact fully faithful k-linear functor
G between finite-dimensional module categories. Such a functor identifies
the endpoint endomorphism rings and Hom spaces. It induces an injective map
on Ext^1: an equivalence between the image extension sequences lifts by
fullness, and faithfulness checks its endpoint identities and inverse.
This injection respects pushouts and pullbacks, hence both endpoint actions.
The image of E0 is consequently a stable subbimodule with the same quotient
by its own radical actions. This proves transport of the refined condition,
without assuming the functor's image is extension-closed. The [independent counterexample audit](2026-09-09-094922-independent-audit-of-the-whole-ext-counterexample.md) also checks this corollary.

This strengthens the sufficient condition. It does not prove universal
detection for either formulation and does not refute the original assertion
that some possibly different pair has a two-dimensional whole-Ext top.

## 2. A concrete strict distinction

Let C have vertices 1,2, loops a at 1 and c at 2, and b:1->2, with relations
a^2=c^2=0. Its corner dimensions are 2,2,4,0, so dim C=8. Let
D=C/(abc), of dimension 7. Put R_c=k[c]/(c^2) and R_a=k[a]/(a^2).
Let U be supported at vertex 2 with module R_c, and V supported at vertex 1
with module R_a. These are both indecomposable, with mutually zero Homs,
and have endpoint endomorphism rings R_c and R_a over both algebras.

For C the projective cover P_1 -> V has kernel at vertex 2 equal to
b R_c direct_sum ab R_c. Hom_C(P_1,U)=U_1=0. Therefore

E_C=Ext_C^1(V,U)=Hom_(R_c)(b R_c direct_sum ab R_c,R_c).

Write f_0(b)=1, f_0(ab)=0, f_1(b)=0, f_1(ab)=1. The left endpoint action is
multiplication by c on the values. Multiplication by a on V lifts to left
multiplication by a on P_1, sending b to ab and ab to zero. Thus

f_1 a=f_0,   f_0 a=0.

Consequently E_C is the regular module over
Lambda=k[c,a]/(c^2,a^2), with cyclic generator f_1. Its radical is

E0=span(f_0,c f_0,c f_1),

and rad Lambda E0=span(c f_0). The top of E_C is one-dimensional, while the
top of its submodule E0 is two-dimensional, with classes f_0 and c f_1.
The refined criterion therefore gives an exact faithful representation
embedding rep K_2 -> mod C and affine families of length 4n. The original
whole-Ext condition fails for precisely these endpoints.

For D the same projective-cover kernel is b R_c direct_sum k ab, because
(ab)c=0. Thus E_D consists of f_0,c f_0 and g_1, where g_1(ab)=c and g_1(b)=0.
Its actions satisfy g_1 a=c f_0, c g_1=0, f_0 a=0. Its radical is the single
line k c f_0. Hence E_D has a two-dimensional top, and the original criterion
applies to D with these endpoints.

Inflation mod D -> mod C is exact and fully faithful. On Ext, its injection
identifies E_D with E0=rad Lambda E_C, by g_1 -> c f_1. To see this without
an abstract change-of-rings assertion, use the quotient map P_1^C -> P_1^D:
its map on the kernels is b R_c direct_sum ab R_c -> b R_c direct_sum k ab.
Precomposing the displayed Hom representatives gives exactly the indicated
injection. Equivalently a C-extension has middle term annihilated by abc
exactly when its representative sends abc to zero, namely when the value
on ab belongs to k c.

This explicitly proves that independent classes in the whole-Ext top over a
quotient can become elements of the radical of the whole Ext space over the
original algebra, even though the endpoint endomorphism rings and Homs do
not change and the representation embedding inflates correctly.

No minimality or distributivity assertion is made for C or D; both have a
nonuniserial bridge bimodule. The calculation is a strict comparison of two
sufficient hypotheses, not a counterexample to the universal distributive
minimal-infinite detection proposal.

## 3. The same issue inside a distributive algebra

Let A have vertices 1,2,3, loops alpha at 1 and gamma at 3, arrows
beta:1->2 and delta:3->2, and only relations alpha^2=gamma^2=0.
Its dimension is 9. Every primitive corner is uniserial under the two
endpoint actions, so its two-sided ideal lattice is distributive.

The full subcategory of mod A where beta is invertible is equivalent to
mod C: the source vertex of C corresponds to 3, its target to the identified
spaces at 1 and 2, a to gamma, c to alpha, and b to the map x |-> beta^(-1)(delta(x)), written delta beta^(-1) in path order.
Equivalently assign a C-module with b:X->Y to the A-module with spaces
(Y,Y,X), beta=id_Y and delta=b. This functor is exact and fully faithful.
The subcategory is extension-closed, since an extension of invertible arrow
maps is invertible. It follows directly from equivalence of extension
sequences that Ext_C is identified with Ext_A on its objects, naturally in
both endpoints.

The images of U,V are respectively U_A=(R_c,R_c,0), with beta=id, and
V_A=(0,0,R_a). They have lengths four and two. The Hom spaces and endpoint
endomorphism rings are as above, and E_A=E_C is the four-dimensional regular
Lambda-module. Its whole top has dimension one, but its radical has a
two-dimensional top. Thus the refined construction gives rep K_2 -> mod A
and affine families of length 6n. In particular A is representation-infinite.

This calculation uses the displayed algebra and functor only. It does not
import minimality from a barbell classification, does not assert that other
pairs fail the original criterion, and does not settle universal detection.

The [independent proof audit](2026-09-09-094028-independent-audit-of-extension-subbimodules.md) checks the refinement, the strict distinction between the two Ext hypotheses, and the distributive example. It supplied the right-module notation corrections now incorporated.
