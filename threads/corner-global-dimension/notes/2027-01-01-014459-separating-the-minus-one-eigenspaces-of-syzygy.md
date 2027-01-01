# Separating the minus-one eigenspaces of syzygy

Date: 2027-01-01T01:44:59+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let R=eBe over any field with gl.dim B≤2. We give a test for the sharp
bound on self-orthogonal summands which, once the corner hypothesis is
known, uses only R.

List the nonprojective indecomposable summands of all second syzygies,
up to isomorphism. This is a finite list by the [projective-kernel
argument](2026-12-31-194848-what-the-singularity-category-detects-at-corner-dimension-two.md#bounds-from-the-number-of-complementary-simples).
Let E be the rational vector space with this list as basis. Use minimal
syzygies and write S for the linear map sending a basis member to the
multiplicity vector of its syzygy, omitting projectives. The new types
belong to the list by additivity of projective covers. For a subset F
closed under taking all successors in this graph, also write F for its
coordinate subspace.

Let M=⊕ᵢMᵢ be basic self-orthogonal, n=n(R) and h=|M|−n>0. Take F
to be the list occurring in the syzygies of M of orders at least two.
Let G be the list of those X with Ext_R^{>0}(X,M)=0. Then F⊆G are
successor-closed, and

    dim ker(1+S on F) ≥ h,       dim ker(1+S on E/G) ≥ h.

In fact the vectors of Ω²Mᵢ span dimension at least h in F/(1+S)F.
The analogous assertions hold for cosyzygies and Ext_R^{>0}(M,−).

In particular, if m and m' denote the algebraic multiplicities of −1
for the two operators, then

    |M| ≤ n + floor(min(m,m')/2).

The sharp bound holds if on either side at most one strongly connected
component of the graph has −1 as an eigenvalue of its diagonal block.
This criterion allows arbitrary multiplicity in that component.

## Proof

Let C be the positive left Ext-perpendicular of M. Set K=K₀(C)⊗ℚ
using its inherited exact structure, and let P be the span in K of the
R-projectives. Write a=dim(K/P) and c=n−rank of the ordinary composition
vectors of C.

We first show that the classes of the Mᵢ span dimension at least h in
K/P and that c≥h. Use the notation and inputs of [the two orthogonality
conditions](2027-01-01-005206-two-orthogonality-conditions-for-corner-summands.md#the-two-restrictions).
In detail, retain in B the projective types whose restrictions lie in C,
giving the intermediate corner Γ with g extra simples. Its rational
perfect group H contains the independent classes of the coinductions
Nᵢ=Hom_R(Γe,Mᵢ). Let A be their span and U the span of the g Γ-simples
killed at e. These are perfect classes, with χ(U,A)=0 for the Euler
pairing χ of Γ on H. By the [exact group
calculation](2026-12-31-194250-resolving-subcategories-of-level-two-corners.md#the-exact-group),
K=H/U has dimension n, and Nᵢ maps to [Mᵢ]. Let P₀⊂H be the span of the
n retained projective classes from e. Its image is P.

The left radical of χ restricted to U is U∩P₀, since pairing against
the g simples reads the complementary projective coefficients with
nonzero weights. This intersection has dimension a. The right radical
therefore also has dimension a. It contains A∩U, so the Mᵢ span dimension
at least n+h−a in K. Subtracting dim P=n−a proves the first claim.

At least h independent elements z of U have χ(z,H)=0, because the map
from U to the dual of H takes values in the annihilator of A of dimension
g−h. Each such z belongs to P₀. Express z in the retained projective basis,
and let p be the corresponding rational combination of R-projectives.
The functional Y↦dim Hom_R(p,Y), extended by linearity in p, annihilates
all ordinary classes of C. Indeed X in C lifts to X⊗_R eΓ of finite
projective dimension by the exact group calculation. Pairing z against
this lift gives precisely the stated Hom dimension, which vanishes.
The functionals are independent on ordinary classes, by evaluation at
the simple modules. Hence c≥h.

For the first syzygy inequality, send X in F to its class in K/P. This
is defined since F⊆G, and it annihilates (1+S)F by the projective-cover
sequences. In this quotient the second syzygies of Mᵢ have the same
classes as the Mᵢ. The preceding dimension estimate proves the assertion
on the vectors and hence the kernel inequality by rank-nullity.

For the second inequality take all c independent ordinary class
functionals vanishing on C. They vanish on projectives and therefore
satisfy λ(ΩY)=−λ(Y) on every module. Their restrictions to E annihilate
G and (1+S)E. These restrictions stay independent since
λ(Ω²Y)=λ(Y), in particular on the ordinary simples. This proves the
second inequality, with c in place of h.

Duality over the field gives the assertions on cosyzygies, since the
opposite algebra is also such a corner. The algebraic multiplicity bound
follows by factoring the characteristic polynomial along F⊆G⊆E. Each
successor-closed subset is a union of strongly connected components, so
the two nonzero multiplicities occur in separate components.

## A test using both sides

Form the two graphs just described, and between them put a mark on (X,Y)
if Ext_R¹(X,Y)≠0, with X a second syzygy type and Y a second cosyzygy
type. A positive excess requires a component on each side with eigenvalue
−1 such that **no mark** joins their two successor closures. Indeed one
can take components inside the two actual lists for M. Every such pair
of summands has vanishing first Ext by shifting both arguments back to
M. Thus the sharp bound holds if every candidate pair of components
has a mark between its two successor closures.

More quantitatively one can range over pairs of successor-closed subsets
without any mark between them. On each side take the nullities of
1+S on the chosen subset and on its quotient in the full space. The
largest possible minimum of these four nullities bounds the excess.
For the actual lists the quotient still maps onto the quotient by G
on each side, so its cokernel of 1+S has at least the asserted dimension.

## Canonical implications

For CGD-020 this gives the sharp bound from a single strongly connected
component carrying −1 on either side, or from the two-sided Ext test.
The eigenvalue bound and the quotient tests give necessary conditions
on an arbitrary excess. The unrestricted case remains open.
