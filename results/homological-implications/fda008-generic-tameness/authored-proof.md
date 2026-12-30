# A finite-field counterexample to the Atlas generic-tameness conjecture

Constructing author: `/root/paper_candidates`, 2026-09-27.
Evidence: `proved/agent`; complete symbolic argument, not independently
audited and not owner-checked. Literature priority screening is separate.

## Target and result

The pre-existing target is FDA23-008 in
`threads/fd-atlas-problem-resolution/QUESTIONS.md`, Atlas Conjecture 2.7,
printed page 39 in the frozen December 29, 2023 source. Its statement for
an arbitrary field is that a finite-dimensional algebra is not wild if
and only if it is generically tame.

Here wild has the Atlas page 41 definition: there is a faithful exact
k-linear functor from finite-dimensional k<x,y>-modules to finite-dimensional
A-modules which preserves indecomposables and reflects isomorphism classes.
The proof below addresses this functor definition directly. It does not use
the later asserted equivalence with a right-free bimodule definition.
Root reports that the arbitrary-field statement and this functor definition
are also unchanged in the current author-hosted Atlas.

Put k=F_2 and K=F_4=k[alpha]/(alpha^2+alpha+1). Let A be the three-arrow
Kronecker path algebra over K, regarded as a k-algebra. Then

    dim_k A=10;
    A is not wild in the stated k-linear exact-functor sense;
    A has infinitely many generic modules of endolength two.

This refutes the direction "not wild implies generically tame" of the
recorded arbitrary-field conjecture. The algebra is connected,
nonsemisimple, and has radical square zero. The finite field does not
trivialize generic tameness: the generic modules in the witness are infinite
modules.

For explicit left-module conventions, A is the triangular algebra

    A = { [ a  0 ] : a,b in K, v in K^3 },
          [ v  b ]

with multiplication

    (a,v,b)(a',v',b') = (aa', va'+bv', bb').

Its left modules are pairs of K-vector spaces V_1,V_2 with three K-linear
maps V_1->V_2. The scalar diagonal copy of K is central in A.

## 1. A central-field obstruction to exact representation embeddings

We prove the following stronger assertion.

**Lemma.** If Lambda is any finite-dimensional k-algebra containing K in
its center, there is no faithful exact k-linear functor

    F: mod k<x,y> -> mod Lambda

which takes every indecomposable to an indecomposable.

Write R=k<x,y>. Define two simple left R-modules S,T with underlying
k-space K by

    S: x(z)=alpha z, y(z)=0;
    T: x(z)=alpha z, y(z)=z.

They are simple because x generates the field K on each, and they are
nonisomorphic because y acts differently. Their endomorphism rings are
both K, acting by multiplication.

### The extension bimodule

Using a k-linear splitting, every extension of S by T has middle space
K direct-sum K, the first copy being T, with arrow operators

    x = [ m_alpha  a       ],
        [ 0        m_alpha ]

    y = [ 1  b ],
        [ 0  0 ],

where a,b are arbitrary k-linear maps K->K and m_alpha is multiplication
by alpha. There are no relations on x,y, so every such pair defines an
extension. Changing the splitting by h:K->K changes (a,b) by

    (m_alpha h - h m_alpha, h).

Thus there is a unique representative with b=0, and

    Ext_R^1(S,T) = Hom_k(K,K)

as a K-K bimodule. The left action is postcomposition by multiplication
on T and the right action is precomposition by multiplication on S.
The change-of-splitting formula is equivariant for both actions, so this
identification respects the bimodule structure.

Let tau:K->K be Frobenius, tau(z)=z^2. As a left K-vector space,

    Hom_k(K,K) = K id direct-sum K tau.

Indeed, id and tau are K-linearly independent, and both sides have
K-dimension two. Right multiplication by alpha equals left multiplication
by alpha on K id, whereas it equals left multiplication by alpha^2 on
K tau.

For later use, both classes eta=id and eta=tau have indecomposable middle
modules E_eta. One can either use that they are nonzero extensions of
distinct simples, or compute directly. Commuting with y forces an
endomorphism of E_eta to be block diagonal. Commuting with the diagonal
parts of x makes its blocks multiplication by u,v in K. The remaining
condition is

    u eta = eta v.

This says u=v for eta=id and u=v^2 for eta=tau. Hence in each case

    End_R(E_eta) is isomorphic to K,

and E_eta is indecomposable. Each has k-dimension four.

### Scalar actions under an assumed functor

Suppose F as in the lemma exists. The modules F(S) and F(T) are nonzero
indecomposables. Therefore their endomorphism rings are local.

On each W=F(S) or F(T), there are two commuting K-actions:

1. the central K-action supplied by Lambda;
2. the image under F of the source endomorphism ring K.

The resulting unital homomorphism

    K tensor_k K -> End_Lambda(W)

has source K times K. A local ring has no nontrivial idempotents, so this
homomorphism factors through exactly one of the two factors. It follows
that, relative to the central K-action, the source K-action on W is either
the identity automorphism of K or Frobenius. Denote these choices by
sigma_S and sigma_T.

Equivalently, this last assertion follows without tensor notation. If c
is central multiplication by alpha and a is F(m_alpha), then a and c
commute and satisfy their common quadratic polynomial. Since
c+c^2=1 and c^3=1,

    (a-c)(a-c^2)=a^2+a+1=0.

The two factors differ by the unit 1. In a local ring one of them is
invertible, so the other is zero. Thus a=c or a=c^2.

### One nonzero extension must be killed

Exactness and k-linearity give a homomorphism of extension groups

    Phi: Ext_R^1(S,T) -> Ext_Lambda^1(F(S),F(T)).

It respects the left and right source K-actions. This is the usual
naturality of extensions: an exact additive functor preserves the finite
pushouts and pullbacks that define these actions and Baer addition.

The group on the right is a K-vector space. Pushout by a central scalar
on F(T) and pullback by the same central scalar on F(S) have the same
action. This follows, for instance, by applying that central scalar to
the entire middle term of any extension.

If sigma_S=sigma_T, the left and right source actions of alpha on this
target agree. On K tau the right action of alpha is the left action of
alpha^2. Equivariance and alpha+alpha^2=1 therefore force Phi(tau)=0.

If sigma_S differs from sigma_T, the two target actions of alpha differ
by multiplication by 1. On K id the two source actions agree. Equivariance
therefore forces Phi(id)=0.

In both cases, one of the two nonzero classes eta=id,tau maps to zero.
Its middle module E_eta is indecomposable, but the exact image sequence
splits, giving

    F(E_eta) is isomorphic to F(T) direct-sum F(S).

Both summands are nonzero, contradicting preservation of indecomposables.
This proves the lemma. Reflection of isomorphism classes was not needed.

Applying the lemma to the central K inside A proves that A is not wild
in the Atlas's stated k-linear exact-functor sense.

## 2. Infinitely many generic modules of endolength two

Let L=K(t). For every integer m>=2 define an A-module G_m with

    (G_m)_1 = L,  (G_m)_2 = L,

and the three arrow maps

    1, multiplication by t, multiplication by t^m.

An endomorphism is a pair of K-linear maps L->L. The first arrow forces
the two maps to agree. The second forces their common value to commute
with multiplication by t, and hence with multiplication by every element
of K(t). It is therefore multiplication by an element of L. Every such
multiplication also commutes with the third arrow. Consequently

    End_A(G_m) = L.

In particular G_m is indecomposable. As a module over its endomorphism
field it has dimension two, so its endolength is two. It has infinite
k-dimension and hence infinite ordinary A-length. Thus G_m is generic in
the definition used by the conjecture.

If G_m and G_l were isomorphic, their first two arrows would again force
the isomorphism at both vertices to be multiplication by a common
nonzero c in L. The third arrow would imply

    c t^m = t^l c,

so m=l. Hence the modules G_m, m>=2, are pairwise nonisomorphic.
There are infinitely many generic A-modules of the same endolength two,
and A is not generically tame.

Together with Section 1, this proves the asserted counterexample.

## 3. Evidence and provenance

The root proposed looking at a proper central field extension K/k as a
possible obstruction to k-linear wildness while retaining generic
wildness. The constructing author first proved the right-free-bimodule
obstruction by specializing y=0 and using the PID K[x]. The author then
independently developed the extension-bimodule argument in Section 1,
before receiving the root's separate suggestion involving a split local
radical-square-zero source algebra. Only the extension-bimodule argument
is used here. It handles arbitrary exact k-linear functors directly.

The root separately owns the exact Atlas source comparison; another agent
owns the prior-literature screen. Neither is an independent review of
this argument. The source's arbitrary-field wording is material: under a
different definition of wildness which permits a finite extension of the
source field, the algebra A is wild over K and the present conclusion
would not hold. That changed definition is not the functor definition
addressed here.

The proof is entirely symbolic. No QPA calculation, numerical search,
finite sampling, machine-dependent assertion, or computational certificate
is used. All source modules and generic modules, and the universally
quantified obstruction to an exact functor, are explicitly described.
This file is scratch evidence; the root alone owns canonical integration.
