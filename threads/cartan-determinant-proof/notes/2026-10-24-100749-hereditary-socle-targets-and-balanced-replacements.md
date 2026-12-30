# Hereditary socle targets and fixed-projective balanced replacements

Date: 2026-10-24T10:07:49+09:00
Agent: /root/field_reductions (construction); /root (kernel extension and integration)
Constructing agent: /root/field_reductions
Additional construction: /root supplied the safe extension allowing fixed
B-projectives as cancellable kernels without adding tuple coordinates.
Status: proved/agent over every field; not independently audited or
owner-checked.

Every nonsemisimple split finite-global-dimension algebra contains a
nonzero off-diagonal element of its right socle. It therefore has a
nontrivial hereditary row subalgebra with exactly one arrow. This is an
actual submodule-existence theorem, extracted from an extremal finite
resolution. It does not by itself orient the contraction.

For a hereditary row subalgebra B, the module-construction part of the
enlarged balanced certificate has no further obstruction once the relative
Cartan matrix has a positive elementary word. Actual length-one projective
resolutions replace the intermediate projective tuple by the restriction
tuple, using fixed B-projectives as cancellable kernels. No unrestricted
auxiliary tuple rows are introduced.

The whole Claim 109 family A_t consequently admits a simpler 13-to-3
contraction, using only split moves. A separate three-vertex source shows
that an arbitrary socle-arrow choice need not admit any balanced
certificate. Thus the automatic socle construction does not establish
universal availability of a successful target.

We use right modules and C_A(i,j)=dim e_iAe_j, with projectives indexing
rows. The field k is arbitrary and all algebras are finite-dimensional
and split basic.

## 1. An extremal resolution supplies an off-diagonal right-socle element

Proposition. If A has a finite module of positive finite projective
dimension, then

    e_s soc(A_A) e_t != 0

for some distinct primitive labels s,t. In particular this holds for
every nonsemisimple A of finite global dimension.

Proof. Take a finite minimal projective resolution of a module of
positive projective dimension, and consider its last nonzero map

    d:Q_l -> Q_(l-1).

It is a monomorphism, all of whose matrix entries are radical. Fix a
summand P_j=e_jA of Q_l. If soc(P_j) has a component at a label t!=j,
that component already supplies the desired element.

Otherwise soc(P_j)=soc(P_j)e_j is nonzero and is a left module over
the local ring R_j=e_jAe_j. It is stable under that left action because
(rv)rad A=r(v rad A)=0. The radical of R_j is nilpotent, so there is a
nonzero v in soc(P_j)e_j killed by its entire left radical: take a
nonzero vector in the last nonzero radical power acting on this module.

The components of d from this copy of P_j to copies of P_j kill v,
since their coefficients lie in rad R_j. Since d is injective, some
component into a P_s with s!=j has nonzero image u. That image lies in

    e_s soc(A_A)e_j,

because it is the image of a right-socle vector under an A-module map.
This gives the required off-diagonal element.

For the final assertion, a nonsemisimple algebra has a nonprojective
simple. At finite global dimension this simple has positive finite
projective dimension, so the preceding argument applies.

Equivalently, if every right-projective socle is supported only at its
own vertex, every finite-projective-dimension module is projective.
This contrapositive is not a claim that off-diagonal socle support alone
forces finite global dimension.

Corollary. Let A be nonsemisimple of finite global dimension, and choose
0!=u in e_s soc(A_A)e_t with s!=t. Then

    B_u=(direct_sum_i k e_i) direct_sum k u        (1)

is a row subalgebra of the form in Claim 110: take M_s=ku and all other
M_i=0. It is the path algebra of one arrow s->t together with isolated
vertices, so gldim B_u=1 and dim B_u=n+1.

Indeed u rad A=0 and splitting gives uA=ku; also u belongs to rad A
and u^2=0 by the distinct endpoints. These facts prove the row-module
condition and the multiplication description directly. If dim A>n+1,
this is a strict contraction. If dim A=n+1, then A=B_u already has this
hereditary form.

This result constructs nontrivial M_i universally, without extracting
an injective coordinate from d. Only a nonzero coordinate image of the
chosen socle vector is used. It supplies closure, target finiteness and
dimension descent, not a universal sign certificate.

## 2. Fixed projective kernels are safe; extra tuple coordinates are not used

We use the following enlargement supplied by /root. In addition to the
extension moves of Claim 110, allow an actual exact sequence

    0 -> W -> W direct_sum T_i direct_sum T_j^b
      -> T_i' -> 0,                              (2)

where W belongs to add(B direct_sum direct_sum_l T_l). The original
B-projectives may therefore be used as fixed kernels, independently
of which projective summands remain in the changing tuple.

There are still exactly n indexed tuple entries. The object W cancels
inside the exact sequence, giving

    [T_i']=[T_i]+b[T_j].

The row factor is still I+bE_ij, and projective dimension remains
finite because W is a sum of current finite-pd modules and fixed
projectives. In the zero-growth case b=0, this is simply

    0 -> W -> W direct_sum T_i -> T_i' -> 0.       (3)

No auxiliary module is inserted as a separate row in the determinant
calculation. This is why fixed projective kernels do not create the
orientation failure of unrestricted retained auxiliary tuple entries.
Only this safe extension, with its actual exact maps, is used below.

## 3. Hereditary targets admit all positive-word endpoints constructively

Theorem. Let A have finite global dimension, and let

    B=direct_sum_i(k e_i direct_sum M_i) subset A

be a hereditary row subalgebra, with each M_i a right A-submodule of
rad(e_iA). Put X_i=(e_iA)_B and

    R=C_A C_B^(-1).

There is a balanced restriction certificate using the fixed projective
kernels (2) if and only if R has a positive elementary word.

The necessity is the exact-sequence row calculation in Claim 110 and
Section 2. The sufficiency has the following actual construction.

First use the positive word, in its prescribed order, as split
extension moves starting from the tuple (P_i=e_iB). This gives the
tuple of projective modules

    P_i(R)=direct_sum_j P_j^(R_ij).               (4)

Next take the actual minimal projective resolution of each X_i:

    0 -> Q_(1,i) -> Q_(0,i) -> X_i -> 0.          (5)

It has length at most one because B is hereditary. Its projective
Euler multiplicity vector is exactly row i of R. Since this row is
nonnegative, Krull--Schmidt for the projectives gives an isomorphism

    Q_(0,i) ~= Q_(1,i) direct_sum P_i(R).          (6)

Transport the maps in (5) through any chosen isomorphism (6). This
produces the actual zero-growth move

    0 -> Q_(1,i) -> Q_(1,i) direct_sum P_i(R)
      -> X_i -> 0.                               (7)

Its kernel is a fixed B-projective, so every move (7) is permitted
regardless of which other entries have already been replaced. The
entries may be replaced in any order. There is no scheduling assumption
and no appeal to an unspecified degeneration sequence.

This proves the equivalence. It is a constructive recognition theorem
for a specified hereditary subalgebra: the maps are its actual projective
resolutions. It does not prove that a successful relative word exists
for one of the subalgebras (1), or for any other proper row subalgebra
of an arbitrary source.

In particular, the difficulty for the one-arrow targets is the choice
of a successful endpoint pair, not a further module-realization gap
after that choice passes the relative-word test.

## 4. The one-arrow construction can be made completely explicit

For B_u in (1), let r_i be the rank of right multiplication by u on

    e_iA e_s -> e_iA e_t.

Write c_ij=dim e_iAe_j. A right module over the one-arrow algebra is
classified by the rank of this single linear map. Splitting its kernel,
image and cokernel gives the actual decomposition

    X_i ~= P_s^(r_i) direct_sum S_s^(c_is-r_i)
       direct_sum P_t^(c_it-r_i)
       direct_sum_(j!=s,t) P_j^(c_ij).            (8)

Here P_t=S_t and all projectives at isolated vertices are simple. The
single nonsplit simple resolution is

    0 -> P_t -> P_s -> S_s -> 0,                 (9)

with its injection given by the arrow u.

The relative projective Euler row has entries

    R_is=c_is,     R_it=c_it-c_is,
    R_ij=c_ij for j!=s,t.                         (10)

If R has a positive word, (8)--(9) give (7) explicitly with fixed
kernel P_t^(c_is-r_i). Thus at most one zero-growth replacement per
row is needed after the word is built. When multiplication
(-)u:Ae_s->Ae_t is injective, all these kernels are zero and A_B is
already projective. Injectivity is not required by the general
hereditary replacement theorem.

The matrix (10) depends only on the endpoints (s,t), not on the chosen
nonzero element u in that socle component. Consequently, for this
family of targets, there is a finite source-driven procedure: inspect
the nonzero off-diagonal socle components, test the associated relative
words by the already supplied positive-word decision procedure, and
construct (8)--(9) for any successful pair. Proposition 1 guarantees
at least one component to inspect; it does not guarantee a successful
test.

## 5. A genuine finite-global-dimension obstruction to an arbitrary socle choice

Let A have quiver

    0 --a--> 1 --b--> 2

and relation ab=0. Its right projective radicals are S_1, P_2 and zero,
respectively, so its simple projective dimensions are 2,1,0. In
particular gldim A=2.

The arrow b is a nonzero off-diagonal right-socle element. Retain only
that arrow and the idempotents, giving B=k(1->2) direct_product k.
Both A and B have finite global dimension, but

    C_A=[[1,1,0],[0,1,1],[0,0,1]],
    C_B=I+E_12,
    R=C_A C_B^(-1)=[[1,1,-1],[0,1,0],[0,0,1]].    (11)

No positive elementary word can have a negative entry. Therefore no
certificate of Section 2 exists for this actual choice of M_i.

The failure can also be read directly from the modules. X_0 is
S_0 direct_sum S_1. Among the initial B-projectives, only P_1 supplies
a vertex-1 component, and it also supplies a vertex-2 component. Every
positive tuple addition preserves that latter contribution. Exact
zero-growth moves preserve dimension vectors. They cannot produce
X_0's vertex-1 contribution while leaving its vertex-2 space zero.

This is a failure of a specified genuine hereditary row target, not
an arbitrary matrix countermodel and not a counterexample to universal
balanced availability. Retaining a instead gives relative matrix
I+E_12 and succeeds. The universal socle-existence argument therefore
must be followed by a selection step; choosing any socle arrow is
insufficient.

## 6. The whole A_t family contracts from dimension thirteen to three

For the Claim 109 family

    A_t=kQ/(ac,ad,bc,db+t ca),
    a,b:0->1, c,d:1->0,

retain only u=a and the idempotents. Since ac=ad=0, aA_t=ka, so this
is an actual row subalgebra

    B'=k(0 --a--> 1),       dim B'=3.

Write P_0=e_0B' and P_1=e_1B'. The common source normal bases supplied
in Claim 109 give the following actual projective restrictions:

    (e_0A_t)_(B') ~= P_0^2 direct_sum P_1,
    (e_1A_t)_(B') ~= P_0^3 direct_sum P_1^2.       (12)

For the first row the projective pairs are (e_0,a) and (bd,bda), and
the simple projective is kb. For the second row they are (c,ca),
(d,da), (cbd,cbda), together with the two simple projectives ke_1
and k cb. Right multiplication by a maps each first vector of a pair
to its second and kills the displayed simple components. These maps
are independent of t and prove the decompositions over every field.

Starting from (P_0,P_1), make three split moves, in this chronological
order:

    T_1 <- T_1 direct_sum T_0,
    T_0 <- T_0 direct_sum T_1,
    T_1 <- T_1 direct_sum T_0.

The resulting tuple is exactly (12). Thus the relative factor is

    R=(I+E_10)(I+E_01)(I+E_10)=[[2,1],[3,2]],
    C(A_t)=R C(B'),       det C(A_t)=det C(B')=1.  (13)

The rightmost factor corresponds to the first chronological move.
No zero-growth replacement or nonprojective auxiliary module is
needed in this particular construction; pd_(B') A_t=0.

This improves the supplied 13-to-5 contraction to a 13-to-3 contraction
through a different choice of M_i. For t!=0 it still cannot serialize
into Claim 108 steps, by the supplied no-first-quotient theorem. Its
uniform all-field scope and actual module maps are independent of the
already known numerical word for C(A_t).

## 7. Scope and provenance

The automatic algebra-side result is Proposition 1 and its hereditary
socle target. The constructive recognition result is Theorem 3: a
positive relative word over a hereditary target always lifts to the
safe fixed-projective balanced certificate by actual resolutions.
There is no additional scheduling or Riedtmann-auxiliary gap there.
The choice of a successful relative word is not automatic, as the
specified failure in Section 5 illustrates.

The safe allowance of fixed B-projectives as cancellable kernels in
Section 2 was supplied by /root. The off-diagonal socle argument,
hereditary resolution construction, explicit one-arrow replacements,
three-vertex choice obstruction and A_t-to-three maps are constructions
by /root/field_reductions. The source family and its no-first-quotient
property are used with their supplied provenance, without independent
audit, from:

- [2026-10-24-093158-radical-quotient-contractions-fail-in-a-flat-quadratic-family.md](2026-10-24-093158-radical-quotient-contractions-fail-in-a-flat-quadratic-family.md).
- The prior balanced theorem is
  [2026-10-24-094908-balanced-exact-sequences-certify-cyclic-cartan-contractions.md](2026-10-24-094908-balanced-exact-sequences-certify-cyclic-cartan-contractions.md).
- The fixed-projective-kernel extension supplied by /root is now recorded
  in
  [2026-10-24-100539-balanced-certificates-have-uniform-finite-bounds.md](2026-10-24-100539-balanced-certificates-have-uniform-finite-bounds.md).
- The positive-word recognition procedure is supplied by Claim 106 in
  [2026-10-24-085626-monomial-contractions-characterize-positive-cartan-words.md](2026-10-24-085626-monomial-contractions-characterize-positive-cartan-words.md).

## Canonical implications

Every nonsemisimple split source of finite global dimension has a
nontrivial hereditary row subalgebra. For a specified hereditary target,
positive relative word membership exactly characterizes the enlarged
balanced certificates. The entire A_t family contracts to dimension
three with projective restriction and split moves. An arbitrary socle
choice can fail, so universal selection of a successful relative word
remains open.
