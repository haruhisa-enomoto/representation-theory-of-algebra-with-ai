# Dimension caps do not split the first ordinary-projective tail

Date: 2026-10-24T04:23:01+09:00
Agent: /root/geometric_orientation; recorded by /root
Status: proved/agent for the new deductions, not independently audited or
owner-checked. The source construction in Claim 74 is used with its existing
constructing-agent provenance; it is not independently rechecked here.

## 1. What finite dimension closure supplies

Let A be a split basic finite-dimensional algebra over F_q, of dimension D
and finite global dimension d. For a finite full additive subcategory C
containing all projectives, put

    Gamma=End_A(M)^op,   B=e gr_rad(Gamma)e.

Then dim B=D. Use the strict filtered lifting construction in the companion
note [2026-10-24-042301-filtered-projective-lifts-and-the-rees-obstruction.md](2026-10-24-042301-filtered-projective-lifts-and-the-rees-obstruction.md). Starting from a
simple S_i, it lifts the minimal graded B-resolution through sequences

    0 -> K_(n+1) -> P_n -> K_n -> 0,
    gr K_n=Omega_B^n S_i,   K_0=S_i.

For D>=2 the uniform dimension bounds are

    dim K_n <= (D-1)^n,
    dim P_n <= D(D-1)^n.                            (1)

Indeed a minimal projective cover of a B-module Y uses at most dim Y
indecomposable projective summands, each of dimension at most D. Subtracting
dim Y from the cover dimension proves the inductive kernel bound. Internal
degrees and shifts do not enter this argument. If D=1 everything is
semisimple and no nonzero higher kernel occurs.

For a nonsplit basic algebra the same argument starts from
`s_i=dim_k S_i`, giving `dim K_n<=s_i(D-1)^n` and
`dim P_n<=D s_i(D-1)^n`. Since s_i<=D, the field-independent larger
bounds `D(D-1)^n` and `D^2(D-1)^n` suffice. The example below is split.

Let C_N contain every indecomposable A-module of dimension at most N. Over
F_q this has finitely many isomorphism classes. If

    N >= max{D,(D-1)^d},                            (2)

every underlying K_n for n<=d belongs to C_N, for the corner B constructed
from that very same C_N. This is a uniform statement, so there is no
circular choice of B in (2). Every later K_n is A-projective and also
belongs to C_N.

For a deliberately larger bound, set `R=D(D-1)^d` when D>=2. A cap N>=R
contains every module of dimension at most R, and therefore contains all
P_n and K_n through n=d, their submodules and quotients, and graphs of
all maps between them. Each such graph is isomorphic to its source, so
its dimension is at most R. For sums of at most h of these modules,
N>=hR similarly contains every subquotient and every graph whose source
is one of those sums. Fullness supplies all ordinary A-linear maps between
these objects.

These are valid finiteness statements. They do not imply a filtered
splitting. The next section exhibits failure at arbitrarily large N,
even though the corresponding corner has finite global dimension.

## 2. The capped example has global dimension exactly three

The Claim 74 source algebra, now denoted A, is the 15-dimensional algebra
over k=F_q with quiver

    d --z--> c --r_0,r_1,r_2--> 1 --a,b--> 2

and relations, with paths in traversal order,

    r_0 b=0,    r_1 b=r_2 a,
    z r_1=0,    z(r_0+r_2)=0.

The existing source proof establishes gldim A=2 and gives the following
modules over its old Kronecker subalgebra H on vertices 1,2:

    V=(0,k),      U=(k,k^2),
    dimvec M=(1,1),    dimvec N=(2,3).

V and U are the indecomposable H-projectives. The other A-projectives
P_c and P_d satisfy

    rad P_c=M direct_sum N,    rad P_d=X,
    0 -> U^2 -> P_c -> X -> 0,                     (3)

where X has dimensions one at c, one at 1, and zero at 2,d. The dimensions
of V,U,P_c,P_d are 1,3,8,3.

Let C_N be the full dimension cap for any N>=8 and let B_N be its graded
projective corner. The following exact conclusion strengthens the earlier
upper bound:

    gldim B_N=3,    pd_(B_N) S_d=3.                (4)

Only the previously constructed radical-depth facts are imported. Here is
the new deduction from them.

### 2.1. The two summands of rad P_c have separated vertex-1 degrees

Write F_C for projective evaluation of the intrinsic categorical radical.
The source note proves, for these caps,

    rad_C^2(-,U)=0,   rad_C^3(-,N)=0,
    F_C^3 M=M.                                    (5)

It also proves that the projective cover `q:U^2->N` is actually right
almost split in mod A. Therefore

    rad_C^2(U,N)=q rad_C(U,U^2)=0,

because End_A(U)=k. All maps U->N are radical, so the vertex-1 part of N#
is entirely in degree one. Since F_C^3 M=M, the one-dimensional vertex-1
part of M# lies in some degree ell>=3.

For a projective P whose radical belongs to C_N, the source factorization
formula is

    rad_C^r(-,P)=inclusion(rad_C^(r-1)(-,rad P)), r>=1.

Consequently the positive-degree radical of the graded projective P_c#
is the direct sum

    rad_(B_N) P_c# = M#<1> direct_sum N#<1>.        (6)

Its N component at vertex 1 lies in degree two, while its M component at
vertex 1 lies in degree ell+1>=4. They cannot have the same degree.

The corner of B_N on the old vertices 1,2 is H, with its arrows in degree
one. Indeed the old projective radical filtration on U is
`U superset V^2 superset 0`, and V is simple projective. Thus M# and N#
are ordinary H-modules with dimension vectors (1,1) and (2,3).
Neither is projective: a projective H-module has vector `(a,2a+b)` with
a,b nonnegative integers. Since H is hereditary, both have projective
dimension exactly one.

### 2.2. The graded X# has projective dimension two

Let B'_N be the corner on c,1,2. This is the one-point extension of H
whose new projective radical is (6). Old H-modules retain their projective
dimensions, since the old projectives stay projective. In particular

    pd_(B'_N) S_c=2.                              (7)

The graded module X# still has one-dimensional vertex spaces at c and 1
and zero elsewhere. Write alpha and beta for their respective degrees.
Consider the map from `P_c#<alpha>` generated by the c-component of X#.

If its image has zero vertex-1 component, then

    X# = S_c<alpha> direct_sum S_1<beta>,

so pd X#=2 by (7).

Otherwise this map is a graded projective cover of X#. Degree preservation
and the separation in Section 2.1 show that it cannot be nonzero on both
the M and N components of (6): X# has only one degree at vertex 1, and
zero vertex-2 space. Thus at least one of M# or N# is an entire direct
summand of its kernel. The kernel is supported at 1,2 and is an H-module.
The inactive summand is nonprojective over H, so this kernel has projective
dimension exactly one. It follows that pd X#=2 in this case as well.

This argument allows X# to split and allows a different projective cover;
it preserves no original indecomposable-label requirement.

### 2.3. The fourth simple has projective dimension three

Applying the same projective-radical formula to P_d gives

    rad_(B_N) P_d# = X#<1>.

The old vertices form B'_N, so their projectives stay projective under the
one-point extension at d. Hence

    pd_(B_N) S_d=1+pd_(B'_N) X#=3.

The other simple projective dimensions are at most two, proving (4).

## 3. All bounded ordinary witnesses can be present while splitting fails

Apply the lifting theorem to the minimal B_N-resolution of S_d. The source
has d=2, so K_2 is A-projective, whereas

    gr K_2=Omega_(B_N)^2 S_d

is not B_N-projective by (4). Therefore no strict filtered cover P_2->K_2
has a filtration-preserving A-linear section. Its ordinary A-linear
sections do exist.

Here the dimensions are smaller than the universal bound. The first
kernel has underlying module X of dimension two. If the c-component
generates X#, its next graded cover uses P_c# and K_2 is U^2. If it does
not, the cover uses P_c# together with one shifted U#, and K_2 is U^3.
To see the latter underlying decomposition, the ordinary map P_c->X is
already surjective; the extra map U->X lifts through it because U is
projective, so its addition contributes a split U summand to the kernel.
Thus dim K_2 is six or nine, and its indecomposable summands were already
present in every admissible cap.

More generally choose N>=R=15*14^2=2940 in Section 1. Then the cap contains
every underlying term and kernel through the splitting test at n=2,
every subquotient of each such module, and every graph of every ordinary
map between them. Enlarging to N>=hR does the same for sums of at most h
terms. Nevertheless (4) holds at every such cap, so the required filtered
section at K_2 still does not exist.

The presence of a graph does not fix this. For an ordinary section
`s:K_2->P_2`, its graph is an ordinary A-module isomorphic to K_2; both the
graph and the inverse of that isomorphism belong to the full category.
For s to be a filtered section, however, one needs

    s(G^r K_2) subset G^r P_2 for every r.           (8)

Equivalently, projection of the graph with its filtration induced from
`(K_2,G) direct_sum (P_2,G_P)` must be a strict filtered isomorphism to
`(K_2,G)`. The intrinsic categorical filtration on the ordinary graph is
not asserted to be this induced filtration. Ordinary fullness records
the maps and their compositions; it does not identify these two
filtrations. In this example (8) fails for every section, even though
every graph and every ordinary inverse is available.

## 4. What this settles and what remains open

The proposed bound on the first d underlying lifted kernels is valid and
uniform. All those kernels, their maps, and any fixed bounded collection
of ordinary graphs and subquotients can simultaneously lie in a finite
full cap. They do not force filtered splitting when ordinary projective
dimension first becomes zero. The example proves this at every cap, not
merely at one insufficient enlargement.

This does not refute eventual finite global dimension of sufficiently
large caps: the example terminates at step three. It also does not rule
out a new invariant that controls how many filtered-projective tail steps
remain. Such an invariant must use information beyond ordinary module
membership, ordinary splitting, and the presence of their bounded graphs.
An argument based on a graph must establish the induced-filtration
compatibility in (8), or another condition that gives the desired later
finite resolution. Finite-field finiteness by itself gives no decrease
or termination statement.

## 5. Source and scope

The imported source is
`threads/cartan-determinant-proof/notes/2026-10-24-032233-original-cover-strictness-fails-at-every-dimension-cap.md`:
Sections 2–3 construct A and (3), Section 4 proves the actual almost split
map q and the radical-depth bounds, Section 5 supplies F_C^3 M=M, and
Section 6 supplies the projective-radical factorization formula. The
earlier source records only gldim B_N<=3; equality (4) is the new
constructing deduction proved here.

## Canonical implications

The capped corners of Claim 74 have global dimension exactly three, even
though the source has global dimension two. Preserving the original global
dimension is therefore too strong, even after allowing new covers and
decomposed sharp objects. Bounded ordinary-module closure does not supply
the filtered splitting at the first ordinary-projective kernel. Eventual
finite global dimension remains possible, and occurs in this example.
No computation or data output is used.

## Entry-image refinement (same constructing agent)

For a finite-dimensional split basic algebra A over F_q, fix its
indecomposable projectives P_1,...,P_n and put

    I(A)={im f : f in Hom_A(P_i,P_j), 1<=i,j<=n}.

There are finitely many actual maps, hence finitely many image modules up
to isomorphism. Every image has dimension at most
`m=max_i dim P_i`. The full dimension cap C_N therefore contains I(A)
whenever N>=m. Adding indecomposable summands of these images to a full
additive category that already contains them changes neither the category
nor its graded projective corner.

Their presence is insufficient to force an induced-filtered
ordinary-projective tail kernel to have projective associated graded.

## A realized obstruction with all entry images already present

The preceding argument proves that the
Claim 74 algebra A has dimension 15 and global dimension two, while every
full dimension cap C_N for N>=8 has graded corner B_N with

    gldim B_N=3,    pd_(B_N) S_d=3.

The largest indecomposable A-projective has dimension eight. Thus every
one of these caps already contains the whole pool I(A). Nevertheless,
in the lifted minimal resolution of S_d, the second kernel K_2 is an
ordinary A-projective with

    K_2 ~= U^2 or U^3,
    pd_(B_N)(gr K_2)=1.

Consequently its strict filtered cover P_2->K_2 splits over A but admits
no filtration-preserving section. Adjoining every member of I(A) cannot
alter this example: they are all present before the proposed operation.
This refutes the implication from entry-image completeness to filtered
splitting, including after arbitrarily large full caps.

## The offending split matrix has only projective entry images

There is a stronger local fact. Both gr K_2 and its projective cover are
supported on the old Kronecker vertices. Thus P_2 is a direct sum of the
old projectives

    U=(k,k^2),    V=(0,k),

while K_2 is a sum of U's. For these indecomposables,

    End_A(U)=End_A(V)=k,
    Hom_A(U,V)=0,    Hom_A(V,U)=k^2.

The first equality is the usual projective endomorphism calculation for
the Kronecker quiver. For the second, the two arrow images span U_2, so
a map U->V must vanish. A nonzero map V->U is injective from the simple V.
Hence every matrix entry between copies of U and V has image either
zero, U, or V. In particular every entry image of the ordinary split
epimorphism P_2->K_2, and of any A-linear section, is already projective.
There is no missing nonprojective entry image in this nonsplit filtered
tail.

Factoring a nonzero entry through its image introduces no new object here.
For a U->U or V->V entry it merely factors an isomorphism; for V->U it
uses the existing simple projective V. Thus this factorization does not
force a new radical step that could supply the missing filtration
compatibility. That compatibility concerns the weighted direct sum and
its induced kernel filtration, rather than the isomorphism types of the
individual entry images.

## Scope

The failed implication is that adjoining all entry images, starting from
an arbitrary finite full category, forces its induced-filtered
projective tail to split. A specially chosen initial category may still
benefit from an entry-image enlargement. The example also does not
refute eventual finite global dimension: its resolution ends one step
later. It shows that finiteness and completeness of this pool provide
neither the asserted filtered splitting nor a decreasing invariant.
