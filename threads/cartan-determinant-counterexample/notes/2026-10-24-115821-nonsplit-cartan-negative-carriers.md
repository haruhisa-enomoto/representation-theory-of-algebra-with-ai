# Transferring cancellation mechanisms to a Cartan-negative extension

Date: 2026-10-24T11:58:21+09:00
Agent: /root/field_reductions; record prepared by /root
Status: proved/agent for the constructions, dimensions, Cartan determinants,
and stated obstructions. Global dimension of the final 33-dimensional
candidate is unresolved. No independent audit or computation is claimed.
Field: arbitrary. Products of paths are in traversal order. Modules used
to record Cartan rows are right modules, so C(i,j)=dim e_i A e_j.

## 1. What transfers from the ARC and FDC constructions

The source mechanisms used here are the following recorded results, taken
with their existing provenance, without independently rechecking them.

* The FDC construction realizes a selector as an actual derived tensor
  functor F=X tensor_D^L -, and uses finite extinction of F on selected
  modules. The split extension D semidirect X has a bar decomposition
  D tensor_A^L N = direct_sum_(r>=0) F^r(N)[r]. See
  `threads/openai-homological-counterexample-audit/notes/2026-10-07-160448-finitistic-dimension-over-every-field.md`,
  especially its last section, and the original source at
  `openai-math/preprints/An-algebra-of-infinite-little-finitistic-dimension-September-23-2026/build/sections/06-square-zero-and-conclusion.tex`,
  Proposition `prop:bar-splitting` and Corollary `cor:pd-detection`.
* The elementary 336-dimensional construction realizes cancellation by
  actual bimodule maps, with Tor_0 and Tor_1 both equal to a smaller
  coefficient module. The relevant source record is
  `threads/openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md`,
  sections “General criterion” and “Bimodule and Tor”.
* The ARC construction realizes a homotopy pullback of two twist functors.
  Its positive-degree comparison matrices are invertible, while a
  nonfactorable twisted character supplies the required natural maps.
  See
  `threads/auslander-reiten-counterexample/notes/2026-10-20-000244-bimodule-pullback-and-evaluation-duality.md`
  and
  `threads/auslander-reiten-counterexample/notes/2026-10-19-230153-structural-lifting-and-twisted-cartan-criterion.md`.

These are constructions of actual functors and maps, rather than a
prescription of numerical Ext groups. Two features cannot simply be carried
over to the CDC target.

First, in the FDC split extension, extinction on every simple is uniform:
there are only finitely many simples, so choose one exponent t that kills
all of them. Exact triangles along composition series then show that F^t
kills every finite module, in particular D. Thus X is derived tensor
nilpotent. The induced endomorphism on K_0 is nilpotent, and

    det C(D semidirect X) = det C(D).

Conversely, finite global dimension of the split extension forces this
uniform extinction by the cited bar decomposition: a surviving r-th tensor
iterate occurs in homological degree at least r. This is the already closed
split-extension compiler; no search within it is proposed here.

Second, the ARC nonfactorable-character condition cannot occur for a
split finite-global-dimension seed B. Such a B is perfect over B^e. Hence
every bimodule map B -> (DB)_theta factors through a perfect complex,
namely B itself. Under the exact row-space criterion in the cited ARC
note, this says that every coordinate row lies in the row space of the
twisted corner-trace matrix

    T_theta(i,j)=tr(theta | e_i B e_j),

so that matrix is invertible over k. The ARC seed's essential lifting
obstruction therefore requires a singular seed. A later ordinary
construction must repair its singularity, not merely preserve its marked
module's vanishing.

## 2. The nonsplit extension escape and its actual bar differential

Let Gamma be split basic, let E be its vertex algebra, and let J be a
Gamma-bimodule. An E-normalized Hochschild 2-cocycle alpha defines an
ordinary square-zero extension on Gamma direct_sum J by

    (g,u)(h,v)=(gh, gv+uh+alpha(g,h)).                 (1)

Changing the E-linear section changes alpha by a Hochschild coboundary.
The extension is split precisely when its class is zero.

The bar differential retains the distinction between split and nonsplit
extensions. In the bar complex computing Tor^A(E,E), count the occurrences
of J among the internal factors. With Gamma direct_sum J as the chosen
vector-space decomposition, the differential has two pieces:

    d = d_0 + d_alpha.

Here d_0 preserves the J count, while d_alpha replaces a neighboring pair
of Gamma factors by its alpha value, increasing that count by one. The
formula is the usual alternating sum of these replacements. The cocycle
identity gives d_0 d_alpha+d_alpha d_0=0; disjoint replacements cancel
pairwise and a replacement cannot be applied to an inserted J factor,
so d_alpha^2=0.

Filtering by at least p occurrences of J gives a filtration finite in
each total bar degree. Its first page consists of the homology of the
multiple Gamma-bar complexes, equivalently the derived tensor blocks

    E tensor_Gamma^L J tensor_Gamma^L ...
      tensor_Gamma^L J tensor_Gamma^L E,

with the number-of-J shift. The first transgression is induced by the
actual insertion map d_alpha. Thus a nonsplit extension can have
cancellation between tensor layers that the split FDC compiler lacks.
Vanishing of this spectral sequence above a uniform total degree would
certify finite global dimension. No such vanishing is asserted here.

The engineering target is therefore a nonzero alpha whose insertions
repair every persistent simple-resolution channel, while the fixed
Peirce dimensions have determinant -1. A correction confined to an
outgoing boundary cannot do this, as the next explicit family shows.

## 3. A genuine correction that leaves the negative core untouched

Let T have vertices 0,1, arrows a_1,a_2,a_3,b:0->1 and c:1->0, and
relations

    a_i c=0,    c a_i=0  (i=1,2,3),    cbc=0.

Its right projective bases are

    e_0 T: e_0,a_1,a_2,a_3,b,bc,bcb,
    e_1 T: e_1,c,cb.

Hence dim T=10 and C_T=[[2,5],[1,2]], with determinant -1. The map
e_0 T -> cT sending e_0 to c has kernel

    (a_1 T direct_sum a_2 T direct_sum a_3 T) direct_sum bcT
       ~= S_1^3 direct_sum cT.

All maps are radical and the map cT -> bcT given by left multiplication
by b is an isomorphism. Thus cT is a direct summand of its own first
syzygy, and T has infinite global dimension.

Now add vertices 2,3 and arrows x:0->2, y:2->3, d:1->3. For arbitrary
lambda_1,lambda_2,lambda_3 in k impose, in addition,

    bd=0,          a_i d=lambda_i bcxy.             (2)

Call the resulting algebra A_lambda. There are no arrows leaving vertex 3.
The additional basis paths, besides the ten paths of T and e_2,e_3, are

    x,cx,bcx, y, d,xy,cxy,bcxy.

One can certify this basis without a rewriting assumption: the part
ending at vertex 2 is the left T-module with basis x,cx,bcx, the part
ending at 3 has basis d,xy,cxy,bcxy, with the actions in (2), and right
multiplication by y sends x,cx,bcx to xy,cxy,bcxy. These maps form a
T-k(2->3)-bimodule. The associated triangular algebra has exactly the
displayed presentation and basis. Therefore

    dim A_lambda=20,
    C(A_lambda)=[[2,5,2,2],
                 [1,2,1,2],
                 [0,0,1,1],
                 [0,0,0,1]],       det C=-1.        (3)

The ideal generated by c is square zero and has dimension 8. The quotient
is the directed algebra Gamma_0 on the remaining arrows, with relations
bd=a_i d=0, and has dimension 12. Its return bimodule has a 2-dimensional
left factor and a 4-dimensional right factor. The cocycle in (2) is
nonzero when lambda is nonzero: in the relation positions (a_i,d), a
normalized coboundary is

    a_i h(d)+h(a_i)d=0.

The first term is zero because a_i c=0; the second is zero because bd=0
in Gamma_0. Thus this is a genuinely nonsplit square-zero extension.

Nevertheless e=e_0+e_1 has e A_lambda e=T, and exact right restriction
(-)e sends the four projectives to e_0 T,e_1 T,0,0. Consequently a finite
A_lambda-projective resolution of an inflated T-simple would restrict
to a finite T-projective resolution. Thus every A_lambda has infinite
global dimension. Nonzero multiplication transgressions in an outgoing
boundary do not repair the cyclic core.

## 4. A 33-dimensional feedback candidate

The following replaces the boundary by a return from vertex 3 and changes
the bimodule so that the preceding restriction argument no longer applies.
Its dimension, associativity and determinant are proved below; its global
dimension remains to be determined.

### Directed base

Let Gamma have vertices 0,1,2,3 and arrows

    a_1,a_2,a_3,b:0->1,   x:0->2,   y:2->3,   d:1->3,

with relations a_i d=0 for i=1,2,3. Its basis consists of four vertex
idempotents, seven arrows, and bd,xy. Thus

    dim Gamma=13,
    G=C(Gamma)=[[1,4,1,2],
               [0,1,0,1],
               [0,0,1,1],
               [0,0,0,1]].                         (4)

There are no nontrivial paths of length three. The kernels in the simple
projective covers are projective after at most one further step, so
gldim Gamma=2. Equivalently, the only relations have no overlaps.

### An external tensor bimodule

Define a left Gamma-module X with bases

    X_3=kr,   X_1=ku direct_sum kv,
    X_0=kp direct_sum kq,    X_2=0.

Its nonzero arrow actions are

    d r=u,
    b u=p,       b v=q,
    a_1 v=p,     a_2 v=q.

All other arrow actions are zero. In particular all a_i kill u, so the
relations a_i d=0 hold.

Define a right Gamma-module Y with one basis vector h_i at each vertex.
Its nonzero arrow actions are

    h_0 b=h_1,    h_0 x=h_2,    h_2 y=h_3.

In particular h_0 a_i=0 and h_1 d=0. Put J=X tensor_k Y. Its left and
right actions commute, dim J=20, and its Peirce dimension matrix is

    u v^T,    u=(2,2,0,1)^T,    v=(1,1,1,1)^T.       (5)

### The actual multiplication correction

Define the E-normalized cochain alpha on radical basis products by

    alpha(a_1,d)=0,
    alpha(a_2,d)=p tensor h_3,
    alpha(a_3,d)=q tensor h_3,                         (6)

and zero on every other pair. It is a Hochschild 2-cocycle. Indeed, no
three radical arrows of Gamma are composable, and the nonzero outputs
are in e_0 J e_3, annihilated by the radical on both outer sides. Thus
each term of the cocycle identity vanishes on radical triples; the
idempotent cases follow from E-normalization.

Let A be (1) for these data. It is an actual associative algebra with
square-zero ideal J, quotient Gamma and dimension 33.

The extension is nonsplit. In the three relation positions a_i d, a
coboundary has values a_i h(d)+h(a_i)d. The second term is always zero,
since Y_1 d=0. Write h(d)=(s u+t v) tensor h_3. The three first terms are

    (t p tensor h_3, t q tensor h_3, 0).

The values (0,p tensor h_3,q tensor h_3) in (6) do not have this form,
over any field.

### Cartan sign

From (4)-(5),

    C_A=G+u v^T
       =[[3,6,3,4],
         [2,3,2,3],
         [0,0,1,1],
         [1,1,1,2]].                                (7)

Solving G w=u gives w=(-3,1,-1,1)^T. Hence v^T w=-2 and the rank-one
determinant identity gives

    det C_A=det G (1+v^T G^(-1)u)=-1.                (8)

This calculation concerns ordinary composition multiplicities, not a
superdimension or an Euler replacement of an ordinary Cartan matrix.

### Explicit presentation ready for QPA

Keep the seven arrows of Gamma and add

    c:1->0,       z:3->0.

In A these represent v tensor h_0 and r tensor h_0, respectively.
An admissible defining ideal is generated by

    a_1 d,
    a_2 d - b d z x y,
    a_3 d - b c x y,
    a_1 c - b d z,
    a_2 c - b c,
    a_3 c,
    y z,
    c a_i, z a_i                         (i=1,2,3),
    c b d, z b d,
    c b c, z b c,
    c x y z, z x y z.                              (9)

Here every coefficient is 0, 1 or -1, so (9) defines the same construction
over every field. No additional global path-length truncation is needed.

To prove the presentation, first reduce any word containing two return
arrows c,z. Between successive returns, a surviving Gamma path can only
be b, bd or xy: the a_i possibilities are killed by c a_i=z a_i=0.
The bd possibilities vanish by c b d=z b d=0; the b and xy possibilities
vanish by the last four relations. Thus every two-return word is zero.
Replacing an a_i d by its displayed return word never invalidates this
argument; it adds another return and therefore vanishes if one was
already present.

Words with no return reduce to the thirteen Gamma basis words. Words
with one return are spanned by

    {c,bc,z,dz,bdz} * {e_0,b,x,xy}.                 (10)

The left reductions are exactly a_1 c=bdz, a_2 c=bc, a_3 c=0 and yz=0;
all a_i dz vanish by the first three relations and the two-return
relations. The right reductions are c a_i=z a_i=0 and c b d=z b d=0.
Hence (9) has dimension at most 13+20=33. Its map to the already
constructed Gamma direct_sum J is onto, and the twenty words in (10)
are the tensor basis of J. The map is therefore an isomorphism.

For e=e_0+e_1, the right module e_3 A e is spanned by z,zb and has
dimension two. The two indecomposable right projectives of eAe have
dimensions 9 and 5, read from the upper-left block of (7). Thus e_3 A e
is not projective. In particular the projective-preserving old-corner
restriction obstruction from Section 3 no longer applies.

The displayed presentation has no positive weighting making all its
relations homogeneous: a_2 c=bc forces weight(a_2)=weight(b), whereas
a_2 d=bdzxy then forces weight(z)+weight(x)+weight(y)=0. Both displayed
products are nonzero by the tensor basis. This excludes a positive
weighting of these generators; it does not exclude an arbitrary positive
grading after changing generators or a good filtered realization.

## 5. Exact remaining test and scope

The next finite test is to resolve the four simples of (9), starting over
GF(2) or Q. A nonzero syzygy at a bounded depth establishes only a lower
bound; a repeated direct summand or an explicit recurrence would certify
infinite projective dimension. If all four resolutions terminate, (7)-(8)
already provide the negative Cartan sign and the vector-space construction
provides a characteristic-independent associative presentation.

No finite-global-dimension claim has been made for this candidate. Its
purpose is to place actual feedback and a nonzero multiplication cocycle
inside one explicit Cartan-negative algebra, rather than propose another
split extension or a correction supported only on an outgoing boundary.
The ARC/FDC ledgers are used as mechanism sources only; their separate
campaigns are not resumed.
