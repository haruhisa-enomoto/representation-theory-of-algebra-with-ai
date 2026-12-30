# Opposite mirror orbits and automatic Euler symmetry

Date: 2026-10-09T21:19:00+09:00
Agent: /root/regular_ext_construction; /root (matrix discriminator)
Status: proved/agent

These constructing arguments have not been independently audited or
owner-checked. The Gorenstein-symmetry counterexample goal remains open.

Retain C,e,E,R,K,Q and nu=nu_C from [the exact orbit test](2026-10-09-211900-partial-mirror-serre-orbit-test.md).
Let Q^R be the right adjoint of Q tensor_C^L -. The two exact criteria
on the SAME bounded derived category of left C-modules are

    id(R_R)<infinity  iff Q^b(nu^2(Ce))=0 for some b,
    id(_R R)<infinity iff (Q^R)^c(Ce)=0 for some c.     (1)

Their Euler-class necessary conditions are always equivalent. Thus
Euler matrices can eliminate a partial mirror but cannot certify
asymmetric killing for this construction. Any genuine asymmetry
must survive in nonzero objects whose Euler classes vanish.

## The opposite orbit

By the add(S)-split syzygy sequence recorded in the companion note,
R^op is derived equivalent to the partial mirror formed from C^op
and the same e. Apply the right-hand criterion to that partial mirror.

Under ordinary k-duality D:Db(C^op)->Db(C), the opposite Serre
functor becomes nu^(-1). Tensoring with the opposite localization
bimodule becomes the right adjoint K^R of tensoring with K. With
orders kept, the opposite return becomes

    D Q_op D = nu^(-1) K^R = nu^(-1) Q^R nu.         (2)

The opposite seed is nu_op^2(C^op e). Its dual is
nu^(-2)D(eC)=nu^(-1)(Ce), because D(eC)=nu(Ce).
Equation (2) therefore transforms the opposite vanishing into

    nu^(-1)(Q^R)^c(Ce)=0,

which is exactly the second line of (1). Standard derived
equivalence preserves the finiteness of each regular injective
dimension separately, as explained in the companion note.

## Matrix conventions

Let H be the matrix of the Euler form in the projective basis,
and let E0 be the coordinate-column inclusion for the selected
projectives. Put A0=E0^t H E0. Finite global dimension of C and eCe
makes H and A0 invertible over Q. Write

    S=H^(-1)H^t,
    K0=I-E0 A0^(-1)E0^t H,
    T=S K0.

These are respectively the Serre, localization and return matrices.
For an endomorphism U define its Euler adjoint by

    U*=H^(-1)U^t H.

Then Q^R has matrix G=T*. Direct multiplication gives

    S*=S^(-1),
    K0*=I-S E0 (A0^t)^(-1)E0^t H,
    K0 K0*=K0*,    K0* K0=K0.                       (3)

In particular

    T G T=T,       G T G=G,
    ker T=im E0,   ker G=im(S^2 E0).                (4)

The Euler necessary conditions of (1), for n=rank K0(C), are

    T^n S^2 E0=0,       G^n E0=0.                  (5)

They suffice to test eventual numerical vanishing because the
Fitting nilspace of a linear operator on an n-dimensional space
stabilizes by exponent n.

If one computes the second test by transposing H instead, the
opposite matrices obey

    S_op=S^(-1),
    T_op=S^(-2) G S^2,
    T_op^n S_op^2 E0=S^(-2)G^n E0.

Thus the opposite-matrix formulation is precisely the second test
in (5), not an additional condition.

## Linear algebra lemma proving numerical symmetry

Let F,G be endomorphisms of a finite-dimensional vector space such
that FGF=F and GFG=G. Assume their stable ranks agree:

    dim im(F^n)=dim im(G^n)

for all sufficiently large n. Then

    F^n ker G=0 eventually iff G^n ker F=0 eventually. (6)

Proof. Suppose the first vanishing holds. Let N be the Fitting
nilspace of F. Then ker G is contained in N. Since GFG=G,

    x-FGx belongs to ker G for every x.

For x in N, it follows that FGx lies in N. The equality F^(-1)(N)=N
therefore shows that G preserves N. On V/N, F is invertible, and
FG=Id modulo N, so G is also invertible there.

For every large m, the invertibility on V/N implies
ker(G^m) is contained in N. Consequently

    rank(G^m)=dim(V/N)+rank((G|N)^m).

But dim(V/N) is the stable rank of F and hence of G. Thus G|N is
nilpotent. Since ker F is contained in N, G eventually kills ker F.
Interchanging F and G proves the reverse implication.

Apply the lemma with F=T and G=T*. Equation (4) supplies the
generalized-inverse identities. The stable ranks agree because T*
is similar to T^t. Equations (4)--(6) prove equivalence of the two
numerical conditions (5), for every eligible C,e and, more generally,
for every invertible H,A0 with the displayed formulas.

This explains the lead agent's finite matrix probe without treating
that probe as an algebra classification. The lemma is all-dimensional
linear algebra; it does not identify nonzero derived objects with
their Euler classes and makes no actual-orbit symmetry assertion.
