# Phantom coefficients: a compact reset and a finite ordinary encoding

Date: 2026-10-09T23:37:40+09:00
Agent: /root/regular_ext_construction
Status: proved/agent; not independently audited or owner-checked.

## Inputs and orientation

Work over k=Q. Use the recursive algebra R and its fixed isomorphism

```text
R = k times M_2(R)
```

from claim15. Use the graded algebra P with P_0=R and the compact graded
reset from claim25. These are inherited constructing-agent inputs.

For the coefficient, use the nonzero admissible phantom supplied by
/root/cotilting_construction in
[the phantom construction](2026-10-09-233740-phantom-projectors-and-two-serre-twist-boundaries.md). Precisely, A is the
ordinary 25-dimensional Liu--Shen algebra over Q, of global dimension
at most two, and

```text
j:mathcal P -> Perf(A),        r=j^R,
K_0(mathcal P)=0,              mathcal P != 0.
```

All A-modules here are left modules. The input note identifies the
phantom and its projection by an exceptional triple and finite mutation
cones. Its literature source is arXiv:2609.27191v1, `draft5.tex`, m=0.

Put G=jr(A). Choose a bounded finite projective A-module complex for G
and define

```text
E = End_A^dg(G)^op.
```

This is a finite-dimensional total dg algebra. It is non-acyclic, smooth
and proper, and Perf(E-left) is equivalent to mathcal P. The convention
with the opposite makes RHom_A(G,-) a left E-module functor. Under this
equivalence r(A) is the regular E-module. Thus the ordinary finite
ambient algebra A supplies a concrete finite dg coefficient model, even
though its multiplication table has not been calculated.

The smoothness and properness here are the standard admissible-subcategory
consequences included in the inherited phantom input. Only properness,
nonvanishing and K_0=0 are needed in the arguments below.

## 1. The phantom-valued source reset

Define the dg algebra S=R tensor_k E, with differential supplied by E.
The recursive isomorphism extends strictly to

```text
S = E times M_2(S).
```

Projection to the matrix factor and ordinary matrix Morita compression
define H_S on dg S-modules. Column inflation into that factor defines
G_S. These are mutually left and right adjoint. Their structure maps
are the same matrix-unit maps as over R, tensored with the E action.
In particular the actual counit is

```text
H_S G_S -> Id,
```

and is an isomorphism on all dg modules. The other composite is the
central-factor projection G_S H_S.

Both functors preserve perfect objects. H_S sends the regular S-module
to S². G_S sends the regular S-module to the matrix-column projective,
a direct summand of the regular S-module. Exactness and these generator
calculations prove preservation of shifts, finite cones and summands.
Thus H_S and G_S restrict to an actual compact adjunction on Perf(S).

Let Y_n be the finite coordinate projective R-module from claim15 and
put Z_n=Y_n tensor_k E. These are perfect S-modules: Y_n is an idempotent
summand of a finite free R-module. They are nonzero because E is
non-acyclic, and

```text
H_S Z_0=0,   H_S Z_(n+1)=Z_n,   G_S Z_n=Z_(n+1).
```

Consequently their exact H_S-lifetimes are n+1. Their derived Hom spaces
are zero between different coordinate indices, while the self-Hom dg
algebra is E^op in the left-module convention. Thus the infinite family
consists of orthogonal phantom coefficient categories, rather than
orthogonal exceptional objects.

The regular class vanishes intrinsically:

```text
[S]=0 in K_0(Perf S).
```

Indeed extension of scalars S tensor_E^L - takes the zero class [E] to
[S]. Similarly the compact functor Y_n tensor_k -:Perf(E)->Perf(S)
takes [E]=0 to [Z_n]=0 for each n. No assertion that the entire group
K_0(Perf S) vanishes is required or made. In particular the earlier
regular-class eigenvalue-two obstruction no longer detects this source.

## 2. The graded reset with phantom coefficients

Let P_E=P tensor_k E, retaining P's internal grading separately from
the cohomological grading of E. Let a take internal degree zero and
let I=P_E tensor_S^L -. The natural induction--coinduction identification
from claim25 extends to E-valued modules: its perfect pairings are finite
projective R-module maps, and are compatible with the commuting E action.
Hence I is both the left and right adjoint of a and aI=Id.

These functors preserve graded perfect objects. On graded free generators,
a(P_E<d>) is a finitely generated projective R-module tensored with E,
and I(S)=P_E. Define

```text
T_E=I H_S a,           T_E^R=I G_S a.
```

These are an actual compact adjoint pair on the category of graded
perfect P_E-modules. As in the reset calculation, T_E T_E^R=Ia, and
its counit is the induction counit Ia->Id. Applying a makes that map
the identity, so

```text
T_E(counit): T_E² T_E^R -> T_E
```

is an isomorphism. The objects F_n tensor_k E=I(Z_n) have exact lifetime
n+1 and are compact. Also [P_E]=[F_n tensor E]=0, by the same extension
of scalars argument from Perf(E).

This is a positive tensor-source theorem. It preserves the complete
adjunction, compactness and unbounded finite lifetimes, and removes the
regular Euler class inside the target category itself. It does not
identify this category with the perfect category of a finite ordinary
algebra.

## 3. A 150-dimensional ordinary source with zero global Euler image

Let C_6 be the four-arrow Kronecker algebra and M_6 its graded (P,C_6)
encoding bimodule from
[the finite linearization](2026-10-09-230958-finite-linearizations-and-integral-counit-obstruction.md):

```text
vertices 0,1; four arrows a,b,c,d:0->1;
M_6 e_0=M_6 e_1=P;
arrow maps are right multiplication by 1,u,v,t.
```

The functor M_6 tensor_C6^L - is completely specified by those maps.
For each n the source note constructs a finite two-term object X_n from
the affine-linear Higman matrix of 1-r_n and proves

```text
M_6 tensor_C6^L X_n = F_n direct-sum F_n[1].
```

Represent the phantom localization r by the perfect kernel

```text
U=RHom_A(G,A),             r=U tensor_A^L -,
```

with left E action by precomposition. This is a bounded complex of
finite right A-projectives, since G was chosen as a bounded complex of
finite left A-projectives. As a left E-module it is equivalent to E,
because r(A)=E. Its right A action retains the nonsplit projection data.

Now set

```text
D_150=C_6 tensor_k A,
L=(M_6 external-tensor U) tensor_D150^L -.
```

The source D_150 is an ordinary finite-dimensional algebra, of dimension
150 and global dimension at most three. The displayed kernel is an
actual compact-preserving functor

```text
L:Perf(D_150)->Perf(graded P_E).
```

Every vertex projective has image P tensor_k r(Ae_j), whose class is zero:
the functor P tensor_k - takes the zero Grothendieck group of Perf(E)
to the target group. Therefore L_* is identically zero. Nevertheless

```text
L(C_6e_i tensor_k A)=P_E != 0.
```

This meets the desired global Euler-invisibility condition on the finite
ordinary source, while retaining a nonzero regular image. The coefficient
is an admissible phantom localization, not a scalar vector complex.
In particular r itself cannot split as r_0 direct-sum r_0[1]: it is
essentially surjective onto a nonzero Hom-finite idempotent-complete
category, which has indecomposable objects, and such a split functor
could not produce an indecomposable nonzero object.

The actual finite witness objects are X_n tensor_k A. Their images are

```text
L(X_n tensor A)
 = (F_n tensor E) direct-sum (F_n tensor E)[1].
```

They have exact T_E-lifetime n+1. This produces a finite ordinary
encoding of the phantom-valued witnesses, with zero Euler image on every
projective. It does not tensor an already failed finite endofunctor with
a phantom projector, and does not claim that such a tensor would repair
its counit.

## 4. Exact interface for the next finite kernel

The remaining data are a perfect D_150-bimodule Q (or a kernel over a
staged finite enlargement), with:

1. A chain-level natural isomorphism LQ = T_E L on the required objects,
   preferably globally.
2. The actual intrinsic evaluation becoming an isomorphism after a
   uniform number of powers: Q^a cone(Q Q^R->D_150)=0.
3. Actual extinction of the localization remainders on the chosen
   witnesses. A sufficient precise condition is a fixed b with
   Q^(n+1+b)(X_n tensor A)=0 for every n.

The third condition does not follow from the first. A useful way to
prove it would be to place all Q^(n+1)(X_n tensor A) in a specified
subcategory of ker L uniformly killed by Q^b. The localized formula
then proves Q^n(X_n tensor A)!=0, while the extra condition bounds its
finite lifetime between n+1 and n+1+b.

The ordinary GSC realization still has the auxiliary evaluation condition
of claim11, being developed by the adjoint strand. This note does not
replace it by the intrinsic condition or by localized witness behavior.

## 5. The actual defect of a nonsplit cone coupling

Here is a direct formula for constructing and testing the missing
coupling. Work over a finite-dimensional finite-global-dimension base D.
Let U,V be perfect bimodule kernels and alpha:U->V a closed chain map.
Put Q=cone(alpha), so its two outer layers are U in degree -1 and V in
degree0. Write U^R,V^R for the actual right-adjoint kernels. The right
adjoint is represented by

```text
Q^R=[V^R --(-alpha^R)--> U^R],       outer degrees0,1.
```

Use perfect models and totalize with their internal differentials.
The evaluation cone C_Q=cone(Q Q^R->D) is represented by the following
three outer layers:

```text
degree -2:  U V^R
degree -1:  V V^R direct-sum U U^R
degree  0:  D direct-sum V U^R.
```

After harmless changes of signs on the outer summands, its differentials
are

```text
d_-2 = (alpha tensor 1, 1 tensor alpha^R),

d_-1 = [[epsilon_V,       -epsilon_U],
         [1 tensor alpha^R, -alpha tensor 1]].
```

The first row of d_-1 d_-2 is zero by the adjunction naturality identity
epsilon_V(alpha tensor1)=epsilon_U(1 tensor alpha^R). The second row
is zero because the maps act on separate tensor factors. This is the
actual evaluation map of the cone and its dual, not an isomorphism of
unlabelled objects. The precise finite-side test is Q^a C_Q=0.

If LU=0, then LQ=LV, so this construction preserves a desired forward
localized formula. Nevertheless U^R and both cross terms in C_Q can
remain nonzero. Those are the terms available for a genuine correction
of the adjunction defect. Setting alpha=0 merely splits the kernel and
does not provide this mechanism.

The next section identifies a tempting nonzero coupling that still fails,
and thus locates where these cross terms need to act.

## 6. A coupled unit-Euler kernel, and its exact remaining obstruction

Let C=C_44 and B_0 be the 88-dimensional section bimodule Q_44 from the
adjoint strand's note. Let J be the perfect A-bimodule of jr and let K
be its complementary kernel, with triangle

```text
J -> A -> K --delta[1]--> J[1],
delta:K[-1]->J.
```

The map delta is nonzero. Otherwise the diagonal A would split as J
direct-sum K in D(A^e). An idempotent of the diagonal lies in Z(A),
so J would be a nonzero ordinary central block of A. Its perfect category
has a nonzero free Grothendieck group, contradicting the phantom property.

There is a nonzero bimodule map f:C[-2]->B_0. Here is a finite exact
construction of its class, requiring no unbounded calculation. The
normalized bar resolution relative to the three vertex idempotents
has length two: there are no three composable radical factors in C.
Writing J_C=rad C, its Hom cochain dimensions into B_0 are

```text
degree0: 6,
degree1: 2*(6*12) + 29*58 = 1826,
degree2: 36*58 = 2088.
```

The counts use e_i B_0 e_j=(e_i C e_j)^2 and the 29-dimensional
length-two corner. Thus HH²(C,B_0) has dimension at least 262 already.
In fact HH⁰=0: an intertwiner C->B_0 must have diagonal scalar row
coefficients; the identity-labelled arrows make them constant across
vertices, and the u-arrow equation with Theta(u)=E_12 a forces both
coefficients to vanish. Hence the lower bound improves to 268.

To specify f without an arbitrary choice, fix the path bases from the
finite presentation, form the relative-bar coboundary matrix, and take
the first ordered basis vector of its 2088-dimensional degree-two
cochain space not in its column space. Every degree-two cochain is a
cocycle, and the dimension calculation guarantees this choice exists.
It supplies an actual finite chain map from the shifted bar resolution
of C. No claim that its large coefficient matrix has been computed is
made.

Over the ordinary algebra D_1100=C tensor_k A, form

```text
Q_c = cone(f external-tensor delta:
             C external-tensor K[-3] -> B_0 external-tensor J).
```

The tensor of the two nonzero classes is nonzero by the Hom Kunneth
formula over k for these perfect kernels. Thus this is a nonzero
extension coupling through the phantom projection triangle.

Its action on K_0(Perf D_1100) is the identity. Indeed J_*=0 and K_*=Id,
while

```text
[Q_c]=[B_0 external-tensor J]+[C external-tensor K[-2]].
```

The localization L_44=M_44 external-tensor r annihilates the first term
of the cone and identifies its second with the section lift. Consequently
L_44 Q_c = T_E L_44, including the forward arrow maps. This is an actual
perfect kernel with unit Euler action and the required global localized
formula, not just a cancellation of matrices.

It still cannot have eventual counit. Let

```text
rho=Id_C external-tensor r,
F=B_0 external-tensor Id_E.
```

Then rho Q_c=F rho because rho K=0. The compact localization rho has
a fully faithful right adjoint s with rho s=Id. Taking right mates gives
Q_c^R s=s F^R, and applying rho to the actual counit, then precomposing
with s, identifies

```text
rho (Q_c^a epsilon_Qc) s = F^a epsilon_F.
```

The cone on the right is the known nonzero C_44 counit defect tensored
with the diagonal E. It is nonzero by Kunneth, since E is non-acyclic.
Thus this explicit coupling fails the actual counit at every exponent,
despite its identity Euler action and correct global localized output.

The obstruction has a precise scope: a correction whose output is
annihilated already by rho cannot alter the descended failed section
functor. A possible correction must instead survive the phantom
localization rho and be killed only by the further M_44 localization,
or alter the descended functor itself. This calls for actual E-bimodule
extension data inside the phantom component, not just coupling through
its exceptional complement.

## Output of this construction stage

The positive outputs are the compact phantom-valued source adjunction,
its intrinsically zero regular class, and the 150-dimensional ordinary
encoding with zero Euler image on every projective and actual compact
witness objects. The cone formula states the next adjunction defect
exactly. The 1100-dimensional construction is a concrete test showing
that unit Euler action and nonzero coupling still need the stated
intrinsic check; it is excluded, not an active GSC candidate.

No algebra-engine computation is used in this construction.
