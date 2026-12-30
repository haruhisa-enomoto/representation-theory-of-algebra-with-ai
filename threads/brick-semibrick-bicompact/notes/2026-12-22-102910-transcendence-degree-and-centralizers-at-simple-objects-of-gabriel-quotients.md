# Transcendence degree and centralizers at simple objects of Gabriel quotients

Date: 2026-12-22T10:29:10+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let k be **uncountable and algebraically closed**. Use
[Gabriel steps D⁰=0, 𝒢(α)=𝒢/D^α](2026-12-22-100939-arbitrary-algebras-after-any-countable-number-of-gabriel-steps.md).
In particular 𝒢(1) divides out the semiartinian objects.
Let A be any k-algebra of at most countable dimension
and put 𝒢=A-Mod. All division algebras and subfields
are taken over k.

## Result

Suppose S is simple in 𝒢(α) and D=End(S).

1. There is no infinite algebraically independent
   commuting sequence in D. When α is a finite integer
   d, any algebraically independent commuting list has
   size at most d.
2. If t₁,…,t_r is a maximal algebraically independent
   commuting list in D, then its entire centralizer
   is finite-dimensional over k(t₁,…,t_r). Consequently
   every maximal commutative subfield of D is a finitely
   generated field extension of k.
3. In particular if D is commutative it is a function
   field of finite transcendence degree, bounded by d
   at the dth finite step. If D is finite-dimensional
   over its center, the same holds for the center.

This applies in every category of the [matrix realization
theorem](2026-12-22-100654-one-matrix-algebra-detects-e-finiteness-and-entire-hearts-in-one-family.md) for E-finite algebras and in
the hereditary categories of infinite families. Indeed
these embed with all subquotients and colimits into
U_k-Mod. Their successive quotients embed the same way
and preserve simple objects by the subcategory argument.
The A in the proof below can therefore be taken to be
the fixed countable-dimensional U_k.

The proof changes the base field by evaluating one
operator at a generic scalar. We keep track of a module
of finite uniform dimension **before** taking an algebraic
field extension. This permits iteration even if simplicity
is lost after that field extension.

## Basic conventions and the initial module

For a ring B use D_B^α for its Gabriel subcategory
at step α, and q_α for the quotient functor. Say that a
nonzero module N is critical at step α if it has no
nonzero subobject in D_B^α and q_α N is simple. If a module
has a nonzero subobject in D_B^{δ+1}, then for some β≤δ
it has a **cyclic** submodule critical at step β. Indeed
take the least stage at which a nonzero subobject occurs.
It is a successor by the union test. Lift a simple subobject
from the quotient at the preceding stage and then take
any nonzero cyclic submodule. The same reasoning gives
β<δ if we start with a nonzero subobject in D_B^δ.

Use the right section of q_α to realize S by a module V.
Then D acts on the left on V by A-linear maps. The module
V is critical at step α and uniform, since two disjoint
nonzero submodules would have disjoint nonzero images
inside a simple. In the proof, finite uniform dimension
means there is a finite bound on the number of nonzero
submodules in a direct sum inside a module. Finite sums
of uniform modules have finite uniform dimension, by
the usual additivity of uniform dimension on direct sums.

## The induction data

Choose a countable subfield k₀⊆k and a k₀-algebra A₀
with A=k⊗_{k₀} A₀ by taking structure constants on a
countable basis. Put A_F=F⊗_{k₀} A₀. In the following
induction we identify the current field F with a subfield
of k by an embedding fixing k₀. Later embeddings may
change this identification. Our data are

* k algebraic over F,
* the same V with the commuting actions of A₀ and the
  abstract F, of finite uniform dimension over A_F,
* a nonzero submodule of W=k⊗_F V critical at some step
  β of the Gabriel filtration for A-Mod.

Initially F=k with its original inclusion, W=V and β=α.
At a later step the abstract F is the rational function
field over the original k in the operators already used,
acting on V. Its identification with a subfield of the
current coefficient field k still fixes k₀. Further
independent commuting operators act on V over A_F.

### A single specialization

Suppose t is a further operator giving a field action
of F(t) on V and commuting with A_F. The extension
k/F is algebraic, so

    k⊗_F F(t) = k(t).

For a finite subextension this follows since the tensor
is a finite-dimensional domain over F(t), and one takes
the union. Thus W carries an action of k(t) and the
operator t is defined over F.

Take a cyclic submodule N of W critical at β. Its
generator belongs to E⊗_F V for some finite subextension
E/F in k. Write N_E for its cyclic A_E-submodule there,
so N=k⊗_E N_E. In the quotient at β the simple subobjects

    q_β(t^j N) ⊆ q_β W,                 j=0,1,…

have sum of **finite length**. Indeed an independent
finite family gives a direct sum of t^j N in W. The
kernel of the sum map vanishes after q_β and the sources
are torsion-free for this quotient. It therefore gives
a direct sum already in E⊗_F V by faithful scalar extension.
Over A_F this module is a finite sum of copies of V, so
the size is bounded. A sum of simples subject to that
bound has finite length.

Thus for some h≥1 and T=N+tN+⋯+t^{h−1}N we have

    q_β(tT) = q_β T    as subobjects of q_β W.

In fact the increasing sums stabilize and the operator
t acts injectively, hence invertibly on the resulting
finite-length object. Put T′=T∩t⁻¹T, so q_β T′=q_β T.
All but finitely many scalars λ∈k give

    T / (t−λ)T′ ∈ D_A^β.                                      (1)

Indeed on the finite-length object t−λ is an automorphism
except at finitely many λ. Kernels for distinct scalars
form an independent sum, by the polynomial projections
for distinct eigenvalues.

Both T and T′ have at most countable k-dimension, the
first by finite generation and the second by inclusion.
Fix a countable field k₁ containing k₀ and the coefficients
of these two A-modules, their inclusion and the map
t:T′→T on chosen bases. Choose a self-embedding

    ι:k → k

fixing k₁ with image of transcendence codimension one,
and λ transcendental over ι(k) satisfying (1). To construct
it, map a transcendence basis over k₁ bijectively onto
the same basis minus one element and extend to algebraic
closures. There are infinitely many choices of a scalar
transcendental over the image. This is where we use
uncountability and algebraic closedness. Identify k(t)
with a subfield of k via ι on scalars and t↦λ.

The new module

    W⁺ = k⊗_{k(t)} W = k⊗_{F(t)} V                             (2)

uses these new embeddings, including the restriction of ι
to F. There is a nonzero map from the quotient in (1)
to W⁺. In fact extend T′ and T along ι, using the same
matrices since ι fixes k₁. The map from the extended T
to W⁺ takes the chosen basis vectors v to 1⊗v and kills
the image of t−λ on the extended T′. At least one such
image 1⊗v of a basis vector is nonzero by scalar extension
over the field k(t). This proves the assertion.

Consequently β cannot be zero, and W⁺ has a nonzero
submodule critical at a strictly earlier step. The field
k is algebraic over the new image of F(t), since it is
algebraic over ι(k)(λ) and k was algebraic over F.
The module V with its F(t)-action has finite uniform
dimension since its A_{F(t)}-submodules are also
submodules over A_F. Thus we have recovered the induction data.

A commuting algebraically independent list gives exactly
these successive field actions because V carries the
division algebra action of D. Starting at finite d there
can be at most d steps. Starting at any ordinal there
cannot be infinitely many, by strict ordinal descent.
This proves 1.

## Bounding the remaining algebraic operators

At the end of a finite list let F denote the abstract
field generated by the operators and the original k.
Use the final identification F⊆k and the data above.
We show that **all operators in D algebraic over F
and centralizing F have a common finite bound on their
degrees over F**.

Take a cyclic critical N⊆W at the current step β, defined
over a fixed finite subextension E as above. Let C be
the centralizer of F in D. For 0≠c∈C, the operator c
is defined on V over F, and hence on W and E⊗_F V.
Exactly as for the powers of t, the subobject

    Z = Σ_{0≠c∈C} q_β(c N)    in q_β W

is semisimple of some finite length m≥1. The same E
works simultaneously since each operator acts on V.
Write P=Σ cN and P_E=Σ cN_E. Then P=k⊗_E P_E, P is
torsion-free for q_β by the choice of N if W has no
torsion at that step, and P_E is stable under all of C.

To ensure the indicated torsion-free assertion, at each
step of the preceding proof choose β **least** such that
W has a nonzero submodule in D_A^{β+1}. This was possible
initially by criticality, and thereafter by (1) and (2).
In particular W has no nonzero submodule in D_A^β. Thus
the endomorphism algebra of P maps injectively to that
of Z=q_β P.

Take c as above algebraic over F. The induced endomorphism
of Z is annihilated by a polynomial over k splitting into
linear factors. It is therefore killed by a polynomial
over k of degree at most m. For clarity, decompose by the
relatively prime primary factors using polynomial identities.
On each nonzero summand the nilpotency index of the difference
from the eigenvalue is at most its composition length, by
the strict decrease of nonzero images. Multiply these
polynomials. The bound transfers to P by injectivity.

The power maps 1,c,…,c^m on P_E must therefore be linearly
dependent over E. Linear independence of any finite set of
linear maps is preserved by extending scalars, even for
infinite-dimensional spaces, as witnessed by finitely
many evaluations and linear functionals. On the other
hand P_E is a nonzero vector space over F(c), since this
field belongs to C. Hence

    [F(c):F] ≤ m [E:F].                                       (3)

Indeed the F-dimension of the algebra of maps generated
by c over E is at most the right-hand side and it contains
the faithful image of F(c). This proves the uniform bound.

### From bounded degrees to finite dimension

For a maximal list every member of C is algebraic over F.
Every commutative subfield H of C containing F is finite
over F. Indeed by the primitive element theorem its
separable part is finite by (3). In characteristic p>0,
a single p-power sends every element into that separable
part, again by (3). The separable part is finitely generated
as a field over the original perfect ground field, so its
extension obtained by adjoining all roots of that fixed
p-power is finite. One only needs roots of finitely many
field generators.

Choose H maximal commutative. Then the centralizer of H
in C is H itself. This implies [C:H]≤[H:F] on the right.
Here is a direct argument. On C let C⊗_F H act by left
and right multiplications. This is a simple module with
endomorphisms the right multiplications by H. For a finite
right H-independent tuple in C, the evaluation map from
C⊗_F H to the corresponding finite sum of copies of C is
surjective. Otherwise its image is killed by a nonzero
module map from that sum to C by semisimplicity of the
sum, contradicting independence at 1⊗1. Comparing left
C-dimensions gives the bound. Thus C is finite over F.


For any maximal commutative subfield of D take its own
transcendence basis. It is finite by 1. Apply (3) to this
list and the preceding commutative field argument to that
subfield, which is algebraic over its basis. This proves
the remaining field assertion without requiring the basis
to be maximal among commuting lists in D. The same argument
applies to the center. This proves 2 and 3.
