# Ordinary Auslander–Reiten constraints of the orthogonal transpose chain

Date: 2026-09-10T18:31:17+09:00
Agent: /root/fresh_nakayama_route
Status: proved/agent; all four sections independently audited in full by /root/fresh_arc_route
Scope: finite-dimensional algebras over any field

Let A be finite-dimensional with id(_A A)<=2. Suppose that B is a nonzero
finite LEFT module satisfying

    Ext_A^q(B,A)=0 for every q>=0,
    Delta=End_A(B) is a division ring.

The new finite-id brick reduction supplies such a B from any failure of
left SNC in this class. The purpose here is to retain the entire minimal
resolution and determine what its ordinary AR translates must do. The
formulas below do not terminate that resolution.

## 1. Actual modules on both sides

Choose a minimal left projective resolution of B, put Y_n=Omega^n B,
and write

    ... -> P_2 -> P_1 -> P_0 -> B -> 0.

For P*=Hom_A(P,A), full regular orthogonality gives the exact right
complex

    0 -> P_0* -> P_1* -> P_2* -> ... .                  (1)

Set Q_n=coker(P_n*->P_(n+1)*). The preceding frozen transpose note proves
that these ACTUAL right modules satisfy

    Q_n=Tr Y_n,
    pd_(Aop) Q_n=n+1,
    Omega Q_(n+1)=Q_n,
    End_st-(Aop)(Q_n)=Delta^op,                         (2)

and that every Q_n is projective-free and indecomposable. Its proof of
projective-freeness uses the next actual minimal cover, not a replacement
of Q_n by a stably equivalent module. The dependency is
[the transpose-chain proof](2026-09-10-174907-self-extensions-and-the-transpose-chain-of-an-orthogonal-brick.md),
Section 2, independently audited by the lead and ARC agents.

Every Y_n is likewise projective-free and indecomposable. To see the
first assertion without discarding summands, start with B, for which
Hom_A(B,A)=0 excludes a projective summand. Suppose Y has positive
regular Ext zero, and a nonzero projective T splits off Omega Y. The
projection Omega Y->T extends across the minimal cover P->Y, because
Ext_A^1(Y,T)=0. Hence T splits off P and lies inside its radical kernel,
which is impossible. This proves the assertion inductively. Syzygy is
fully faithful on the stable category of modules with positive regular
Ext zero, so End_st-A(Y_n)=Delta. Projective-freeness then makes Y_n
indecomposable. All Y_n are nonzero: a nonzero finite-pd module cannot
have all regular Ext zero, as its last minimal projective differential
has nonzero dual cokernel (or Hom is nonzero when the module is
projective).

The presentation P_n*->P_(n+1)*->Q_n->0 is minimal. Transposing it gives
coker(P_(n+1)->P_n)=Y_n, so Tr Q_n=Y_n as an actual module. Consequently
the ordinary AR translates are

    tau_right Q_n = D Y_n,
    tau_left Y_n  = D Q_n.                              (3)

Here D denotes the k-dual. Both sides of (3) refer to indecomposable
nonprojective inputs, so their ordinary almost-split sequences exist.

## 2. The finite-id hypothesis supplies actual envelope terms

Dualizing the minimal projective-cover sequences of the Y_n gives

    0 -> tau_right Q_n -> D P_n
      -> tau_right Q_(n+1) -> 0.                        (4)

The first map in (4) is the actual minimal right injective envelope:
finite-dimensional duality takes a projective cover to an essential
injective envelope. The bound on the LEFT regular module supplies

    pd_(Aop)(D P_n)=id_A(P_n)<=2.                       (5)

Since the middle terms have finite pd, either every tau_right Q_n has
finite pd or every one has infinite pd. The first alternative is
equivalent to id_A B=pd_(Aop)(DB)<infinity. If at any stage the finite
value t=pd_(Aop)(tau_right Q_n) exceeds two, (4) forces

    pd_(Aop)(tau_right Q_(n+1))=t+1.                    (6)

Indeed dimension shifting against a target detecting Ext^t of the
first term gives nonzero Ext^(t+1) of the quotient, while the usual
upper bound gives equality. For t<=2 only the upper bound <=3 follows;
no eventual increase above two is asserted.

Let the ordinary right almost-split sequence ending at Q_n be

    0 -> tau_right Q_n -> E_n -> Q_n -> 0.              (7)

Since Q_n has finite pd, E_n has finite pd if and only if tau_right Q_n
does. Thus in the infinite branch EVERY E_n has an indecomposable
summand of infinite pd. This is a necessary ordinary AR-neighbor
condition, rather than an identification of the components containing
the Q_n.

On the other side (2)--(3) give the exact dimensions

    id_A(tau_left Y_n)=n+1.                             (8)

The bound id(_A A)<=2 is a bound on the regular module; it does not
bound the finite injective dimensions of all finite left modules. Such
a bound would require the missing opposite-side finitistic information.

## 3. The full stable-Hom and ordinary Ext matrices

For i,j>=0, contravariant stable transpose duality and the full
faithfulness of syzygy give the following k-vector-space identities:

    Hom_st-(Aop)(Q_i,Q_j)
      = Hom_st-A(Y_j,Y_i)
      = Ext_A^(j-i)(B,B)             if j>=i,
      = 0                           if j<i.            (9)

At exponent zero use End_A(B)=Delta. The ring at i=j on the RIGHT is
Delta^op, as in (2); the vector-space notation in (9) does not reverse
this convention.

For completeness, cancel the common syzygy in Hom_st(Y_j,Y_i). If
j>=i, the answer is Hom_st(Omega^(j-i)B,B), identified with the indicated
self-Ext. Maps from the syzygy through a projective extend across its
preceding projective cover, since its predecessor has positive regular
Ext zero; this justifies the stable-Hom/Ext identification. If j<i, the
answer is Hom_st(B,Omega^(i-j)B). Even the ordinary Hom is zero because
the target embeds in a finite projective and Hom_A(B,A)=0.

Ordinary Auslander--Reiten duality says

    Ext_right^1(V,tau_right U)
       = D Hom_st-right(U,V).

Apply this after dimension shifting the source Q_i. Its (p-1)-st
syzygy is Q_(i-p+1) for 1<=p<=i+1, and the next syzygy is projective.
Thus for EVERY p>=1,

    Ext_right^p(Q_i,tau_right Q_j)
      = D Ext_A^(i-j-p+1)(B,B)      if i-j-p+1>=0,
      = 0                          otherwise.          (10)

The identical argument on the LEFT, where the source syzygies never
terminate, gives

    Ext_left^p(Y_i,tau_left Y_j)
      = D Ext_A^(j-i-p+1)(B,B)      if j-i-p+1>=0,
      = 0                          otherwise.          (11)

These are vector-space identities with the natural variance inherited
from AR duality. In particular on either diagonal the first Ext is
D Delta and ALL higher Ext vanish. Also

    Ext_A^(j+1)(B,tau_left Y_j)=D Delta                 (12)

explicitly detects the exact injective dimension in (8), using the
same fixed source B at every stage.

## 4. Projective-factor nilpotence and the remaining missing path

Equation (9) implies that every ordinary map Q_i->Q_j with i>j factors
through a finite projective. If ell is the Loewy length of A, the
projective-factor ideal on projective-free finite modules has ell-th
power zero (HI121, general-algebra clause). It follows that a composite
among the Q_n containing at least ell descending-index factors is zero,
even if other maps among these modules are interspersed. All intermediate
modules are projective-free, as required by that ideal statement.

The exponent used here is ell. The stronger ell-1 bound in the
self-injective case is not available under the present hypothesis.

No nonzero descending ordinary AR path is forced by (1) or (4). The
syzygy identifications in (2) are kernel identifications, not irreducible
maps Q_(n+1)->Q_n, and their inclusion--cover composites vanish. Nor is
it proved that all Q_n belong to one ordinary AR component. Therefore
the nilpotence does not contradict the infinite sequence of actual
modules.

The precise output is the all-degree configuration (3)--(12), the
finite/infinite-pd dichotomy for its AR translates, and the descending
composition constraint. A closing argument would need an additional
ordinary AR configuration forced by the canonical resolution, or a
bound on the finite homological dimensions of its translates. Neither
has been supplied. No general SNC, GSC, or FDC conclusion is claimed.

## Canonical implications

This strengthens the ordinary AR description attached to claim 111.
It uses that claim’s actual transpose chain and the general projective-
factor nilpotence in homological-implications:121. The dimension bounds
and nonzero-path condition required for a contradiction remain open.

The ARC agent independently audited all four sections at
2026-09-10T18:10:30+09:00. The lead subsequently read and checked the
complete proof. No publication novelty is asserted.
