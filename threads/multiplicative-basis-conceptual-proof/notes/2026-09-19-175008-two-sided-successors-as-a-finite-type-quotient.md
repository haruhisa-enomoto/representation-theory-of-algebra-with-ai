Date: 2026-09-19T17:50:08+09:00
Agent: Codex (GPT-6)
Status: proved/agent for the quotient and its scalar coefficient group; the proposed replacement for the remaining one-sided equations is open

# A finite-type quotient for the two-sided successor equations

The partial Leibniz equations separate into equations on two-sided rays and
equations attaching the one-sided rays. The first part admits a short proof
of integral freeness which uses neither essential-contour restrictions nor
the classification of proper products. The second part remains a genuine
additional problem. In particular, this note does not replace the full
partial-lifting theorem by an unsupported freeness assertion.

We use right modules and compose paths from left to right. Let A=kP be the
normalized projective companion of a finite-dimensional representation-finite
algebra over an algebraically closed field. In particular A is itself
representation-finite. Fix a
positive primitive character χ of its fine ray-weight lattice. Put q_x=0
unless the local generator at x has character χ, and set q=Σ_x q_x.
The existing endpoint-chain argument gives a unique successor r⁺ for each
χ-shiftable ray. Its type is L if qr=r⁺ and rq=0, R if qr=0 and rq=r⁺,
and B if qr=rq=r⁺. All unshiftable rays satisfy qr=rq=0.

## 1. Transfer through a quotient of a subalgebra

**Lemma.** Let A be a finite-dimensional algebra of finite representation
type, C a unital subalgebra, and u:C→B a quotient map. Suppose there is a
C-bimodule map π:A→B, where C acts on B through u, such that π|_C=u.
Then B has finite representation type.

**Proof.** Inflate a right B-module N to C and induce it to A. There are
C-linear maps

    N → (N⊗_C A)|_C → N,
    n ↦ n⊗1,             n⊗a ↦ nπ(a).

The second map is well-defined by left C-linearity of π, is right C-linear
by its right C-linearity, and their composite is the identity. Thus N is
a summand of the restriction of its induced A-module. If X_1,…,X_t are
all indecomposable A-modules, every indecomposable inflated N is a summand
of one of the finitely many C-modules X_i|_C. Inflation preserves its
indecomposability and isomorphism class, so only finitely many N occur. ∎

There is no assumption that B embeds into A or that π is an algebra map.
This distinction is useful in the construction below.

## 2. The centralizer quotient

Define

    C={a∈A: aq=qa},       I={c∈C: qc=0},       B_χ=C/I.

Since q is central in C, I is a two-sided ideal of C. The following are
bases of the indicated spaces:

* C: all primitive identities, all B rays, and all unshiftable
  nonidentity rays;
* I: the identities at q_x=0 and all unshiftable nonidentity rays;
* B_χ: the identities at q_x≠0 and all B rays.

For the assertion about C, the commutator with q sends an L ray to its
successor and an R ray to the negative of its successor. These successors
are distinct. Indeed equality of two such outputs gives the same endpoints
and fine weight for their predecessors, hence the same ray. Thus no
linear combination of L and R rays can enter the centralizer, including in
characteristic two. Multiplication by q on the displayed retained basis of
C is injective on its individual basis lines, with distinct output lines;
the identity at x maps to q_x. This also proves the assertion about I.

Define π:A→B_χ by retaining the displayed B rays and supporting identities
and sending all other ray basis vectors to zero. This is a C-bimodule map.
Here is the complete multiplication check. For a nonzero shiftable product
of type B, the product-mask rule permits only input types (B,B) or (L,R).
If one factor belongs to the displayed basis of C and is not an identity,
the latter alternative is impossible; both factors must therefore be B.
Thus products involving a discarded ray cannot have a retained output
when the other factor is in C. For two C basis vectors, compatibility is
exactly multiplication in the quotient C/I. Identity factors give the same
assertion directly, including the discarded nonsupporting identities.
Consequently π(ca)=u(c)π(a) and π(ac)=π(a)u(c).

The lemma proves that B_χ has finite representation type. Its construction
uses only the successor types and their elementary product masks. It does
not use the later contour or proper-product restrictions.

## 3. Its ray table and the unmasked equations

The retained basis of B_χ is itself a normalized ray basis. More explicitly,
at a supporting vertex of original local length N_x the new local ring is

    k[q_x]/(q_x^(N_x−1)).

If an original Hom has a B ray, its whole generator f is B, both first
endpoint actions agree, and the original Hom has the common chain

    f, q_x f=fq_y, …, q_x^(m−1)f=fq_y^(m−1).

The new Hom retains exactly the first m−1 terms. A Hom without B rays
becomes zero. Thus the nonzero new Homs are again cyclic endpoint chains.
This description also covers m=2 and supporting vertices of local length
two: the corresponding new local generator is zero.

The image of q is central in B_χ, and every nonscalar local radical is
generated by its component. Hence, if a basis product rs is zero in B_χ,
then every possible middle insertion vanishes:

    r q_y^j s = q_x^j(rs)=0.

Its zero products are therefore precisely its zero ray products. Nonzero
products already have coefficient one. In particular B_χ is the linearization
of the ray category just described, denoted Q_χ.

Let E_B be free abelian on all nonidentity B rays, and impose only

    [rs]=[r]+[s]       when r,s,rs all have type B.

These are exactly the scalar equations for the nonzero products of Q_χ.
Their group is consequently

    E_B / ⟨[rs]−[r]−[s]⟩ = W(Q_χ),

which is free abelian by the existing scalar coefficient theorem for
representation-finite ray linearizations, Lemma `scalar-coefficient-free` in
the integral-lifting source.
That lemma uses the earlier global scalar-normalization argument, not the
later partial-lifting theorem. It concerns the integer
presentation, so the conclusion includes absence of torsion. No claim of
representation-finiteness over a different field is needed.

For example, a three-dimensional original B Hom gives in Q_χ the relation
q_x f=fq_y≠0 and hence [q_x]=[q_y]. These primitive-cycle identifications
are already present in this free group. They need not first be imposed
on a larger whole-output group.

This quotient also respects the
[eleven-dimensional example](2026-09-08-102759-two-sided-rays-need-not-have-two-sided-ordinary-paths.md)
where f=ab is B but its only ordinary path has types L,R. Here B_χ is
the path algebra on the single arrow f:x→z. The new arrow is retained
even though neither a nor b lies in the centralizer. Taking the ideal
quotient which kills all non-B rays would instead kill f; it is a
different construction.

## 4. What is still needed for the full coefficient group

The
[labelled-graph presentation](2026-09-08-070622-two-sided-coefficients-and-labelled-graph-lifting.md)
can now start with the free coefficient group W(Q_χ), rather than an
unexamined quotient of the symbols on B rays.

Take one vertex for each L or R ray and use coordinates c_r=[r] on L rays
and c_r=−[r] on R rays. For the nonzero-product equations, use these edges:

| Product | Edge | Label in W(Q_χ) |
|---|---|---|
| rs=t of type L, r of type L | r→t | 0 |
| rs=t of type L, (r,s) of types (B,L) | s→t | [r] |
| rs=t of type R, s of type R | s→t | 0 |
| rs=t of type R, (r,s) of types (R,B) | r→t | −[s] |
| rs=t of type B, (r,s) of types (L,R) | s→r | [t] |

An edge v→w of label a means c_w−c_v=a. Eliminate along a spanning
forest. If Λ is the subgroup generated by the signed sums of labels
around graph cycles, and c is the number of graph components, the exact
integral presentation becomes

    G_χ ≅ (W(Q_χ)/Λ) ⊕ Z^c.                         (1)

The old freeness proof implies that Λ is saturated in the actual setting,
but using that proof here would retain the local analysis we are trying
to simplify. A new proof of saturation, or just the weaker modulo-four
lifting criterion, remains open. Freeness of W(Q_χ) alone is insufficient:
a quotient of a free abelian group can have torsion. Nor has injectivity
of W(Q_χ)→G_χ been proved.

For an exact computation on a supplied ray table, (1) is a useful reduction.
It separates the already free two-sided presentation from the graph-cycle
relations which need testing. It is not a finite certificate for all
possible ray categories, whose sizes are unbounded.

## Canonical implications

The two-sided nonzero-product coefficient group has a direct freeness proof
through a representation-finite centralizer quotient. This supplies a new
reusable reduction with fewer local hypotheses. The remaining one-sided
cycle relations are explicitly identified; their control has not been
removed from the basis proof. The existing full lifting theorem and the
full theorem's evidence status are unchanged. No manuscript edit or new
computation is part of this note.
