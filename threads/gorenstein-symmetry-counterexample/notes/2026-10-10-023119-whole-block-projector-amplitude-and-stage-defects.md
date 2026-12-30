# Two specific obstructions to a direct whole-block simulator

Date: 2026-10-10T02:31:19+09:00
Agent: /root/cotilting_construction; assembled by /root
Status: proved/agent; not independently audited or owner-checked.
No new QPA computation or data file is used.

Use D=Db(A25-mod), B=thick(E,F,G), P={}^perp B, inclusion j:P->D,
right adjoint r, and Pi=j r=R_G R_F R_E. All tensor products and
adjunctions below are derived. The original exceptional Ext table and
the nonzero phantom are the existing source inputs, not re-audited here.
The companion note `2026-10-10-023119-ordinary1383-exceptional-block-and-self-return.md`
supplies an ordinary global-dimension-two model of B. It does not by
itself ordinary-realize the embedding of B or Pi.

## 1. Negative cohomology of the actual whole projector

Let P_i be an indecomposable projective A25-module, and put

    e_i=dim Hom(P_i,E), f_i=dim Hom(P_i,F), g_i=dim Hom(P_i,G).

These are the corresponding entries of the dimension vectors of E,F,G;
in particular e=(3,2,1). Write X1=R_E(P_i), X2=R_F(X1).
The first defining coevaluation triangle is

    X1 -> P_i -> E^(e_i) -> X1[1].

Thus X1 has no negative cohomology. Applying RHom(-,F) gives a triangle
whose first two terms have cohomology only in degrees2 and0. The map
between them is zero in D(k), so

    H^0 RHom(X1,F)=k^(f_i), H^1 RHom(X1,F)=k^(5e_i).

Likewise RHom(X1,G) has dimensions g_i in degree0 and31e_i in degree1.
The coevaluation target defining X2 therefore has cohomology only in
degrees-1 and0. The triangle

    X2 -> X1 -> F tensor D RHom(X1,F)

implies X2 has no negative cohomology. No splitting of this triangle
in D(A25) is asserted.

Applying RHom(-,G) to that triangle, its first coefficient term is

    RHom(X1,F) tensor RHom(F,G),

with cohomology in degrees2,3, while RHom(X1,G) is in degrees0,1.
The intervening map is zero in D(k). Consequently

    H^0 RHom(X2,G)=k^(g_i),
    H^1 RHom(X2,G)=k^(31e_i+7f_i),
    H^2 RHom(X2,G)=k^(35e_i).

The last right-mutation triangle is

    Pi(P_i) -> X2 -> G tensor D RHom(X2,G).

Since X2 has no negative cohomology, its long exact cohomology sequence
identifies the negative endpoint exactly:

    H^-1(Pi(P_i)) = G^(35e_i).                          (1)

In particular Pi(A25) has nonzero negative cohomology, of dimension
35*(3+2+1)*7=1470 in degree-1. This is an exact consequence of the
triangles; it does not replace them by split objects or discard their
evaluation maps.

## 2. The elementary radical-square-zero line cannot hide (1)

Consider the specific line simulator C_n with vertices0,...,n, arrows
i->i+1 and all length-two paths zero. Use the left-representation
convention, and let W be the right simple at vertex n. Its projective
resolution has the right projectives at vertices0,...,n in degrees
-n,...,0. The dual complex has cohomology only in degree n, equal to
the left simple S_0. Thus

    RHom_(C_n^op)(W,C_n)=S_0[-n].

For A_fun=W tensor_(C_n)- (with the A25 factor understood), its left
adjoint is A_fun^L(X)=S_0 tensor X[-n]. This is the endpoint used in
the familiar auxiliary-defect argument: if an ordinary diagram O has
the identity bimodule A25 at vertex0, and every other vertex bimodule
annihilates P under derived tensor, then J|P=S_0 tensor Id_P and
J^R(ker A_fun) is contained in B.

But this particular construction puts the identity at the first term
of the tensor complex. After undoing its global shift [n], its return
has ordinary bimodule terms only in degrees0,...,n. Evaluating at any
projective P_i yields no negative cohomology. It therefore cannot be
Pi, by (1).

Putting A25 at an interior vertex avoids that amplitude contradiction,
but then the displayed proof that J^R(ker A_fun) lies in B fails:
S_r tensor Id_P is not the left adjoint S_0 tensor Id_P[-n] when r>0.
This is a restriction on this specific sufficient-defect construction,
not an impossibility theorem for arbitrary finite auxiliary algebras,
ordinary bimodules, or block projectors.

## 3. Replacing three mutations by one block does not remove the Serre boundary

Let S be the ambient Serre functor and S_P the Serre functor of P.
Since S_P=r S j, the complete intrinsic return is

    V=Pi S Pi=j S_P r.                                  (2)

Both its intrinsic counit and unit tests terminate: r has a fully
faithful right adjoint r^R, and

    V V^R = j r=Pi,      V^R V=r^R r.

The respective actual counit/unit cones lie in ker(r)=B, which V
and V^R kill. The displayed identifications respect the adjunction
maps by the composite-adjunction triangle identities.

Nevertheless, retaining Pi, S, Pi as separate stages of an ordinary
cyclic construction retains their intermediate source components.
If the hypothetical block stage has its actual defect category B
(and controlled auxiliary defects in B), its right seed list includes

    Pi S(B),                                             (3)

and its left list includes

    Pi^R S^(-1)(B).                                      (4)

These are the same stage-defect transports as for an exceptional
mutation; the argument uses the actual projection triangles for the
admissible block. Such a construction still has both regular dimensions
infinite. Here is the proof of survival without any numerical test.

First, Pi S(B) is not the zero category. Otherwise S(B) would be
contained in B. For an admissible B this implies equality: the Serre
functor of B is the right projection of S restricted to B, which is
an autoequivalence and here agrees with that restriction. A Serre-
stable admissible component has identical left and right orthogonals,
so D would split as an orthogonal product of the two nonzero categories
B and P. This is impossible because A25 is connected (its center is k,
so it has no nontrivial central idempotent). Thus some object in (3)
is nonzero. It lies in P, and V|P=S_P is an autoequivalence. Every
forward power of V therefore preserves its nonzeroness.

For the reverse direction, Pi^R=r^R r has kernel B and image
B^perp. If (4) were zero, S^(-1)(B) would be contained in B;
the inverse-Serre analogue of the preceding argument gives the same
impossible orthogonal product. Thus (4) contains a nonzero object.
On B^perp=im(r^R), V^R is conjugate to S_P^(-1), hence conservative.
The reverse seed survives every adjoint power.

This excludes only a stagewise Pi--S--Pi realization with these actual
block defects. It does not exclude realizing the full return (2) in
one ordinary interface with a smaller additional defect. In fact the
difference between that interface and the separate stages is exactly
the constructive issue: the intrinsic tests in (2) are finite whereas
the transported intermediate defects (3),(4) are persistent.

## Remaining positive construction problem

The ordinary1383 model reduces the exceptional block to one explicit
ordinary smooth category. It does not yet furnish an ordinary auxiliary
factorization A_fun J of (2) for which both the exceptional-return
condition and the remaining objects J^R(ker A_fun) are controlled.
A general such factorization is still open; neither (1) nor the
stagewise argument proves its nonexistence. There is no finite regular
side or GSC counterexample established by these calculations.
