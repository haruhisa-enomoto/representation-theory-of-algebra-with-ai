# An elementary regular test for the change of period

Date: 2026-12-25T12:32:34+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

This gives a proof of the characteristic-zero construction using
ordinary modules, tensor products, Ext and projective presentations. The only test
against the regular module on the input is positive Ext vanishing.
In particular it is automatic for self-injective algebras.

## 1. Statement

Work with finite left modules over finite-dimensional k-algebras.
Suppose char k=0. Take two modules M_i over R_i such that

    End(M_i)=k,         dim Ext¹(M_i,M_i)=1,
    Extʲ(M_i,M_i)=0  (j≥2),              Extʲ(M_i,R_i)=0  (j≥1).          (1)

On the first side assume a bimodule self-extension of R₁ gives
a nonsplit extension of M₁ by tensoring. Write x for this class
at M₁ and choose a generator y on the other side. Use the
[ordinary change of period](2026-12-25-121107-changing-the-period-in-a-join-of-two-circles.md#2-a-two-extension-is-a-periodic-diagram),
§§2–4, with just these hypotheses. Then **Ω²C violates ARC**.
In particular no vanishing of Tor groups of the inputs is
required. Both inputs can be the same.

We recall the construction needed for the proof. Use D the
two-cycle algebra with radical square zero, e₀,e₁ its vertices,
P_j=D e_j and S=S₀ the simple at 0. Write ⊠ for the external
tensor product over k. Set

    A_i=R_i⊗D,      U_i=M_i⊠S,
    A=R₁⊗R₂⊗D,      W=M₁⊠M₂⊠S.

Exact tensor functors F_i from A_i to A modules take U_i to W.
The second functor inserts M₁. The first is defined by a Baer
sum of two-extensions in §3 of the linked proof. On the self-Ext
rings their maps are

    F₁ : x↦x, t↦t+xy,         F₂ : y↦y, t↦t,

where t is the two-period of S. At a projective generator, the
same construction gives, for Y a nonsplit extension of M₂ by M₂,

    F₁(R₁⊠P₀) = R₁⊠Y⊠P₀,
    0 → R₁⊠M₂⊠P₀ → F₁(R₁⊠P₁) → R₁⊠M₂⊠P₁ → 0.                          (2)

For the second line forget the right action. In the sum defining
the first functor, the bimodule extension splits on the left.
The other summand is the pullback of the projective sequence for
S₁ to the kernel of Y⊠P₀→M₂⊠S. On kernels this uses the
surjection to M₂⊠S₁ with kernel M₂⊠P₀.

Use the triangular algebra Γ of diagrams with arrows from F_i of
the two ends into the middle. Take C with terms U₁,U₂,W and
identity arrows. Write J_i for the left adjoints to evaluation
at the three positions, with 0 indexing the middle. They are
exact and preserve projectives. We have

    0 → J₀ W → J₁ U₁ ⊕ J₂ U₂ → C → 0.                                  (3)

Thus Ext*(C,C) is computed by the difference of the two displayed
maps on Ext. In each degree the kernel contributes in that degree
and the cokernel in the next. In odd degree 2m+1 the images up to
sign are x t^m and y t^m. In degree 2m>0 they are t^m and
t^m+m xy t^{m−1}. They form bases. Hence C has only the scalar
identity in all degrees together. This step only uses the self-Ext
hypotheses, as in the linked proof.

## 2. One projective surjection

We record a general observation for any module C with zero
positive self-Ext. Suppose

    Ext^{≥3}(C,Γ)=0,             Ext²(C,P)=0                             (4)

for some projective P surjecting onto C. Then Ω²C has zero
positive Ext to itself and to Γ.

Indeed let P' be the projective cover of C. It is a summand
of P, so Ext^{≥2}(C,P')=0. Mapping C into the first kernel
sequence gives Ext^{≥2}(C,ΩC)=0, and then the second gives
Ext^{≥3}(C,Ω²C)=0. Shifting two steps in the first entry proves
the assertion. No test at degree one against P is necessary.

For our Γ we have the following projective surjection. Take
projective covers Q_i→M_i and use

    P = J₁(Q₁⊠P₀) ⊕ J₂(Q₂⊠P₀) → C.

It is onto at the ends, hence also in the middle by right
exactness and the two identity arrows. To check (4) test first
against J_i A_i for i=1,2 and J₀ A. In (3) the two end terms
J_i U_i have zero positive Ext to all projectives by adjunction,
(1) and self-injectivity of D. For J₀ W one tests W against

    A,                    F₁ A₁,                    F₂ A₂.

The first has zero positive Ext. For the second use (2), and
for the third use F₂ A₂=M₁⊠R₂⊠D. By (1) and tensoring
projective resolutions these targets have no Ext above one.
The same is true for Y in the relevant factor by its short exact
sequence. This proves the first part of (4) by (3).

For P itself the middle terms to test against W are summands of
copies of F₁(R₁⊠P₀) and F₂(R₂⊠P₀). Both contain P₀ as the
D factor. But

    Hom_D(S,P₀)=0,                   Ext^{>0}_D(S,P₀)=0.

Indeed P₀ is injective with socle S₁. Thus there are no maps
in any Ext degree from W to the two middle terms. This proves
the second part of (4) by (3).

Finally evaluation at the first end takes Γ-projectives to
A₁-projectives, since the end has no incoming arrows. Restriction
to D then takes those projectives to projectives. On C this
gives a nonzero sum of copies of S, which has infinite projective
dimension by its periodic resolution. Hence C has infinite
projective dimension and Ω²C is nonprojective. This proves the
theorem.


## 3. A twisted trivial extension of a hereditary algebra

Write Dₖ for k-duality. Let H be any finite-dimensional algebra.
Use the following data.

* A module X of projective dimension one with End(X)=k,
  Hom_H(X,H)=0 and τ_H X≃X. Here τ_H X=Dₖ Tr X, where Tr
  denotes the transpose.
* An automorphism σ such that X_i=σ^i X are Hom-orthogonal at
  distinct integer times. Twist by precomposing the action.
* For use on the first side, a derivation d commuting with σ
  and inducing a nonsplit self-extension on X.

For hereditary H the Hom vanishing follows automatically by
indecomposability and nonprojectivity, since a submodule of a
projective is projective. Use the ordinary twisted trivial extension

    R = H ⋉ {}_σ DₖH,              M_i = X_i with the ideal acting by 0.

Within this section the index i denotes time. This R is Frobenius.
Indeed apply f↦f(1) on the dual summand to the product of two
elements. The two pairings between H and DₖH are evaluations,
with σ on one side, hence nondegenerate. The resulting associative
pairing identifies the regular module with its k-dual on one side,
which proves self-injectivity.

Take the minimal H-presentation K₁→K₀→X_i. Applying R⊗_H−
to its two projective terms gives

    0 → M_{i+1} → R⊗_H K₁ → R⊗_H K₀ → M_i → 0.                          (5)

Indeed on the H parts this is the original presentation. On the
dual parts the map is onto by Hom_H(X_i,H)=0. Its kernel is
σ Dₖ Ext¹_H(X_i,H)=σ τ_H X_i=X_{i+1} by dualizing the
presentation. Twisting transports the transpose and its dual
by applying the equivalence to the projective presentation.
The kernel lies entirely in the ideal so is killed by it.
Minimality follows because the ideal is square-zero and the
maps reduce to the minimal maps modulo that ideal. In particular

    Ω²_R M_i ≃ M_{i+1}.

Computing Ext¹_R(M_i,M_j) from (5) gives Ext¹_H(X_i,X_j)
because maps to M_j kill the indicated kernel inside the ideal
times the projective. This space is Dₖ Hom_H(X_j,τ_H X_i).
In fact tensor the cokernel defining Tr X_i with X_j, obtaining
Ext¹_H(X_i,X_j), and dualize. Thus it is one-dimensional at
i=j and zero otherwise. Together with the Hom test and (5)
this proves exactly (1) on M₀. The derivation extends by

    d(h,f) = (d(h),−f∘d)

using its commutation with σ. The bimodule extension has the
usual right action on two copies and upper triangular left
multiplication with d in the upper right entry. On M₀ it stays
nonsplit by restriction to H.

The motion is automatic in characteristic zero if the twists
of X by automorphisms represent infinitely many isoclasses.
Indeed Ext¹_H(X,X)=k by the preceding transpose argument, so
the [automorphism criterion](2026-12-25-121258-a-brick-moved-by-algebra-automorphisms-gives-an-ordinary-construction-of-arc-witnesses.md#1-a-first-order-movement)
produces both σ and d. In the hereditary case varying just
one arrow suffices.

### Two arrows, with no appeal to translation theory

Take the two-arrow Kronecker quiver a,b:1→2 and X_s=(1,s)
on two lines. Use σ(b)=b+a and d(b)=a, fixing a and the
vertices for σ and killing them for d. They commute. Changing
s by first order at zero gives a nonsplit extension since a
change of splitting cannot alter b=0. A homomorphism between
distinct points is zero, by the two scalar equations. We use
s=0 and its translates by integers.

For explicit verification the H-presentation is H e₂→H e₁
given by the path b−s a. On the dual summands the untwisted
map Dₖ(e₂ H)→Dₖ(e₁ H) evaluates on b−s a. It is onto.
Its kernel has at 1 the functionals with f(b)=s f(a), and
at 2 the line dual to the constant path at 2. The arrows
on this kernel are (1,s). Twisting changes this to (1,s+1).
Hence (5) and the entire proof here use only this two-line
calculation, the Baer sum and ordinary projective resolutions.

The same example over a field with an infinite-order unit q
can start at X₁ with σ(b)=q b and d(b)=b. This gives (1) in
all characteristics. Only the comparison of powers in §1
still needs characteristic zero.

For the optional passage to a simple of infinite grade, the
stronger tensor condition in [the initial period proof](2026-12-25-121107-changing-the-period-in-a-join-of-two-circles.md#1-statement)
also holds in this example. In fact Hom_R(M_s,R) takes values
in the dual ideal, since precisely that ideal is killed by its own left action. It is
thus Hom_H(X_s,{}_σ DₖH), which is Dₖ(σ⁻¹ X_s) with the right
action inflated from H. The duals of all Tor groups against
M_s are the Ext groups from M_s to the preceding point. They
vanish by (5) and the two scalar equations at distinct points.
This applies at s=0 for translation and s=1 for scaling.

### Any acyclic orientation of a cycle

Take lines with all arrow scalars nonzero. Varying one arrow
gives the Hom-orthogonal motion and derivative by the other
edges, which force all the changes of basis to be equal.
The null root here also gives τ_H X=X, as follows directly.
For a representation Z use the ordinary projective resolution
of X with the arrows as relations. The dual of Ext¹_H(X,Z)
consists of functionals λ_a on Z_{head(a)} satisfying

    ∑_{a:i→j} λ_a Z(a) = ∑_{a:j→i} X(a) λ_a        at every i.

Choose a traversal of the cycle and write s_a=1 if the
arrow a follows it, s_a=−1 otherwise. For a map ℓ:Z→X put
λ_a=s_a X(a)⁻¹ ℓ_{head(a)}. This is a bijection. Indeed at
each vertex the two incident edges give equal values for ℓ_i,
obtained as s_a X(a) λ_a on an incoming edge or s_a λ_a Z(a)
on an outgoing one. Their equality is exactly the displayed
equation. This proves Dₖ Ext¹_H(X,−)=Hom_H(−,X) naturally,
hence the translate assertion by the transpose formula.

## 4. The second circle on a non-Dynkin tree

The same elementary regular test works with the second side
inside every non-Dynkin tree. There need be no automorphism
moving the objects of the tree. To make the extra step precise
we give an ordinary proof using transposes. The construction
is that of [transport along an exceptional pair](2026-12-25-121630-moving-the-kronecker-pair-inside-a-hereditary-algebra.md)
in the hereditary case.

Let A be Kronecker, H hereditary, and j=P⊗_A− an exact fully faithful
embedding preserving Ext¹ with Hom_H(P,H)=0. Assume here also
that Hom_H(jZ,H)=0 for every Z, automatic for the embeddings
from [the extending leaf](2026-12-25-121630-moving-the-kronecker-pair-inside-a-hereditary-algebra.md#3-where-the-exceptional-pair-comes-from-on-a-tree).
Indeed in the source case an indecomposable with nonzero
component at the thick vertex has dimension at least two
there, and the remaining simple has an outgoing arrow. In
the sink case the final source reflections remove projective
summands. Use

    Q=Ext¹_H(P,H),        N=P⊗_A σQ,        R=H⋉N,
    Y_i=jX_i,             M_i the inflation of Y_i,

with X_i the Kronecker points at successive times and Q using
the left A action by precomposition. We verify (1) on M₀.

The transpose computation gives

    Q⊗_H Z = Ext¹_H(P,Z),        Tor₁^H(Q,Z)=Hom_H(P,Z).

Indeed dualizing a projective presentation of P into H gives
a projective resolution of Q since Hom_H(P,H)=0. Tensor it
with Z. Taking Z=Y_i, exactness of j and full faithfulness
on Hom and Ext give

    N⊗_H Y_i=0,                 Tor₁^H(N,Y_i)=Y_{i+1}.

Thus (5) holds with an H-presentation of Y_i, and the Hom
and Ext¹ calculations are exactly those of Kronecker by full
faithfulness. This verifies the self-Ext assertion.

To check the regular Ext assertion apply Hom_H(−,H) to j of
a projective presentation of any A-module Z. The terms from
A-projectives have no Hom into H and H is hereditary. The
result is

    Ext¹_H(jZ,H) ≃ Hom_A(Z,Q),        Ext¹_A(Z,Q)=0.

On a class ξ the first map is pullback along all P→jZ. In
particular Ext¹_H(Y_i,N)=Ext¹_A(X_i,σQ)=0. Mapping (5) into
R now gives an exact sequence

    0 → Ext¹_R(M_i,R) → Ext¹_H(Y_i,H)
      → Hom_H(Y_{i+1},N) → Ext²_R(M_i,R) → 0.

Indeed Hom_R(M_{i+1},R) is Hom_H(Y_{i+1},N) since projection
to H is zero. The other term before restriction to M_{i+1}
is the cokernel of the Hom map between the two induced
projectives, namely Ext¹_H(Y_i,H⊕N)=Ext¹_H(Y_i,H).
The middle map is the preceding pullback isomorphism followed
by applying jσ. To see this on a projective presentation of
Y_i, represent ξ by a map from its first projective syzygy
to H. On the kernel in (5) restrict tensor of this map with
N. Before applying jσ this is the map Tor₁^H(Q,Y_i)→Q.
Under the transpose identification it takes a map P→Y_i to
the pullback of ξ. Indeed lift P→Y_i to a map of projective
presentations, compose on the first syzygies and pass modulo
maps extending to the degree-zero projective. This is also
the connecting map on tensor for the short exact sequence
representing ξ, up to a common sign.

It follows that the two outer groups vanish. Iterating (5)
proves all the positive regular vanishings. With the first
circle of §3, this proves the ordinary second-syzygy result
for the tree as well.

## 5. An input entirely in a self-injective category

Let Λ be a finite-dimensional self-injective algebra and M
a nonprojective brick with End(M)=k. Suppose

    τ M≃M,            stable Hom(M,ν^i M)=0     for every i≠0,           (6)

where ν is the Nakayama functor and stable Hom means modulo
maps factoring through projectives. **In characteristic zero
the pair Λ,M alone supplies both sides of the construction.**
This hypothesis uses two standard operations on the original
module category.

We can pass to the basic algebra by Morita equivalence. Its
regular module and its k-dual are isomorphic on the left, since
each indecomposable injective occurs once and the algebra is
self-injective. In such an identification the right action on
the dual is twisted by an automorphism, since it identifies
the opposite algebra with the endomorphisms of the regular
left module. Consequently ν is an exact equivalence given by
twisting and preserves projective covers. From the definition
of the transpose and exactness of ν one gets τ≃νΩ² on
indecomposable nonprojectives. Thus Ω² M≃ν⁻¹ M.

In even positive degrees the stable Hom formula for Ext gives
zero. In odd degree 2i+1, Auslander–Reiten duality gives
Dₖ stable Hom from M to τν^{-i}M=ν^{-i}M. This is zero for
i>0 and k at i=0. For an elementary verification of the
duality used here, embed a target V into an injective J.
Then Ext¹(U,V) is the kernel of Tr U⊗V→Tr U⊗J. Indeed
Tr U⊗V is the cokernel of the first Hom differential of a
projective resolution of U. In the injective target all
degree-one cycles are boundaries and V→J detects the cycle
condition. Dualizing gives maps V→τ U modulo those extending
to J, exactly maps through injectives. These are projectives
here. This proves (1).

Finally (6) forces the twists ν^i M to be pairwise nonisomorphic
since the identity of M cannot factor through a projective.
The [tangent argument](2026-12-25-121258-a-brick-moved-by-algebra-automorphisms-gives-an-ordinary-construction-of-arc-witnesses.md#5-why-an-infinite-orbit-suffices)
uses only End(M)=k and characteristic zero in deriving a
nonzero derivation class from an infinite orbit. It needs no
finite projective dimension for that implication. This gives
the bimodule extension needed in §1. One may find it by linear
equations, solving for any derivation whose action on M is not
a simultaneous commutator.
