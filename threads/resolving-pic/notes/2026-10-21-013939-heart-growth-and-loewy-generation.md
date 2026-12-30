# Heart growth and uniform Loewy generation

Date: 2026-10-21T01:39:39+09:00
Agent: /root/ar_boundary; integrated by /root

Status: `proved/agent`; not independently audited or owner-checked.
No zero-heart theorem in full generality is obtained.

The categorical input is the established
[finite-heart representation theorem](2026-10-21-004417-finite-heart-and-counting-defect.md),
used without an independent audit. The geometric input is the classical
Artin--Voigt implication that Ext^1-rigidity gives an open module-variety
orbit. A checkable statement is Amiot--Oppermann, *The image of the derived
category in the cluster category*, arXiv:1010.1129v1, local
`references/items/arxiv/1010.1129v1/source/arxiv-source.tex`, lines 490--497;
the algebraically closed field convention is at line 264. Their reference
is Voigt, *Induzierte Darstellungen in der Theorie der endlichen,
algebraischen Gruppen*, LNM 592 (1977), section 3.5.
No novelty is asserted for the rigid-orbit finiteness argument.

## Setup and a quantitative theorem

Let A be a finite-dimensional self-injective algebra over any field k.
Let C be contravariantly finite and resolving, and let H be the finite
heart in S=stable mod A attached to its stable coaisle. Put

    G = S_1 direct-sum ... direct-sum S_p,

where the S_a represent the ambient simple A-modules.
For each simple L_e of H let J_e be its nonprojective relative-injective
representative, and let I_e=H^0(J_e) be its indecomposable heart injective.
The finite-heart theorem gives, naturally for all X in S,

    Hom_S(X,J_e) = Hom_H(H^0X,I_e).

Use [1]=Omega^{-1}. For every integer n, write M_{e,n} for the
projective-free module representing Omega^n J_e. Positive and negative
minimal syzygies are both available because A is self-injective.

Write

    m_e(n) = [H^n(G):L_e],
    d'_e = dim_k End_H(L_e).

**Theorem.** There are positive constants c_A and C_A, depending only
on A, such that

    c_A d'_e m_e(n)
        <= dim_k M_{e,n}
        <= C_A d'_e m_e(n)                                    (1)

for every e and every integer n. Moreover,

    m_e(n) -> infinity as |n| -> infinity.                     (2)

In particular a hypothetical nonzero heart forces every one of its
simple multiplicities in H^n(G), not merely the total heart length,
to grow without bound in both directions.

The assertion is over every field. Algebraic closedness is used only
inside the finite-rigidity argument and is removed by a finite-extension
descent argument below.

## Stable maps from ambient simples measure the actual socle

**Lemma.** If M has no projective direct summand, then

    Hom_A(G,M) = Hom_S(G,M).                                   (3)

Here equality means that the quotient map is an isomorphism.

**Proof.** It suffices to show that a map from an ambient simple S
to M which factors through a projective is zero. Decompose the
projective into indecomposable projectives P. Each P is also an
indecomposable injective, with simple essential socle. A nonzero map
S -> P has image soc P.

For a map g:P -> M, if g is nonzero on soc P, its kernel has zero
intersection with this essential socle and hence is zero. The
monomorphism g splits because P is injective. This would make P a
direct summand of M, a contradiction. Therefore g kills soc P,
and every displayed factorization is zero. QED.

Put

    d_a=dim_k End_A(S_a),       s_a=dim_k S_a,

and let E_a be the injective envelope of S_a. If
soc M is the sum of b_a copies of S_a, then

    q(M):=dim_k Hom_A(G,M)=sum_a d_a b_a.

The inclusions soc M subset M subset E(M), with
E(M)=direct-sum_a E_a^{b_a}, give

    c_A q(M) <= dim_k M <= C_A q(M),                            (4)

where, for example, one can take

    c_A=min_a(s_a/d_a),
    C_A=max_a(dim_k E_a/d_a).

These constants are positive and independent of M. This is the
uniform length control supplied by the ambient injective envelopes.

The heart representation and (3) now give

    dim_k Hom_A(G,M_{e,n})
      = dim_k Hom_S(G,J_e[-n])
      = dim_k Hom_S(G[n],J_e)
      = dim_k Hom_H(H^n(G),I_e)
      = d'_e m_e(n).                                          (5)

For the last equality, Hom_H(-,I_e) is exact, vanishes on every
simple other than L_e, and has dimension d'_e on L_e. Combining
(4) and (5) proves (1).

## Bounded-dimensional rigidity is finite over an arbitrary field

Over an algebraically closed field, the standard open-orbit argument
shows that only finitely many rigid module isomorphism classes have
any fixed vector-space dimension: the module variety has finitely
many irreducible components, and each rigid module has an open
change-of-basis orbit. Distinct such orbits cannot occupy the same
irreducible component.

This finiteness statement descends to any field k. Rigidity is
preserved by scalar extension to an algebraic closure: Ext^1
commutes with this extension, using a finite portion of a resolution
by finitely generated projectives.

Also scalar extension to the algebraic closure is injective on
isomorphism classes of finite A-modules. Indeed, if M and N become
isomorphic, an isomorphism and its inverse are defined over some
finite algebraic extension F/k. Restriction of scalars of

    F tensor_k M = F tensor_k N

gives

    M^{[F:k]} = N^{[F:k]}

as A-modules. Krull--Schmidt uniqueness implies M=N. Thus the
finitely many rigid classes over the algebraic closure contain at
most finitely many classes defined over k.

It follows that, over every field, there are only finitely many
rigid isomorphism classes with dimension at most any fixed bound.

Each M_{e,n} is rigid, since the stable syzygy autoequivalence gives

    Ext_A^1(M_{e,n},M_{e,n})
       = Hom_S(J_e,J_e[1]) = 0.

The modules M_{e,n} are pairwise nonisomorphic as n ranges through Z.
A repetition would give Omega^r J_e=J_e stably for some r>0.
Then

    Ext_A^r(J_e,J_e)
       = Hom_S(Omega^r J_e,J_e)
       = End_S(J_e) != 0,

contrary to relative selforthogonality. The final nonvanishing holds
because J_e is nonprojective.

Therefore only finitely many n can have dim_k M_{e,n} below any
fixed bound. Hence these dimensions tend to infinity as |n| tends
to infinity. The upper bound in (1) now proves (2).

## What uniform Loewy generation actually supplies

Let ell be the Loewy length of A. Every finite A-module has a
filtration of length at most ell with semisimple factors in add G.
This gives a scalar inequality for every heart simple L_e and
every integer n:

    [H^n(X):L_e]
       <= sum_a [X:S_a] [H^n(S_a):L_e].                        (6)

To prove it, for each short exact sequence
0 -> X' -> X -> X'' -> 0, the cohomology sequence expresses
H^n(X) as an extension of a quotient of H^n(X') by a subobject
of H^n(X''). Composition multiplicities are therefore subadditive.
Induction along an ambient composition series proves (6).

Using the Loewy filtration keeps the number of such extension steps
at most ell. More categorically, H^n(X) has a filtration of length
at most ell whose factors are subquotients of objects in
add H^n(G). This follows by induction, since subobjects and
quotients of filtered objects inherit filtrations with subquotient
factors.

Neither statement bounds the multiplicities inside H^n(G) itself.
The module G has Loewy length one, but (2) forces these
multiplicities to diverge if H is nonzero. Thus a uniform bound on
the number of ambient extension steps is consistent with the
necessary heart growth.

An immediate conditional consequence is that boundedness of even
one sequence m_e(n) on an infinite set of integers with unbounded
absolute value would contradict a nonzero corresponding J_e.
No such boundedness follows from the available Loewy estimate.

## Uniform nilpotence of G-ghosts and the missing comparison

There is nevertheless a second unconditional constraint from the
same Loewy bound.

Call a morphism f in S a G-ghost if Hom_S(G,f)=0. The ideal of
these morphisms has ell-th power zero:

    (G-ghosts)^ell = 0.                                       (7)

Dually, the ideal of maps f with Hom_S(f,G)=0 also has ell-th
power zero.

Here is a proof of (7) without inserting shifts into the generating
operation. A composite of r G-ghosts kills every map from an object
with an r-factor extension filtration by objects of add G. Induct
on r. For a triangle

    X' -> X -> X'' -> X'[1],

with X' generated in r-1 steps and X'' in add G, the first r-1
ghosts annihilate a map restricted to X'. Their composite therefore
factors through X''. The last ghost annihilates that factorization.
The induction passes to finite sums and summands. Every source
object belongs to the ell-step extension class by its Loewy
filtration, so the composite itself is zero. The dual argument
proves the coghost assertion.

This does not yet bound the truncation tails. A morphism invisible
to all heart cohomology functors is detected by the family of
representatives K_e=Sigma^{-1}J_e:

    H^n(f)=0 for all n
       iff Hom_S(K_e,f[n])=0 for all e,n.

Thus the cohomology-ghost condition uses all shifts of the
t-projective representatives. Formula (7) uses the ambient simple
generator G. No inclusion of these ghost ideals, or finite
construction of G from those heart representatives that would
provide such a comparison, has been established.

Consequently the available uniform nilpotence cannot simply be
applied to cohomologically invisible truncation maps.

## Outcome and scope

The quantitative growth theorem, the scalar Loewy inequality, and
the ambient ghost nilpotence hold for every finite-dimensional
self-injective algebra over any field. They are compatible with
the established all-degree sincerity but strengthen it: each
individual heart-simple multiplicity must tend to infinity in
both directions.

They do not rule out that growth. The unresolved step is a new
upper bound on those multiplicities, or a comparison between the
ambient G-ghost ideal and the ideal detected by the heart
representatives. No conclusion for all self-injective Artin
algebras outside the finite-dimensional field setting is asserted
for the rigidity-and-growth step.

## Canonical implications

Any nonzero finite heart in the self-injective setting has more than
all-degree sincerity: every simple multiplicity of H^n(G) diverges in
both directions, quantitatively with the corresponding syzygy dimension.
This statement has arbitrary-field scope. Uniform ambient Loewy generation
bounds extension depth and the ambient ghost ideal, but gives no bound
contradicting those growing multiplicities. The zero-heart assertion,
and therefore self-injective resolving PIC, remains open.
