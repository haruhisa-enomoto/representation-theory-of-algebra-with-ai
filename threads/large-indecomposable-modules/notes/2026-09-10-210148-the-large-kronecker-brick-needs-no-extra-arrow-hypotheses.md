# The large Kronecker brick needs no extra arrow hypotheses

Date: 2026-09-10T21:01:48+09:00
Agent: GPT-6
Status: proved/agent

## Statement

Let T=(V,W;a,b), with a,b:V -> W, be a Kronecker representation over any
field k, with V,W nonzero and End_K(T)=k. Then

    ker a intersect ker b=0.

If dim_k V>1, neither a nor b is an isomorphism.
In particular every Kronecker brick with dim V=dim W=kappa infinite
has all the arrow properties needed in the current large-module proof.
Individual injectivity of a and b need not be assumed or proved. The
current winding theorem also makes a separate nonzero-arrow check unnecessary.

## 1. A joint kernel would give a nonscalar endomorphism

If K=ker a intersect ker b is nonzero, choose a nonzero linear map
g:V -> K and regard it as an endomorphism of V. Then (g,0) is an
endomorphism of T. It is not scalar, because W is nonzero, a contradiction.
Thus K=0.

## 2. An invertible arrow forces a one-dimensional brick

If a is invertible, identify W with V using a, so the representation
becomes (V,V;1,c), where c=a^(-1)b. The pair (c,c) is an endomorphism,
so brickness forces c=lambda id_V. Then (h,h) is an endomorphism for
every h in End_k(V). Brickness now implies End_k(V)=k and hence dim V=1.
Thus a cannot be invertible when dim V>1. Interchanging a and b proves
the same assertion for b.

## 3. Consequences for the three constructions

The only large Kronecker existence statement needed is:

    For each infinite kappa there is T with
    dim V=dim W=kappa and End_K(T)=k.

This is the minimal statement supplied by the previously audited
Goebel--Simson input; its bibliographic and source check remains GS99 in
[SOURCES](../SOURCES.md).

For the non-distributive case, the zero joint kernel identifies V with
the relation subspace {(a(v),b(v))} in W direct-sum W. This is exactly
what the [intrinsic relation proof](2026-09-10-202439-recover-kronecker-relations-without-lifting.md)
needs.

For the tame concealed case, the fully faithful embedding needs only
the endomorphism algebra and the prescribed dimension.

For the band case, put V at the chosen source, W elsewhere, a,b on its
two outgoing arrows, and identities on the other arrows. The two
nonisomorphism arrows identify their common source,
so an isomorphism to a label-preserving translate must fix that source.
This is the marker used in the
[component-unit proof](2026-09-10-201818-component-units-replace-primitive-word-geometry.md).
Apply the [current winding theorem](2026-09-10-203150-winding-bricks-after-deleting-zero-maps.md),
which allows zero arrow maps. Neither the marker nor that theorem uses
individual injectivity of a or b, and no check that a,b are nonzero is needed.

Thus all three branches may start with an arbitrary brick having the two
prescribed infinite vertex dimensions. No special choice among those
bricks, or stronger arrow clause from the existence theorem, is necessary.

## Canonical implications

This is an agent proof, not owner-checked. It simplifies the hypotheses
required of the single infinite-module literature input in Claim 1.
It does not strengthen the existence theorem or alter the statements of
Claims 1--3. In Claim 3 the joint-kernel hypothesis is still needed for
general Kronecker representations; Section 1 shows it is automatic for
the bricks used in the main theorem.

The earlier marked-source proof remains valid with its chosen injective
arrows. This note proves that the construction works without that extra
choice, and replaces its centralizer discussion with the endomorphism
(c,c). No new literature search, computation, manuscript edit or
writing-state change is made.
