# Socle quotients through the action on the top

Date: 2026-09-10T19:41:26+09:00
Agent: GPT-6
Status: proved/agent

## Statement

Let C be a split basic finite-dimensional k-algebra, J = rad C, and
J^n = 0. Fix primitive idempotents e_x,e_y in a complete orthogonal set;
x=y is allowed. Suppose s,t in e_x J e_y are linearly independent and

    Js = sJ = Jt = tJ = 0.

Let T=(V,W;a,b), with a,b:V -> W, be a Kronecker representation over k,
with arbitrary dimensions, W nonzero, and ker a intersect ker b = 0. Set
S_x = Ce_x/J e_x and P_T = Ce_y tensor_k W. If v_x is the image of e_x
in S_x, define

    f_T: S_x tensor_k V -> P_T,
    f_T(v_x tensor v) = s tensor a(v) + t tensor b(v),
    M_T = coker f_T.

Then there is a split surjective k-algebra homomorphism

    R_T: End_C(M_T) -> End_K(T).

Its kernel consists exactly of the endomorphisms rho with
rho(M_T) contained in J M_T, and this kernel has nth power zero.
The splitting sends a Kronecker endomorphism (g,h) to the map induced on
the cokernel by 1 tensor h on P_T.

Consequently:

- End_C(M_T)/rad End_C(M_T) is isomorphic to
  End_K(T)/rad End_K(T).
- M_T is indecomposable if and only if T is indecomposable.
- If End_K(T)=k, then End_C(M_T)/rad End_C(M_T)=k and
  (rad End_C(M_T))^n=0.
- If dim_k W is an infinite cardinal kappa, then dim_k M_T=kappa.

Here End_K means endomorphisms in the category of quiver representations.
The result holds over any field with the stated split-basic hypothesis.

The split surjection extends to morphisms between different representations:
for T,T' as above, Hom_C(M_T,M_T') maps onto Hom_K(T,T'), compatibly
with composition, and the kernel consists of maps into J M_T'. These kernels
form an ideal whose products of n composable maps vanish.

## 1. The module and its top

Since C is split basic, S_x is one-dimensional. For c in C, write
c e_x = lambda_x(c)e_x + j_x with j_x in J e_x. Then
c s = lambda_x(c)s and c t = lambda_x(c)t, because Js=Jt=0.
This proves C-linearity of f_T.

Apply linear functionals on Ce_y separating s and t to f_T(v_x tensor v).
If its image is zero, then a(v)=b(v)=0, hence v=0. Thus f_T is injective.
Since s,t lie in J, its image lies in J P_T. Writing q_T:P_T -> M_T
for the quotient, we therefore have

    M_T/JM_T = P_T/(JP_T + im f_T)
              = P_T/JP_T = S_y tensor_k W.

In particular the map induced by q_T on tops is an isomorphism. A separate
proof that q_T is a projective cover is unnecessary: the top equality
follows from im f_T contained in JP_T, and the lifting below uses only
that P_T is projective and q_T is surjective. P_T is a direct sum of
copies of the projective module Ce_y.

If dim W=kappa is infinite, the displayed top has dimension kappa, while
P_T has dimension (dim Ce_y)kappa=kappa. Hence

    kappa <= dim M_T <= dim P_T = kappa.

## 2. Extracting a Kronecker morphism from the action on the top

Let T'=(V',W';a',b') satisfy the same joint-kernel condition, and let
rho:M_T -> M_T' be a C-homomorphism. Its action on the top is, under the
identifications above, 1 tensor h for a unique linear map h:W -> W'.
This is because S_y is one-dimensional over k. In particular h depends
only on rho; no lift has yet been chosen.

Projectivity gives a lift sigma:P_T -> P_T' with
q_T' sigma = rho q_T. The induced map of sigma on tops is 1 tensor h.
For w in W it follows that

    sigma(e_y tensor w) = e_y tensor h(w) + u(w),
    u(w) in e_y J e_y tensor_k W'.

Indeed, C-linearity puts sigma(e_y tensor w) in e_y P_T'. The equality
of top maps puts its difference from e_y tensor h(w) in JP_T', and

    e_y(JP_T') = e_y J e_y tensor_k W'.

Multiplication on the left by s or t kills u(w), since sJ=tJ=0. Therefore

    sigma(s tensor w) = s tensor h(w),
    sigma(t tensor w) = t tensor h(w).

This uses no basis of W and no infinite matrix description.

The lifting equation implies sigma(im f_T) is contained in im f_T'.
Since f_T' is injective, there is a unique linear map g:V -> V' such that

    sigma f_T = f_T' (1 tensor g).

The preceding formulas and independence of s,t give

    h a = a' g,    h b = b' g.

Thus (g,h) is a Kronecker morphism T -> T'. Moreover, g is determined by
h: if g_1,g_2 have these equations, their difference has image in
ker a' intersect ker b' = 0. Hence (g,h) is independent of the lift.
We define R(rho)=(g,h).

## 3. Splitting and the nilpotent kernel

Taking induced maps on tops respects addition, scalars, identities, and
composition. Since a Kronecker morphism into T' is determined by its
W-component h, the same statements hold for R. In particular R_T on
endomorphisms is a k-algebra homomorphism. This proves multiplicativity
without comparing products of lifts.

Conversely, for any Kronecker morphism (g,h):T -> T', the identity

    (1 tensor h) f_T = f_T' (1 tensor g)

shows that 1 tensor h induces a C-homomorphism F(g,h):M_T -> M_T'.
These maps respect identities and composition, and R(F(g,h))=(g,h).
Thus R is split surjective on every Hom space, with a functorial splitting.
Including the zero representation, with M_0=0, makes F a faithful additive
functor on the category of Kronecker representations with zero joint kernel.

Let N(T,T')=ker R on Hom_C(M_T,M_T'). The uniqueness of g from h gives

    rho in N(T,T')  iff  h=0  iff  rho(M_T) is contained in JM_T'.

These kernels form an ideal: composition with any C-homomorphism on either
side preserves this condition. For rho in N(T,T'), C-linearity gives

    rho(J^j M_T) is contained in J^(j+1) M_T'   for every j>=0.

A product of n composable maps from N therefore has image in J^n times
its target and is zero. For a fixed T this gives the asserted nilpotent
ideal N_T in E=End_C(M_T) and the split quotient E/N_T=End_K(T).

A nilpotent ideal lies in the Jacobson radical: for x in N_T and y in E,
1-yx is invertible by a finite geometric sum. Since N_T is contained in
rad E, the quotient formula for the radical gives

    (rad E)/N_T = rad(E/N_T).

This proves the radical-quotient assertion and the bound when End_K(T)=k.

Finally, the splitting carries any nontrivial idempotent of End_K(T) to a
nontrivial idempotent of E. Conversely, if an idempotent e in E has image
0 or 1 in E/N_T, then e or 1-e is a nilpotent idempotent, hence zero.
Thus E has a nontrivial idempotent exactly when End_K(T) does, proving the
indecomposability equivalence. The Hom-space retraction also shows that F
reflects isomorphisms: R sends the inverse of an isomorphism between M_T
and M_T' to an inverse Kronecker morphism.

## 4. The shorter brick argument

For the large-indecomposable proof, only the case End_K(T)=k is needed.
The preceding proof then reduces to the following sequence:

1. Construct M_T and identify its top with S_y tensor W.
2. Start with the algebra map End_C(M_T) -> End_k(W) induced on the top.
3. Lift one endomorphism to P_T and use sJ=tJ=0 to obtain a Kronecker
   endomorphism (g,h). Brickness forces h to be scalar.
4. The kernel maps M_T into JM_T, so its nth power is zero.

This removes the separate projective-cover verification, the basis and
column-finite matrix calculation, the named scalar component of a lift,
and the separate linearity and multiplicativity calculations. The actual
module, field hypotheses and Loewy-length bound are unchanged.

A Kronecker brick with W nonzero automatically has zero joint kernel:
if 0 != K_0 = ker a intersect ker b, choose a nonzero linear map V -> K_0.
Together with the zero map on W it is a nonzero nonscalar Kronecker
endomorphism, a contradiction. Thus the existing large Kronecker bricks
satisfy the theorem's hypothesis. Their existence remains the previously
audited Göbel–Simson input GS99 in [SOURCES](../SOURCES.md).

## Evidence and canonical implications

This is an agent proof, not owner-checked; no novelty claim is made. All
arguments above allow infinite-dimensional V,W. No computation or new
literature claim is used. The manuscript and its writing state are unchanged.

The note supplies a shorter non-distributive-case proof for Claim 1 and a
reusable split endomorphism extension, recorded separately in the claim
catalog. It supplements the original construction in
[the full proof](2026-09-06-095743-large-indecomposables-by-coverings.md).
