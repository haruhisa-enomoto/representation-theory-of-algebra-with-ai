# Two-operator framings have indecomposable middle terms

Date: 2026-09-10T08:41:50+09:00
Agent: /root

Status: proved/agent over every field. This controls another infinite
family for the 28-dimensional candidate; its global bound and AUS-047
remain unresolved.

Use the algebra A=B[N], right modules, and traversal-order products of
the [construction note](2026-09-10-014446-three-graded-brick-attachment-and-controlled-framings.md).
Let F(W,X,Y) be the module from the
[two-operator construction](2026-09-10-024810-proper-framings-with-unbounded-simple-syzygy-summands.md):
W at each vertex, with

    u=1, w=X, x_(0,2)=1, x_(2,2)=1, x_(1,2)=Y,

and every other arrow zero. Here X,Y are arbitrary row operators;
neither invertibility nor commutation is assumed.

**Theorem.** If M=F(W,X,Y) is nonzero and indecomposable, the almost
split sequence ending at M has an indecomposable middle term. In
particular α_A(M)=1, including every module M_m with unbounded simple
syzygy multiplicity constructed in the preceding note.

## Grading and the old part of the translate

Give every arrow of A degree one. The displayed cubic attachment
relations follow from the quadratics: use u x₂=w x₀ and x₀²=0 for
the final x₀, use x₀x₁=−x₁x₀ and w x₁=0 for the final x₁,
and use x₂²=0 for the final x₂. Thus the path-length grading is
available; no assertion that A is Koszul is needed.

Grade M by putting its o- and c-spaces in degree zero and its a- and
b-spaces in degree one. Write P_v⟨d⟩ for the indecomposable projective
with generator in degree d, and put r=dim W and

    m = dim W/(W(1+X)+WXY).

The explicit syzygy calculation in the preceding note gives the
following minimal graded projective presentation:

    P₁ → P₀ → M → 0,
    P₀ = P_o^r ⊕ P_c^r,
    P₁ = P_a⟨1⟩^(2r) ⊕ P_b⟨1⟩^r ⊕ P_c⟨2⟩^m.

For completeness, its degree-one kernel generators are

    p(v)=n(v)u−z(v)x₀,
    q(v)=z(v)x₁−n(vY)u,
    ρ(v)=n(v)w−z(vX)x₂.

The additional degree-two generators can be chosen among
s(v)=n(v)u x₂, by lifting a basis of W/(W(1+X)+WXY).
Here n and z are the generators in the P_o and P_c copies. This
last choice is important: the extra generators have zero P_c component.

Let ν_A be the graded Nakayama functor, with ν_A P_v⟨d⟩ having
socle S_v in degree d. Restriction to the old vertices gives

    (ν_A P_o)|_B=0,
    (ν_A P_v)|_B=ν_B P_v  for v=a,b,c.

These identities also respect maps. Indeed the old part of
D(Ae_v) is D(Be_v), while D(Ae_o) is the new simple. Hence, if
T=τ_A M=ker(ν_A P₁→ν_A P₀), then

    T|_B = ν_B(ker d̄),

where d̄ is the map of old projectives obtained by projecting the
presentation map onto P_c^r. The use of a kernel on the right is
valid because B is Frobenius, so ν_B is exact. On the degree-one
generators this map is

    p(v) ↦ −z(v)x₀,
    q(v) ↦ z(v)x₁,
    ρ(v) ↦ −z(vX)x₂,

and its P_c⟨2⟩^m summand maps to zero. In particular this old map
does not involve Y, except through the number of free degree-two
summands.

## An elementary exterior-kernel calculation

For the exterior algebra E=Λ_k(x₀,x₁,x₂), the kernel of the map
from free degree-one generators e_i to x_i, for any subset of the
three variables, is generated in degree two. Its generators are

    e_i x_i,   e_i x_j+e_j x_i  (i<j in the selected subset).

To verify completeness, order the selected variables first. Modulo
these relations, each surviving monomial can be written with the
least selected index as its e-index and the other indices in exterior
order. Repeated indices vanish. The images of these normal forms
are exactly the distinct exterior monomials containing a selected
variable. They are linearly independent. The same calculation works
in characteristic two, where the minus signs become plus signs.

All these relations are homogeneous for the additional Z/3 grading
with weights (1,1,2), so the conclusion holds for the corresponding
maps of projectives over B.

Let t=rank X. Independent changes of bases in the target and in the
ρ copies reduce X to diag(1_t,0); adjust the p and q copies by the
same target change to preserve their identity coefficients. The
degree-one part of d̄ becomes the direct sum of:

- t copies of the map with images x₀,x₁,x₂;
- r−t copies of the map with images x₀,x₁;
- r−t zero-map projective summands generated in degree one.

Signs can be absorbed into generator bases. The exterior-kernel
calculation proves that ker d̄ is generated in degrees one and two,
including its already separated P_c⟨2⟩^m summand.

The length-three exterior monomials give a homogeneous Frobenius
functional of degree −3 on B. Pairing a monomial with its exterior
complement verifies nondegeneracy, including the required vertex
idempotents. Consequently ν_B is a degree-preserving twist followed
by a shift of generator degrees by −3. Equivalently, it sends a
projective generated in degree d to an injective generated in degree
d−3, and this description extends to all modules because its graded
bimodule is invertible. It follows that

    T|_B is generated in degrees −2 and −1.

## Vanishing and the middle term

Every F(W′,X′,Y′), with the grading above, is concentrated in
degrees zero and one. Therefore every degree-zero B-map from T|_B
to its old restriction is zero. A degree-zero A-map

    T → F(W′,X′,Y′)

must also be zero at o: its compatibility with u forces its o-map
to vanish since the target u is invertible. Thus

    Hom_gr A(τ_A F(W,X,Y), F(W′,X′,Y′))=0.

This vanishing holds for arbitrary operator pairs. It is a graded
statement; the corresponding ordinary Hom spaces need not vanish.

Now take M indecomposable. The positive Ext-one formula in the
preceding note shows that M is nonprojective. The standard graded
DTr construction gives its almost split sequence

    0 → T → E → M → 0

with degree-zero maps and the grading on T used above.

We use the following elementary fact in the graded category. In a
nonsplit short exact sequence 0→L→E→M→0 with indecomposable
endpoints and Hom(L,M)=0, the middle is indecomposable. Indeed an
idempotent e on E has zero composite L→E→E→M. It therefore
preserves L and induces idempotents on both endpoints. Splitting
these idempotents decomposes the exact sequence. Since the endpoints
are indecomposable, a nontrivial decomposition would place them in
different summands and split the original sequence. This is impossible.

Applying this fact proves graded indecomposability of E. Gordon–Green
then gives both ordinary indecomposability of E and the fact that
the forgotten sequence is almost split. The exact source is Robert
Gordon and Edward L. Green, *Representation theory of graded Artin
algebras*, Journal of Algebra 76 (1982), 138–152,
[DOI 10.1016/0021-8693(82)90241-1](https://doi.org/10.1016/0021-8693(82)90241-1):
the indecomposability statement is recalled on p. 139, first paragraph
after the definition of the forgetful functor, and preservation of
almost split sequences is Theorem 3.5 on p. 147. Both passages were
checked against the source images. Their hypotheses allow the
path-length Z grading used here and impose no restriction on k.
This proves the theorem.

## Canonical implications

The full embedded two-operator family is now controlled, even though
both translates leave that wide subcategory and first syzygies can
have arbitrarily many simple summands. The argument uses the explicit
form of the projected presentation map. It does not bound the
corresponding kernels for all proper framings, and it does not show
that every remaining Auslander–Reiten component meets this family.
The global assertion α(A)≤2 and allocation 43 remain open.
