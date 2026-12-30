# Bounding finitistic dimension from a corner omitting one simple

Date: 2026-11-18T10:22:15+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Let A be a finite-dimensional basic algebra over any field. Take a
nonzero proper sum e of primitive idempotents, put B=eAe and let b
be the right little finitistic dimension of B. Suppose b<∞. Form the
following complex of A-bimodules, using the multiplication map:

    C = Cone(Ae ⊗_B^L eA → A).

Assume that for every finite right A-module N of finite pd one has

    Tor_j^B(Ne,eA)=0 for j>u,                                      (1)

with one integer u≥0. In particular this holds for N=A. If exactly
one primitive idempotent f is omitted, put −h=inf H^*(C). Then

    right finitistic dimension of A ≤ b+u+2−h.                      (2)

For instance, if B has global dimension g and omits one simple,
the right finitistic dimension of A is at most 2g+2. In particular
id(_A A)<∞ forces id(A_A)<∞ for such an A. No projectivity on
either side of the multiplication map and no stratifying-ideal
hypothesis are needed.

## The bound on the last occurrence of an omitted vertex

One has eC=0=Ce in the derived category because restriction of the
multiplication map there is an isomorphism. The cohomology of C is
supported on the omitted vertices on both sides. Its degree zero
is A/AeA, its degree −1 is the kernel of ordinary multiplication,
and its degree −j−1 for j≥1 is Tor_j^B(Ae,eA). All these modules
are finite-dimensional, and (1) gives 0≤h≤u+1.

For any N as in (1), the complex N⊗_A^L C is the cone of
Ne⊗_B^L eA→N, since Ae is projective on the left over A.
It has zero cohomology in degrees below −u−1. Let P_i be the terms
of a minimal finite right projective resolution of N and put d=pd N
for N≠0. If all terms belong to add(eA), restriction gives a minimal
B-resolution of length d and d≤b. Otherwise let r be the last index
whose projective has a summand at an omitted vertex.

For one omitted vertex f, the nonzero left module H^(−h)(C) has a
simple submodule of type f, as that is its only possible composition
factor type. Consider the spectral sequence for P_•⊗_A C, first taking
cohomology in C. It has entries

    E_1^(−i,q) = P_i⊗_A H^q(C)  ⇒  H^(q−i)(N⊗_A^L C).

The projective resolution is finite, so convergence needs no infinite
filtration. Every column with i>r is zero and every row with q<−h
is zero. In position (−r,−h) choose a nonzero element of the left
socle in the coordinate belonging to a copy of fA. The first
differential kills it because the minimal-resolution matrix has
entries in rad A. There are no incoming differentials at this
position. Every outgoing differential of page l≥2 would land in
row −h−l+1, which is zero. Therefore

    H^(−r−h)(N⊗_A^L C) ≠ 0,       r+h≤u+1.                        (3)

If d>r, the segment of the resolution in degrees d down to r+1
consists entirely of summands of eA. Restricting this segment and
augmenting it by the restriction of Ω^(r+1)N gives a minimal
B-projective resolution of length d−r−1, with nonzero last term.
Exactness of restriction and rad B=e(rad A)e give these assertions,
including at d=r+1. Thus d≤r+1+b. The same inequality holds at
d=r, proving (2).

There is a version with several omitted vertices. For each omitted
j put −h_j=inf H^*(C e_j). It is defined since (A/AeA)e_j≠0.
Suppose that each omitted simple S_i embeds in some H^(−h_j)(C e_j)
as a left module. Choose such a j when e_i A occurs in P_r and use
C e_j in the spectral sequence. The first differential again kills
the chosen socle element and the lower rows are zero for that column
of the bimodule. This gives r+h_j≤u+1 and in particular the uniform
bound d≤b+u+2. The socle condition is automatic for one omitted
vertex, irrespective of its residue division ring.

## Conditions on the two modules adjacent to the corner

Each of the following implies (1).

- If Ae has finite pd as a right B-module, then one may take u=b.
  Restricting a finite A-projective resolution shows that Ne has
  finite B-pd, since its terms are summands of sums of Ae. Hence
  pd_B(Ne)≤b.
- If eA has left B-pd v<∞, take u=v by resolving this tensor factor.
- Suppose Tor_j^B(Ae,eA)=0 for all sufficiently large j and that
  Ω^u_left-B(eA) is periodic up to projective summands. Restrict a
  finite A-projective resolution of N. As a bounded complex its terms
  belong to add(Ae) over B, so after taking the derived tensor with
  eA it has bounded cohomology. Thus Tor_j^B(Ne,eA) eventually
  vanishes for this N. Dimension shifting and periodicity in the
  second variable identify the positive Tor groups above u in
  periods. Each such group is zero, with u independent of N.

In the periodic case it suffices to test the assumed eventual
cross Tor vanishing for one full period above u. The argument also
works with any uniform bound u for eventual Tor vanishing against
eA on finite right B-modules, provided the same cross Tor vanishes
eventually.

In a two-simple algebra a primitive B is local and b=0. If either
cross module fAe on the right or eAf on the left is projective over B,
one can take u=0. The opposite-algebra calculation exchanges the
same two hypotheses and gives the same bound for the other side.
Thus both little finitistic dimensions are at most two, and at most
one if fAe⊗_B eAf→fAf has nonzero kernel. For split basic algebras
the symmetry conclusion with a perfect cross module also follows
from the earlier [dg corner theorem](../../gorenstein-symmetry-counterexample/notes/2026-10-13-214118-local-dg-corners-and-perfect-cross-module-obstruction.md).
The ordinary argument here bounds both finitistic dimensions over
any field and allows nonprojective periodic tensor factors.

For an explicit instance of the periodic hypothesis take
B=k[x,y]/(x²,y²), fAe=B/(x) on the right and eAf=B/(y) on the left.
Both modules are nonprojective. The resolution of B/(x) repeats
multiplication by x. Tensoring with B/(y)=k[x]/(x²) gives zero
positive Tor, since the kernel and image of x both equal (x).
The left resolution of B/(y) repeats multiplication by y.
Thus u=0 on both sides for any two-vertex algebra with these
specified B-modules. Such data occur, for example, with
fAf=k[z]/(z^m), m≥2, acting on the two cross modules by its residue
field and with both cross products zero. This is an associative
Morita context. Its multiplication kernel contains the nonzero tensor
B/(x)⊗_B B/(y)=k and (2) gives the bound one on both sides.

## Canonical implications

Claim 88 records the uniform right finitistic-dimension bound and
the finite-pd and periodic criteria for applying it. In the absence
of (1) the degree −r−h in (3) need not give a uniform bound on r.
