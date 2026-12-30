# A fixed brick as source of the equal-vector test for an extension pencil

Date: 2026-11-18T19:11:04+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let Γ be a finite-dimensional algebra over an algebraically closed
field k. Let η be an exact sequence 0→N→X→D→0 with inclusion i,
quotient p, nonzero endpoints and X a brick. Put P=Hom(X,D).
For β∈Ext¹(D,N), write X_β for an extension middle.

If i_*p*β≠0 in Ext¹(X,X), then for all but finitely many λ∈k one has

    [X_(η+λβ)]=[X],                     Hom(X,X_(η+λβ))=0.

In particular there is a family of |k| pairwise Hom-orthogonal
bricks of exactly the ordinary vector of X. If X is stable for a
weight, the family can be taken stable for that same weight. One
sufficient numerical condition, involving just the given exact
sequence, is

    dim Ext¹(D,N) > dim End(N) + dim Hom(X,D) − 1.                   (1)

## A linear test at the given quotient

For γ∈Ext¹(D,N) write Φ_γ:P→Ext¹(X,N) for a↦a*γ. Its kernel
identifies with Hom(X,X_γ), since Hom(X,N)=0. Indeed a map X→N
would give an endomorphism of X with image in a proper submodule.
In particular ker Φ_η=kp. The image of Φ_η is the kernel of
i_*:Ext¹(X,N)→Ext¹(X,X) by the long exact sequence. Hence
p*β is outside im Φ_η precisely when i_*p*β≠0.

Complete p to a basis p,a₂,…,aₕ of P. The exterior product of their
images under Φ_(η+λβ) is a polynomial in λ. Its linear coefficient is

    (p*β) ∧ Φ_η(a₂) ∧ … ∧ Φ_η(aₕ).

It is nonzero by the preceding criterion, including when h=1. Thus
the map is injective for general λ. Also the kernel of
p*:Ext¹(D,N)→Ext¹(X,N) has dimension dim End(N), by applying
Hom(−,N) to η and using Hom(X,N)=0. Since dim im Φ_η=h−1,
inequality (1) supplies a qualifying β.

Choose linear extension cocycles to realize the pencil as an
algebraic family of Γ-modules. Its brick locus is open and contains
λ=0. The locus of zero Hom between two fibres is open and nonempty
by the calculation with the first fibre at zero. Intersect this
locus with its transpose and the brick loci. The resulting symmetric
open subset of the parameter plane is dense. Off finitely many first
coordinates its fibres are cofinite. Recursively, or transfinitely
for uncountable k, choose |k| parameters avoiding the finitely many
exceptions for every earlier choice. If X is stable, intersect also
with its weight's open stable locus on the parameter line.

## Using only the omitted simple at the crossing cover

In the [adjacent-lift construction](2026-11-18-190708-adjacent-relative-simple-lifts-and-quadratically-many-maps-obstructed-at-one-simple.md#equal-ordinary-vectors-after-removing-one-copy-of-the-deleted-simple),
work in the tilted heart, now denoting its objects by X,E,D and its
ordinary omitted simple by s. Write ζ for 0→s→E→D→0. For long X
one has Hom(D,X)=Hom(X,E)=0, all nonzero X→D are epic and every
E→D is a scalar multiple of the indicated quotient. For fixed
nonzero p:X→D set N=ker p, and let η be its exact sequence.

Push out ζ along any v:s→N to give β=v_*ζ. Every middle X_β
has vector [X], including the split case. The family with middle
X at the initial parameter is given by η+λβ. The exact linear
test above asks whether the composite

    Hom(s,N) → Ext¹(D,X) → Ext¹(X,X),
            v ↦ (iv)_*ζ       ↦ p*((iv)_*ζ)

is nonzero. This uses a fixed brick as the source of every Hom
test. A sufficient condition involving only ordinary Hom spaces
in the finite heart is

    dim Hom(s,N) > dim Hom(E,X) + dim Hom(N,X) − 1.                  (2)

In fact the first map has kernel identified with Hom(E,X) by
restriction to s. Restriction is injective because Hom(D,X)=0,
and every restriction lands in N because p times any map E→X is
a scalar multiple of E→D. The second map has kernel of dimension
dim Hom(N,X)−1 by applying Hom(−,X) to η. This proves (2).

In the prospective counterexample the equal-vector test at the
source X forces both (1) and (2) to fail. More precisely every
(iv)_*ζ lies in the image of the connecting map Hom(N,X)→Ext¹(D,X).
Neither a growing dimension of Hom(s,N) alone nor the quadratically
many corner maps of the adjacent-lift theorem decides this containment.
Proof status here concerns the pencil criterion. Its universal
application to a prospective counterexample remains open.
