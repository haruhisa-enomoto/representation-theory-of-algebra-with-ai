# The number of maps needed along a morphism

Date: 2026-12-24T01:22:49+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use the [counting theorem](2026-12-24-002031-counting-approximations-in-a-verdier-quotient.md), with finite left modules,
thick W containing projectives and injectives, Y=W^{⊥₁} in arbitrary
modules, and q:Dᵇ(A-mod)→T the quotient by thick(W).
Again (X,Y) means maps modulo injectives.

For f:M→N of finite modules let b(f) be the least number of maps
W_i→N from W such that every composite W→M→N ending in f factors
through a finite sum from this family. The W_i→N may be arbitrary.
Write E_M,E_N for the reduced approximations of the counting theorem.
There is a fully faithful realization

    T → Y / [injectives],         qM ↦ E_M.

For an arrow φ:qM→qN put λ(φ) equal to the least k-dimension of
a submodule C⊆E_N with the following property for every finite X.

    im[ (X,E_M) → (X,E_N) ] ⊆ im[ (X,C) → (X,E_N) ].                  (1)

The map on the left is induced by the realization of φ. This is a
local condition on the rank of a representative. Different finite
pieces are allowed different lifts and different corrections through
injectives.

**Theorem.** We have

    max(ℵ₀,b(f)) = max(ℵ₀,λ(qf)).

Also b(f) is finite iff λ(qf) is finite. These finite cases are
equivalent to the existence of a single representative E_M→E_N
of qf modulo injectives with finite-dimensional image. In particular
having a finite family along f is precisely a finite-rank condition
after the realization.

For identity maps this gives the finite/infinite alternative and the
infinite cardinals of the counting theorem. For general maps the
condition of finiteness gives an ideal of T. Passing to the opposite
algebra, this describes exactly the arrows giving zero image functors
in the [second abelian quotient](2026-12-24-012150-one-module-tests-every-failure-of-approximation.md) there.
After dividing T by this ideal, the realization is still fully faithful
if we divide the target also by maps factoring through finite modules
in the ambient module category.

## 1. The realization

The special inclusion e_M:M→B_M into Y has W-filtered cokernel.
For all Y' in Y the restriction

    (B_M,Y') → (M,Y')

is an isomorphism, as proved in Section 3 of the counting theorem.
Here B_M is E_M plus injectives. Thus (E_M,E_N) identifies with
(M,E_N) and hence with Hom_T(qM,qN). These identifications respect
composition. Indeed any map B_N→B_L extends to a chain map of the
complete injective resolutions used there. Extend by injectivity to
the right and use the lifting of maps from injectives to the left.
Composing with this chain map induces a transformation on T whose
effect at the class of e_N is the indicated composite. Yoneda
identifies it with postcomposition in T. This also proves independence
of the choices.

## 2. From a sufficient family to a small submodule

For a family a_i:W_i→N as above take embeddings W_i→I_i into finite
injectives. Form the pushout

    N' = N ⊔_{⊕ W_i} (⊕ I_i).

It contains N and has quotient a sum of members of W. The inclusion
e_N extends to N'→B_N since B_N is in Y. Take C to be the image in
E_N. Its dimension is finite for a finite family and at most the
cardinality of an infinite family.

For each X→B_M with X finite the image lies in a finite extension
M' of M with L=M'/M in W. There is a map M'→N' extending f.
Indeed lift a finite projective cover P_L→L into M'. The induced
map ΩL→M followed by f factors through a finite sum of the a_i.
The corresponding map ΩL→⊕ I_i extends over P_L. Now use the
pushout describing M'. The composite M'→N'→B_N agrees on M with
any realization B_M→B_N extending e_N f. The difference on M'
factors through L and hence through an injective. This proves (1).

## 3. Extracting the maps from local rank

Conversely take C as in (1) and let b_M:M→E_M and b_N:N→E_N
denote the projected special inclusions. Fix a representative
u:E_M→E_N. There is a map g₀:M→C representing b_N f modulo
injectives since u b_M does so. Enlarge C to a submodule C' of
E_N as follows. In the space of maps M→C whose composite to E_N
factors through an injective take a k-basis. Adjoin to C the images
of the finite injectives in one such factorization per basis vector.
The resulting dimension stays finite if C is finite, and otherwise
is at most dim C. Any two representatives into C of b_N f now
differ by a map through injectives already in C'.

Given w:W→M from W, extend b_M w to I_W→E_M on a finite injective
hull. Take X⊆E_M containing the images of I_W and M, with X finite.
By (1) the map u on X is represented modulo injectives by X→C.
Its composite with b_M gives another representative of b_N f.
Thus g₀ w factors through an injective into C', by the choice of C'.

Take a family of maps I_i→C' from finite injectives generating
all such maps. Bases on the finite list of indecomposable injectives
suffice. For each finite subfamily form the pullback

    X_F = M ×_{C'} (⊕_{i∈F} I_i).

The composite X_F→M→N is killed by q since its composite with b_N
factors through injectives. By the ordinary kernel assertion of the
counting theorem it factors through a map W_F→N from W. Every w as
above lifts to some X_F, so the maps W_F→N suffice. This proves all
the cardinal claims.

## 4. Finite local rank is finite rank

For φ=qf with finite λ, Section 3 supplies a finite family for f.
Thus N' of Section 2 is finite. The extension problem
B_M→N' with prescribed restriction M→N→N' is finitely solvable on
each finite subset of B_M by Section 2. It is a system of scalar
linear equations, since a vector in N' needs only finitely many
coordinates. Finite solvability implies solvability by extending the
functional prescribed on the span of the rows of the system.
Thus we obtain a single A-linear extension.
Composing B_M→N'→B_N and
restricting and projecting on the reduced summands gives a map of
finite rank representing qf by Section 1. Conversely such a
representative plainly gives a finite C in (1).

For arbitrary φ write it as qf followed by the inverse of an
isomorphism induced by a module map, by the counting theorem.
Property (1) with finite C is preserved by such postcomposition in
either direction by taking the image of C under a representative.
Thus the ideal description applies on all of T. We do not assert
global lifting through a submodule of dimension λ when it is infinite.
