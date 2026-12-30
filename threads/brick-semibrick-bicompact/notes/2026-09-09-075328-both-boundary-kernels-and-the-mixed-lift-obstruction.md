# Both boundary kernels and the mixed lift obstruction

Date: 2026-09-09T07:53:28+09:00
Agent: codex
Status: proved/agent; displayed examples also checked with QPA

## Results

Let A be finite-dimensional over an algebraically closed field, and let
D,U be lower and upper canonical labels of any torsion pair (T,F).
Suppose Hom_A(U,D)=k f with f nonzero. Define

    K_D=ker(f^*:Ext^1_A(D,D) -> Ext^1_A(U,D)),
    K_U=ker(f_*:Ext^1_A(U,U) -> Ext^1_A(U,D)).             (1)

If either kernel has dimension at least two, mod A has an infinite
semibrick. This applies whether f is monic or epic, with no compactness
or functorial-finiteness assumption. It strengthens the earlier test,
which controlled K_D for monic f and K_U for epic f.

There is a further test when f is monic and both kernels are nonzero.
For nonzero xi in K_D and zeta in K_U there is a well-defined secondary
obstruction

    omega(xi,zeta) in Ext^1_A(U,D).                       (2)

Its vanishing is equivalent to the existence of the compatible lift
specified below. If it vanishes, mod A has an infinite semibrick of
dimension vector 2 dimvec D-2 dimvec U. In particular this holds if
Ext^1_A(U,D)=0. Duality gives the epic version.

Thus, with no infinite semibrick, both kernels in (1) have dimension at
most one; when both are nonzero, their obstruction (2) must be nonzero.
That last possibility really occurs: an explicit tau-tilting-finite
algebra of dimension eleven realizes two one-dimensional kernels and a
nonzero obstruction. Both kernels being nonzero is therefore insufficient
to force an infinite semibrick.

All assertions are characteristic-free. Map expressions below use usual
right-to-left composition. Quiver products in the examples use traversal
order and the modules have right row actions.

## The first quotient controls the other kernel

Assume f is monic and put Z=D/f(U). Canonical orthogonality gives

    Hom(D,U)=0=Ext^1(D,U).

Consequently

    Hom(D,Z)=k pi,       End(Z)=k,       Hom(Z,U)=0,
    Ext^1(Z,U)=k delta,                                  (3)

where pi:D -> Z is the quotient and delta is the class of

    0 -> U --f--> D --pi--> Z -> 0.                       (4)

These follow from the Hom exact sequences; the first-quotient proof is
also in [Claim 123's note](2026-09-09-071910-approximation-relations-and-rigid-upper-labels.md).
Neither Z nor delta is zero. In particular, (4) cannot split because
D is a brick. Applying Hom(U,-) to (4) gives

    Hom(U,Z) = K_U.                                      (5)

Every nonzero h:U -> Z is monic or epic. Indeed, suppose h is neither.
Its image is a proper quotient of U and therefore belongs to T. Its
preimage W in D is a proper submodule of D and therefore belongs to F.
Since U is simple in beta(F), the cokernel of its inclusion into W
belongs to F, by the defining condition of beta(F). That cokernel is
im h, so im h lies in T intersect F and is zero, a contradiction.

There are two injective connecting maps

    Hom(U,Z) -> Ext^1(U,U),       h |-> h^*delta,
    Hom(U,Z) -> Ext^1(Z,Z),       h |-> h_*delta.           (6)

For the first, Hom(U,D)=k f maps to zero in Hom(U,Z). For the second,
Hom(D,Z)=k pi restricts to zero on U. Exactness proves both injections.
Thus any nonzero h gives an injective pullback and an injective pushout
on the one-dimensional space Ext^1(Z,U).

If dim K_U>=2, choose a projective line in Hom(U,Z). Every nonzero map
has the same monic or epic type, since U and Z are nonisomorphic bricks
of fixed dimensions. The Yoneda-injective morphism-pencil criterion
(Claim 34) supplies the required infinite semibrick. This is the new
monic-boundary bound on K_U. The epic-boundary bound on K_D follows by
duality.

## The other two cases need no length-heart hypothesis

For completeness, the existing monic test on K_D works at any torsion
class. For independent nonzero projective classes xi in K_D, take
nonsplit sequences

    0 -> D -> E_xi --p_xi--> D -> 0.

Since f^*xi=0, f lifts to g_xi:U -> E_xi with p_xi g_xi=f. The lift is
monic. Put C_xi=coker g_xi. One has Hom(C_xi,D)=0: the line
Hom(E_xi,D)=k p_xi restricts injectively to Hom(U,D).

A map C_xi -> C_eta lifts uniquely to a map E_xi -> E_eta, since
Hom(E_xi,U)=Ext^1(E_xi,U)=0. It induces a scalar b on the copies of U.
If b=0, it factors through a map C_xi -> E_eta, which is zero because
E_eta is D-filtered and Hom(C_xi,D)=0. Otherwise its scalar on the top
D is b, and its scalar c on the socle D must satisfy c xi=b eta.
Distinct projective classes admit no such map. For equal classes the
same zero-scalar argument makes every endomorphism scalar.

The C_xi thus form an infinite semibrick of dimension vector
2 dimvec D-dimvec U. Duality proves the epic test on K_U. Together
with (5)--(6), this proves the full assertion about both kernels in (1).

## The secondary obstruction

Keep f monic and choose nonzero xi in K_D and zeta in K_U, represented by

    0 -> D --j_D--> E_D --p_D--> D -> 0,
    0 -> U --j_U--> E_U --p_U--> U -> 0.                  (7)

The equality f_*zeta=0 supplies h:E_U -> D with h j_U=f. The class
h^*xi restricts to f^*xi=0 along j_U. The exact sequence of the second
row of (7) therefore puts it in the image of

    p_U^*:Ext^1(U,D) -> Ext^1(E_U,D).

This map is injective: its preceding connecting map sends Hom(U,D)=k f
to k(f_*zeta)=0. Hence there is a unique omega satisfying

    p_U^*omega=h^*xi.                                    (8)

Changing h adds a scalar multiple of f p_U, whose pullback on xi is
p_U^*f^*xi=0. Thus (8) is independent of that choice. Isomorphisms of
the representing extensions give the same class in Ext^1(U,D).

The obstruction vanishes exactly when h lifts to H:E_U -> E_D with
p_D H=h. Equivalently, it vanishes exactly when there is H satisfying

    p_D H j_U=f.                                        (9)

One implication uses this particular h; for the converse, p_D H is
another permissible choice of h, and the independence just proved applies.

## A compatible lift is monic

Suppose (9) holds, and put I=im H. The canonical wide categories are
closed under T-subobjects and F-quotients respectively. Thus the torsion
part tI is a D-filtered subobject of E_D, and I/tI is a U-filtered
quotient of E_U. Here we also use that Filt(D) and Filt(U) are the
respective Serre subcategories generated by their canonical simples.

Since dim E_U=2 dim U<2 dim D=dim E_D, I is proper. The nonsplit
length-two D-extension E_D is uniserial in Filt(D), so if tI is nonzero
it equals j_D(D). The map p_D H then factors through I/tI and is
nonzero on j_U(U), by (9). In particular I/tI is nonzero. The kernel
of the surjection E_U -> I/tI is a nonzero proper U-filtered subobject
of E_U: it maps onto tI. It must be j_U(U), since E_U is a nonsplit
length-two U-extension. But this would put H j_U inside j_D(D),
contradicting (9).

Therefore tI=0. Now I is U-filtered and E_U -> I is a morphism in the
wide category Filt(U). Any nonzero kernel would contain j_U(U), again
contradicting (9). Thus H is monic.

## The mixed pencil

Put r_D=j_D p_D and r_U=j_U p_U. The two endomorphism rings in (7) are

    End(E_D)=k 1 + k r_D,       End(E_U)=k 1 + k r_U,
    r_D^2=r_U^2=0.

The four maps

    H,       r_D H,       H r_U,       r_D H r_U           (10)

are linearly independent. Apply p_D(-)j_U first to isolate the
coefficient of H, then p_D(-) to isolate that of H r_U, and then (-)j_U
to isolate that of r_D H. The last map is j_D f p_U and is nonzero.
A filtration bound gives dim Hom(E_U,E_D)<=4, so (10) is a basis.

For lambda in k define H_lambda=H+lambda r_D H r_U and
C_lambda=coker H_lambda. Each H_lambda still satisfies (9), hence is
monic. Also

    Hom(E_D,E_U)=0=Ext^1(E_D,E_U)

by canonical orthogonality and induction on the two filtrations.
Consequently maps C_lambda -> C_mu correspond exactly to pairs of
endomorphisms of E_D and E_U satisfying

    (a+b r_D) H_lambda = H_mu(c+d r_U).

In the basis (10) these equations say

    a=c,       b=d=0,       a(lambda-mu)=0.

The C_lambda are therefore pairwise Hom-orthogonal bricks. Their dimension
vector is 2 dimvec D-2 dimvec U, proving the mixed-lift test.

## An eight-dimensional compatible example

Use vertices s,t, loops y at s and x at t, an arrow a:s -> t, and
relations x^2=y^2=0. The resulting algebra has dimension eight. Put
U=S_t and let D have dimensions (1,2), y=0, x the size-two nilpotent
Jordan block, and a selecting its top.

These are canonical labels for T=Fac(P_s) and F=mod k[x]/(x^2) supported
at t. Indeed, T consists of modules with target generated by the images
of a and ax. For a map from such a module to D, the induced maps a,ax
still generate its kernel, because their images in D are a basis.
Hence D lies in alpha(T); all its proper submodules lie in F, making
it simple there. The upper label of F is U.

The category Filt(D) is mod k[y]/(y^2): its objects have the map
from two copies of the source, given by a and ax, invertible onto the
target. Thus dim Ext^1(D,D)=1. Also dim Ext^1(U,U)=1, whereas
Ext^1(U,D)=0 because the target part of D is the injective regular
k[x]/(x^2)-module. Both kernels in (1) are consequently one-dimensional
and omega=0.

In (7), take E_U supported at t with one size-two x-block. Take E_D with
dimensions (2,4), y a size-two block at s, x two size-two blocks at t,
and a selecting the two x-tops e_0,e_2. The subobject D is the second
block. The maps H_lambda at t have rows

    (1,0,0,lambda),       (0,1,0,0).

They give the mixed semibrick above, of dimension vector (2,2), for all
lambda in k. The displayed construction requires no division by 2.

## An eleven-dimensional finite example with nonzero obstruction

Take vertices v,w, a loop y at v, arrows a:v -> w and b:w -> v, and

    y^2=0,       ya=0,       aba=0.                      (11)

The algebra has dimension eleven. It is the opposite of the quotient of
the 13-dimensional A_2 in
[the earlier classification](2026-09-09-060303-quotient-tests-and-a-length-four-finite-boundary.md)
by the additional relation bab=0. That classification proves A_2
tau-tilting finite. Quotient inflation and duality preserve brick
finiteness, so (11) is tau-tilting finite over every algebraically closed
field. No finiteness conclusion is being inferred from a finite census.

Let U=S_v and define D with dimensions (2,1), y a size-two block,
b selecting its top, and a=0. The labels are canonical for
T=Fac(P_w), whose objects satisfy V=im b+im by, and F supported at v.
The same kernel argument using b,by puts D in alpha(T), with all proper
submodules in F. Also beta(F) has unique simple U.

An object of Filt(D) is identified by the isomorphism (b,by):W direct-sum
W -> V. In these coordinates y moves the first copy to the second,
a kills the second copy and is specified by an endomorphism z of W
on the first, and aba=0 says z^2=0. Hence Filt(D) is mod k[z]/(z^2).
In particular dim Ext^1(D,D)=1, and dim Ext^1(U,U)=1 from y.

For E_U take the size-two y-block supported at v. For E_D take dimensions
(4,2), two y-blocks on e_0,e_1 and e_2,e_3, b selecting e_0,e_2 from
the w-basis q_0,q_1, and

    a(e_0)=q_1,       a(e_1)=a(e_2)=a(e_3)=0.             (12)

The second blocks give the subobject D, and the first blocks give the
quotient D. This is the nonsplit generator xi. The map U -> E_D selects
e_1 and lifts f:U -> D, while the inclusion E_U -> D on the v-space
extends f on soc(E_U). Thus f^*xi=0=f_*zeta, so both kernels in (1)
are one-dimensional.

Nevertheless (9) has no solution. Any H:E_U -> E_D must have its image
in ker a because E_U is supported at v. By (12), its image on a top
generator has zero e_0 coefficient. Commutation with y then makes the
image on the socle a multiple of e_3, which dies under p_D. Therefore
p_D H j_U=0 for every H, and omega is nonzero.

One can also calculate its target space exactly. The radical of P_v is
U direct-sum D, generated respectively by y and a. Restriction from
Hom(P_v,D) to Hom(U direct-sum D,D)=k direct-sum k has image the first
summand: D has a=0. Hence dim Ext^1(U,D)=1, and omega spans this line.
This realizes the surviving secondary obstruction inside a
tau-tilting-finite algebra.

## Evidence and campaign consequence

The canonical-label properties used above have exact source locators in
[the approximation note](2026-09-08-082053-canonical-wide-approximations.md):
Barnard–Hanson, arXiv:2010.08645v3, source lines 473–513, and
Marks–Stovicek, arXiv:1503.04639v2, source lines 183–205. The relevant
Barnard–Hanson definitions were checked again for the present proof.
The morphism-pencil theorem is
[Claim 34](2026-09-05-115621-morphism-pencils-and-yoneda-injectivity.md).

The exact finite audit command is

```text
uv run python experiments/brick-semibrick-bicompact/verify_mixed_boundary_self_extensions.py --output data/brick-semibrick-bicompact/2026-09-09-mixed-boundary-self-extensions.json
```

The [program](../../../experiments/brick-semibrick-bicompact/verify_mixed_boundary_self_extensions.py)
uses QPA's Python binding, package qpa-rust 0.1.0, right row modules,
and traversal products, over GF(2) and GF(5). It checks the algebra
dimensions, the displayed Hom and Ext dimensions, the lifts killing both
extension classes, the rank of H |-> p_D H j_U, the mixed-family Hom
matrix at lambda=0,1, and Omega(U)=U direct-sum D in the finite example.
All checks passed; the
JSON certificate
records this finite scope. The proofs above supply all characteristics,
the infinite parameter family, and tau-tilting finiteness in (11).

The nonrigid obstruction left by Claim 123 is now at most
one-dimensional, rather than an arbitrary kernel. If both killed
self-extension directions persist, the additional obstruction (2) must
also persist. Its nonvanishing is not itself an infinite-semibrick
criterion, as (11) shows. No infinite-chain termination or full-scope
resolution of a campaign target is established here.

There is a direct rank-two chain consequence. In the notation of Claim 38,
the adjacent approximation targets in Filt(D) and Filt(U) have lengths
greater than one exactly when K_D and K_U, respectively, are nonzero.
The first equivalence is the loop-kernel calculation in
[the original iterated-extension note](2026-08-11-041804-iterated-extension-pencils.md),
and the second is its dual for the universal right approximation of D.
Thus two adjacent exchange coefficients greater than one in a surviving
chain force a nonzero secondary class, and in particular Ext^1(U,D)!=0.
This conclusion uses the full approximation sequences on the chain,
not arbitrary self-extending bricks.
