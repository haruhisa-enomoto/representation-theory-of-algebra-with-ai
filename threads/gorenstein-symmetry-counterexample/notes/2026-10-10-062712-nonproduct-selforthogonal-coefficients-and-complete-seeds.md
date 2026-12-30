# Non-product selforthogonal coefficients and actual trace-inclusion seeds

Date: 2026-10-10T06:27:12+09:00
Agent: /root; constructing proof by /root/adjoint_construction.
Constructing agent: /root/adjoint_construction.
Status: proved/agent; not independently audited or owner-checked.
The H65 input is /root/cotilting_construction's previously recorded
construction, used with its stated provenance, not independently audited.
No matrix computation is performed here.

## 1. Ordinary coefficient and its bimodule convention

Let B0 have finite global dimension and L0 be an ordinary left
B0-module with Ext_B0^i(L0,L0)=0 for i>0. Set

    A=End_B0(L0)^op

and assume A has finite global dimension. Give L0 its canonical
right A-action: an element of A corresponding to the endomorphism
t acts by l·t=t(l). Opposite composition makes this a right action.
Then the enhanced functor

    f=L0⊗_A−:Perf(A)→Perf(B0)

is fully faithful. The identity on the A-generator follows from
selforthogonality and the specified endomorphism algebra, and
extends to its thick closure. Both adjoints preserve perfect
objects by the finite-global-dimension assumptions.

Choose an ordinary (B0,A)-subbimodule M0⊆L0 and let

    g:M0→L0,       Q0=L0/M0,
    h=M0⊗_A−,      q=Q0⊗_A−,
    U=DkL0⊗_(B0)−=nu_A f^L=f^R nu_B0.

These data can be inserted unchanged into the nonsplit A2 ordinary
attachment. There is no additional selforthogonality hypothesis on
M0 or Q0. The resulting diagonal algebras A,B0,D,C,E all have
finite global dimension by their triangular descriptions.

Examples of canonical right-A-stable submodules are rad_B0(L0),
or the trace B0 e B0 L0 for an idempotent e of B0. Stability holds
because every B0-endomorphism of L0 preserves these submodules.
For the radical choice Q0 is the ordinary B0-head of L0, with its
induced right A-action; it is not assumed semisimple as an A-module.

## 2. The return and every remaining right regular seed

Full faithfulness gives f^L f=Id, hence U f=nu_A. In particular
the upper evaluation cone of the A2 construction is exactly zero:

    E_L=Cone(DkL0⊗_(B0)L0→DkA)=0.                   (1)

The map is the actual evaluation, dual to the fully faithful unit.
This vanishing does not depend on a scalar tensor decomposition
of L0, and the product-coefficient obstruction does not apply.

The actual return is

    K=Uh[2],
    K[-2] --U(g)--> nu_A → Uq → K[-1].              (2)

The final triangle comes from the ordinary inclusion g; it retains
the quotient differential and the connecting map. The two remaining
complete right regular conditions are exactly

    K^n DkQ0=0,
    K^n E_mid=0,                                   (3)

for a common n, where

    E_mid=U Cone(hU --gU--> fU
                     --epsilon_f nu_B0-->nu_B0).    (4)

Here epsilon_f is the counit f f^R→Id and U=f^R nu_B0.
Formula (4) is the actual evaluation appearing in the ordinary
construction. Conditions (3) retain all B0 columns. They are
equivalent to finite right regular injective dimension of the
resulting mirror, by the complete A2 seed theorem.

The opposite regular test remains the full corrected ordinary
seed Zopp of that theorem. No finite left conclusion is inferred
from (1), and no opposite-closure argument is assumed. In particular
a candidate with a prescribed failed intrinsic unit would still
need both tests in (3), not merely (2).

## 3. Exact separation of quotient correction and Serre leakage

Define the baseline seed

    E_base=U Cone(fU→nu_B0).                         (5)

Applying the octahedral axiom to hU→fU→nu_B0, in its canonical
enhanced cone model, gives the exact triangle

    UqU → E_mid → E_base → UqU[1].                  (6)

Thus the proper inclusion can change the baseline defect through
an actual connecting map. There is no asserted splitting. If the
term UqU is K-mortal, (3) forces E_base to be mortal as well.
Otherwise (3) requires the nontrivial cancellation in (6).

Write P=f f^R. The complementary right projection has image
f(Perf A)^perp=ker(f^R). Since nu_B0 is essentially surjective,
Cone(P nu_B0→nu_B0) generates that entire complement. Formula(5)
is therefore the actual application of U=f^R nu_B0 to the
admissible complement. It records the maps back into the embedded
category under Serre, not just an Euler correction.

For M0=L0 and g=Id, K=nu_A[2] is an equivalence. The complete
right test then reduces to E_base=0. This is equivalent to the
embedding being an orthogonal direct factor of Perf(B0):

* E_base=0 means f^R nu_B0(Y)=0 for every Y in ker(f^R).
* Serre duality gives Hom(Y,fX)=Dk Hom(fX,nu_B0 Y)=0 for every
  X,Y, including all shifts.
* The complementary category is already right-orthogonal to f.
  Both orthogonalities split the projection triangles, yielding
  the direct product decomposition.

Conversely an orthogonal direct factor is Serre invariant, so (5)
vanishes. In this branch the return is an equivalence, giving bounded
mortal filtrations for the full functor and its right adjoint;
the finite right test therefore gives finite left as well.

Consequently the identity inclusion does not supply an asymmetric
example from a proper nonsplit admissible embedding. A nontrivial
ordinary quotient Q0 and its coupling in (6) are essential.

## 4. Two immediate obstruction tests for a trace choice

First, if the columns of DkQ0 generate Perf(A), the first condition
in (3) forces K nilpotent. Then the complete whole mirror has both
regular dimensions finite. Equivalently, tensor q has no nonzero
right-orthogonal generator defect of the indicated type. Generation
must be proved for the actual A-module DkQ0; its dimension or its
B0-semisimplicity does not establish it.

Second, if q^R f=0 and Q0≠0, the candidate cannot have finite right
regular dimension. Indeed taking right adjoints of h→f→q and
then restricting to f gives

    q^R f → Id → h^R f.

Thus h^R f=Id and

    K^R=h^R f nu_A^-1[-2]=nu_A^-1[-2].

Its left adjoint K is an equivalence. The nonzero dual quotient
DkQ0 is therefore not mortal, contradicting (3).

These are sufficient obstructions, not a claim that every quotient
satisfies one of them. The necessary dual condition has the exact
adjoint restatement

    q nu_A^-1 (K^R)^n=0,                             (7)

because DkQ0⊗_(B0)−=nu_A q^L. This identifies a test on the actual
right-adjoint image without silently replacing it by an Euler ray.

## 5. The H65 coefficient is an eligible new input, not a solved case

The ordinary module H65 over Gamma=A25⊗k(1→2→3)^⊗4 from the
recorded compatible65-word construction has dimension39301,
is selforthogonal, and has

    A=End_Gamma(H65)^op

of finite global dimension and dimension40950. Its198 summands
generate a proper admissible category, with its actual quotient
and ordinary embedding already constructed. Take B0=Gamma and
L0=H65 with the right A-action fixed in Section1. Thus (1) holds
and this coefficient is not of the scalar product form excluded
in the preceding note.

Both rad_Gamma(H65)⊆H65 and any chosen idempotent trace inclusion
are legitimate ordinary g. The existing selforthogonality and
finite-global-dimension theorem establish eligibility of these
ordinary attachment data. They do not compute (3).

For a specified trace, the remaining exact input is the quotient
Q0 as a right A-module and the map in (6). One must determine
whether K kills DkQ0 and whether the quotient correction cancels
the Serre leakage. No such mortality or cancellation is asserted
here; no39301-dimensional module matrices have been allocated.
This is a changed non-product construction with its full forward
tests retained, rather than a new instance of the closed scalar
line or Kronecker coefficient.

## Canonical implications

This gives an eligible non-product branch of claim63 with vanishing upper
seed and two complete remaining tests. The radical and terminal trace
instances are separately excluded by the exact head-attachment certificate;
the interface itself makes no mortality assertion for a general quotient.
The canonical H65 input is the [ordinary compatible-kernel construction](2026-10-10-051146-ordinary-kernel-replacement-and-cubic-nilpotence.md).
