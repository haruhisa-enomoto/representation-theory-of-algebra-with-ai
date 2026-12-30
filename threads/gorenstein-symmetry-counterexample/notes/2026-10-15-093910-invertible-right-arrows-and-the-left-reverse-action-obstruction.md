# An invertible right arrow and a nonzero left reverse action obstruct the left dual

Date: 2026-10-15T09:39:10+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.
Scope: arbitrary coupled negative coefficients, every primitive lift, every
field, and any number of forward arrows at least two. The conclusion is
RIGHT regular infinity; left regular finiteness remains a separate question.

## 1. Statement

Use traversal-order products. Over any field k let m>=2 and put

    S=k(0 --a_0,...,a_(m-1)-->1 --b-->0)/(ba_i : all i),
    t=a_(m-1)b, B=S/(t).

Let h:M->S be a crossed bimodule map with image kt, put K=ker h,
and form E=(M->S) in degrees -1,0 and its ordinary context
A=[[S,S],[M,S]] with the actual h-pairings. Assume

    right a_0: K e_0 -> K e_1 is an isomorphism,
    bK is nonzero.                                             (1)

Then DE is NOT perfect as a LEFT dg E-module, and

    id(A_A)=infinity.                                         (2)

No assumption of a tensor-product coefficient or a scalar action is made.
Every compatible primitive lift is covered. Here D=Hom_k(-,k).
The ordinary conclusion uses the finite-base conversion (claim88);
S has global dimension two.

Identify both columns with the left B-module H=K e_0 by right a_0.
The relation ba_0=0 makes the right b-action zero. Write Phi_i for
the left B-linear endomorphism of H induced by right a_i, with Phi_0=1.
Put z=dim_k H. The Phi_i need not commute with each other.
The right socle of K is exactly K e_1. Thus DK has left top L_1^z,
left dimension vector (z,z), invertible a_0, and a_i-action Phi_i^*.

## 2. Negative cohomology forces b to kill every earlier B-row cycle

Suppose DE has a finite minimal left cell model. We use the inherited
finite-model construction and two-row spectral sequence from
[the finite-model note](2026-10-15-062926-one-missing-negative-row-and-cyclic-dual-obstructions.md),
with the handedness reversed. Internal cohomology consists of the B-row
and the K-row. The only possible later differential is the B-linear

    d_2: B-row at cell degree i-2 -> K-row at cell degree i.

The highest cells have degree one and are exactly (Ee_1)^z, because
H^1(DE)=DK has that top. In degree i write the cells as

    (Ee_0)^(u_i) direct_sum (Ee_1)^(v_i).

On the K-row the only possible nonzero differential is

    G_i: H^(u_i) -> H^(v_(i+1)),
    G_i=sum_j Phi_j tensor X_(j,i),                         (3)

where the X_(j,i) are the scalar matrices of the a_j coefficients.
Right b and every right a_jb kill K. Consequently K-row cohomology at
cell degree i is the direct sum of ker G_i and coker G_(i-1).

We prove inductively, from the lowest cell degree through i=0, that

    b ker G_i=0,
    the stacked matrices X_(0,i),...,X_(m-1,i) are injective,
    b kills every B-row cycle in cell degree i.             (4)

The B-row groups below the lowest degree are zero. At an induction
step, K-row cohomology in total degree i-1<0 must be exhausted by d_2.
Its source is B-row cohomology in degree i-2, already killed by b.
Thus b kills this K-row cohomology and in particular ker G_i.

If the stacked scalar matrices had a nonzero common kernel vector,
(3) would embed a whole copy of H in ker G_i. Since bH is nonzero,
this is impossible. This proves the second assertion in (4).

For the last assertion, a B-row cycle can have an Ee_0 top coordinate
only if its a_j coefficients vanish in the following Ee_1 summands.
Those coefficients are exactly the stacked scalar matrix. No other
coordinate contributes a length-one a_j path to these summands: the
radical of Be_0 kills every right a_j, and e_1Be_1=k has no radical
endomorphism. Hence all Ee_0 top coordinates of a cycle are zero.
Left b kills rad(Be_0) and all of Be_1, so it kills the cycle itself.
The induction is complete, in particular

    b ker G_0=0.                                           (5)

This argument allows arbitrary negative cell depth and arbitrary d_2.
It does not assert that the model lies in three cell degrees.

## 3. The terminal presentation supplies a forbidden kernel vector

The B-row in cell degree one is (Be_1)^z and has cokernel DK.
Only the (Be_0)^(u_0) summands in degree zero map nontrivially to it.
At vertex zero, the target has dimension mz, and the image has dimension
u_0 by the stacked injectivity in (4). Since dim e_0 DK=z,

    u_0=(m-1)z.                                            (6)

Identify the terminal generator space with H^*. Since a_0 identifies
the two vertex spaces of DK, its entire relation space has the basis-free
presentation by the m-1 families

    a_i tensor f - a_0 tensor Phi_i^*(f),
    f in H^*, 1<=i<m.                                    (7)

Equation (6) and stacked injectivity permit choosing the degree-zero
cell basis to make its terminal B-map exactly (7). Applying the same
coefficients on the K-row gives the map from (H tensor H^*)^(m-1)
to H tensor H^* whose i-th component is

    Phi_i tensor 1 - 1 tensor Phi_i^*.                     (8)

Let eta=sum_s h_s tensor h_s^* be the coevaluation tensor, corresponding
to the identity of H. It lies in the kernel of every component (8).
Place it in any one source component, which exists because m>=2.
But b eta corresponds to the nonzero linear map b:H->H, so b eta!=0.
This contradicts (5). Therefore DE is left-nonperfect, proving (2).

The argument retains the actual terminal dual representation. Counting
its dimensions alone would miss the coevaluation kernel, particularly
when the dg Euler matrix is zero.

## 4. Coupled projective columns are excluded in both orientations

Suppose additionally H is (Be_0)^r for r>=1. Although the right forward
endomorphisms may couple these projective copies through radical maps,
the right e_0Be_0 radical acts as zero on K e_0, since right b is zero.
Thus, as B--e_0Be_0 bimodules,

    K e_0 = Be_0 tensor_k k^r,

with the trivial radical action on k^r. The single-column theorem
(claim96) applies. The corner e_0Be_0 has dimension m>=2, so DE is
also right-nonperfect. Together with (2),

    id(_A A)=id(A_A)=infinity,
    dim A=6m+10+2(m+1)r.                                  (9)

This corollary does not require all right actions to factor through
the multiplicity space. It closes the genuinely coupled projective
boundary left outside claim125's tensor-product statement.

For m=2,r=1 write H=Be_0 with bp=v,a_0v=w,a_1v=0.
Every right endomorphism Phi has the form

    Phi(p)=lambda p+mu w, Phi(v)=lambda v, Phi(w)=lambda w.

The compatible normalized primitive lift has bx=xa_0=0, xa_1=alpha w.
All these dimension-28 algebras have two infinite regular dimensions,
including mu!=0. The vanishing Euler matrix is not a finite-side proof.
Nine disposable GF(5) probes used lambda,alpha in {0,1,2}, mu=1,
and degree-seven prefixes. They motivated the exceptional-case analysis;
(9), not those prefixes, supplies the uniform infinity proof.

## 5. Remaining finite-side question

For the internal Jordan actions on L_ell, ell>=2, bH!=0. Thus (2)
settles the RIGHT regular dimension for every such action, every lift,
and every field, even though the old source-summand section may fail.
A GSC counterexample in this family must now have id(_A A) finite.
Only the two previously certified GF(5) points and the subclasses of
claim130 have both infinities established; the new theorem alone does
not close the general internal-Jordan family.

Mixed nonprojective left columns with bH!=0 and an invertible right
forward arrow also have the opposite obstruction ready. A finite
right dg dual, hence finite LEFT regular dimension, is their sole
remaining goal test. No such finite dual has been constructed.

Scratch: .research-scratch/gorenstein-symmetry-counterexample/
2026-10-15-internal-jordan-dual/coupled_projective28.py and its JSONL.
The diagnostic used qpa-rust 0.2.1 over exact GF(5), with preflight passed.
No data/ file was produced; the theorem has a mathematical proof above.

## Canonical implications

Add the general right-regular-infinity obstruction and its coupled
projective-column corollary. Fix the remaining orientation of the
internal-Jordan search to the finite LEFT regular side. Retain the
opposite-infinity conclusion for more general coupled left coefficients,
without asserting the unresolved finite side. No counterexample results.
