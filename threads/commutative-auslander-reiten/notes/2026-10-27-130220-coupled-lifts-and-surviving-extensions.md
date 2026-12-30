# Coupled cubic lifts of X61 and their surviving first extensions

Date: 2026-10-27 13:02:20 JST
Agent: /root/canonical_engineering; filtered obstruction by /root; promoted by /root

Computations use native qpa-rust 0.2.1 over GF(2). Ring tangent data: `/root/dg_realization`.
Filtered spectral-sequence obstruction and dilation argument: `/root`.
New proof arguments are `proved/agent`, without independent audit or owner
checking. Computed values have the exact finite scope specified below.

The input is the canonical cover R58=S29 plus D(S29) with quartic parameter
F*X1, and the changed cokernel module X61 from the tensor/subalgebra/socle
quotient construction. Its homogeneous Hilbert function is `(2,27,29,3)`.
The script reconstructs A30 and U31 from their saved presentation supports,
constructs the cover and cokernel through native QPA, and obtains homogeneous
bases by native image computations in the graded pieces. No paper source
is needed for these saved inputs.

The canonical S basis consists of 1, x1,...,x14, and x1*x1,...,x1*x14.
Its section p acts through the tensor pair `(p(A),partial_x1 p(A))`.
The dual basis element dual to s acts through `(0,b)`, where native QPA
solves the Frobenius equations `F(s'*b)=delta_s,s'`. Thus all 58 canonical
basis action matrices are available in an explicit homogeneous basis of X.
The canonical-ring quiver presentation checks these matrices as an R module.

## Exact coupled lift

The chosen ring tangent is the cubic functional dual to `x1^2*x2`.
Write its multiplication correction as mu, so the exact family is
`R_t=(R58, multiplication_0+t*mu)`. Its ring input and nongauge status
belong to the other constructing agent's calculation.

Consider every normalized module correction gamma of internal weight +1.
There are 2114 matrix entries: 1946 for the fourteen weight-one ring
elements and 168 for the 28 weight-two ring elements. The module identity
at first order is

    gamma_i*rho_j + rho_i*gamma_j + gamma_(i*j) = rho_(mu(i,j)).

Only the ordered weight-one input pairs can contribute. They give
14^2*2*3=1176 scalar equations from X0 to X3. Native QPA computes rank
1176 for the 2114-by-1176 coefficient map, with kernel dimension 938.
It is surjective. Therefore every possible right side in these weight
conditions has a solution, including every cubic canonical-ring direction.

Each solution supplies an exact family `rho_t=rho_0+t*gamma`. Products
gamma_i*gamma_j and the term gamma_(mu(i,j)) raise module weight by at
least four, and X has weights zero through three. They vanish. Thus no
unverified higher-order module equation remains.

One native preimage was selected for the `x1^2*x2` tangent. At t=1 the
native quotient/module constructors verify:

- ring dimension 58, radical layers `(1,15,27,14,1)`, socle dimension 1;
- module dimension 61, radical layers `(3,27,28,3)`, top 3, socle 4;
- the module is nonprojective and its first self-Ext has dimension 90.

For this fixed choice of gamma, simultaneous weight dilation identifies
all nonzero parameter fibers after field extension. Hence 90 is also its
generic first self-Ext dimension over GF(2)(t), by the lead agent's argument.
This particular calculation alone does not test the other 938 correction
parameters. The uniform obstruction below does cover them.

## Native graded Hom and gauge computations

Homogeneous maps of degree d were computed over the graded covering quiver.
Its vertices record module weights, and an arrow for every homogeneous
positive-weight R basis element records its action between the appropriate
weights. A source module and a shifted target module over this quiver have
as their ordinary Hom space exactly the homogeneous R maps of degree d:
commuting with every homogeneous basis action is precisely R-linearity.
Relations need not be added to the covering quiver for this Hom calculation.

For d from -3 through 3, native QPA gives

    dim Hom_R(X,X)_d = 0, 0, 0, 1, 41, 55, 6.

The space of arbitrary vector-space endomorphisms of degree one has
dimension `2*27+27*29+29*3=924`. Its commutator map to the 2114 module
correction entries has native rank 883, agreeing with `924-41`. The
program also checks natively that composing this gauge map with the
1176-equation boundary gives zero. Consequently

    dim Ext_R^1(X,X)_(internal weight +1) = 938-883 = 55.

## Uniform obstruction for filtered paired deformations

The following proof is due to `/root`, strengthened by the exact graded Hom values above. A [general version with complete convergence argument](2026-10-27-131022-first-ext-under-filtered-deformations.md) is recorded separately. Consider any associative ring and module deformation
whose corrections strictly increase the given weights and whose associated
graded pair is (R58,X61). The normalized bar cochains have internal weight
at most `3-n` in cohomological degree n: every radical input has weight at
least one, the module has minimum weight zero, and its maximum weight is
three. In particular Ext^2 has no internal component of weight at least two.

The filtered Hom/bar spectral sequence has E1 the graded Ext of the base
pair, with differential

    Ext^n_j -> Ext^(n+1)_(j+r),  r>=1.

Its filtration is finite in each cochain degree. Every differential leaving
the 55-dimensional Ext^1_1 lands in Ext^2 of weight at least two and is
zero. Incoming differentials could originate only in End of weights
`1-r<=0`. All negative components are zero. The weight-zero component is
one-dimensional and consists of the identity, which lifts to the identity
in every deformation and is therefore a permanent cycle. No incoming
differential can hit this piece either.

Thus every such paired deformation satisfies

    dim Ext^1(X_deformed,X_deformed) >= 55.

This excludes all cubic directions, all 938 choices of linear module
correction for a fixed direction, and arbitrary additional corrections of
higher positive weight with this associated graded pair. It does not
exclude modules with a different associated graded module or deformation
directions that do not increase these weights.

## Computation record

The [standalone program and manifest](../../../results/commutative-auslander-reiten/mixed-canonical-module.md) record the full-input certificate, generation and verification commands, field, conventions and hash. The native reconstruction and all numerical comparisons passed. A corrupted identity-action entry was rejected before Ext. The [ring deformation certificate](2026-10-27-130220-mixed-canonical-extensions.md) retains separate constructing provenance.
