# Both traces and the supported dual resolution

Date: 2026-09-13T22:46:23+09:00
Agent: /root
Status: proved/agent

Let A be finite-dimensional over any field, W=DA, and assume the
full Tachikawa hypothesis Ext_A^{>0}(W,A)=0. Use the canonical
bimodule

    E=Hom_A(W,A),   (a f b)(phi)=f(phi a)b.

Set I=tr_(Aop)(W,A), Q=A/I, and K=DQ. The previously proved
finite-pd branch assumes pd(I_A)<infinity, equivalently
pd(Q_A)<infinity, and gives I=AeA and RHom_A(K,A)=0. Here e is
the sum of primitive idempotents p whose right projectives pA
are injective. This note obtains further consequences of that
branch; it does not establish the finiteness assumption.

## 1. Tensor evaluation on finite-pd right modules

For every finite right A-module Y of finite projective dimension,
there is an isomorphism in the derived category of right A-modules

    Y tensor_A^L E ~= RHom_A(DY,A).                 (1)

To prove it, take a bounded finite projective resolution R of Y
in nonpositive degrees. Its k-dual DR is a bounded injective
resolution of DY in nonnegative degrees. Each term of DR belongs
to add(W), hence has no positive regular Ext by the hypothesis.
Consequently the finite complex Hom_A(DR,A) computes the right
side of (1). This is the finite Ext-acyclic-complex argument; no
unbounded injective complex is substituted for a derived resolution.

For a finite right projective P there is a natural right-module
isomorphism

    P tensor_A E ~= Hom_A(DP,A).                    (2)

For P=pA both sides are pE, with the action on E displayed above.
Additivity and passage to summands prove (2), naturally in P.
Applying it termwise to R gives (1).

The left side of (1) has cohomology only in nonpositive degrees;
the right side only in nonnegative degrees. It follows that

    Tor_i^A(Y,E)=0 for i>0,
    Y tensor_A E ~= Hom_A(DY,A),
    Ext_A^i(DY,A)=0 for i>0.                        (3)

The last vanishing also follows directly by dimension shifting
along a finite injective resolution of DY. The tensor statement
uses the left action on E, not its ordinary right regular action.

## 2. The trace quotient annihilates the entire derived tensor

Now impose pd(I_A)<infinity. By the finite-pd trace result in
Claim 4, K=DQ has RHom_A(K,A)=0, including degree zero. Applying
(1) with Y=Q gives

    Q tensor_A^L E=0.                              (4)

Tensoring I->A->Q with E therefore identifies the multiplication
map as an isomorphism

    I tensor_A^L E ~= E.                           (5)

In particular I E=E; this is a conclusion, not an assumed trace
property. The Tor vanishings for I also follow from (3).

Choose a minimal projective resolution P_E of the left module E.
Since I=AeA, the complex Q tensor_A P_E has finite projective
Q-terms, is bounded above, and is minimal: radical matrix entries
remain radical modulo I. It computes (4), so it is acyclic.
A bounded-above acyclic complex of projectives is contractible.
A minimal contractible complex with finite terms is zero:
the homotopy equation for its identity has image in the radical
of each term, contradicting Nakayama's lemma unless that term
vanishes. Hence

    Q tensor_A P_E^j=0 for every j,
    every term of P_E belongs to add(Ae).           (6)

There is no assertion that P_E is bounded. Its terms are left
projectives Ap labelled by right projective-injective pA. The
modules Ap themselves need not be injective; their Nakayama
images D(pA) are projective-injective on the left.

## 3. The opposite trace is idempotent too

Put I_L=tr_A(W,A). From I E=E and I=AeA one obtains E=AeE.
Therefore every f in Hom_A(W,A) is a sum of terms a e f_i. With
the actual bimodule action this says

    (a e f_i)(phi)=f_i(phi a e).

Each such map factors through W e: first send phi to phi a e,
then apply the restriction of f_i. The left module W e=D(eA)
is projective-injective and contains representatives of all
indecomposable projective-injective left modules. Thus

    I_L=tr_A(W e,A).                               (7)

The reverse inclusion in (7) holds since W e belongs to add(W).
Let f be the sum of primitive idempotents q for which Aq is
injective. Then add(W e)=add(Af), and (7) gives

    I_L=AfA.                                      (8)

In particular both canonical trace ideals are idempotent in this
finite-pd branch. They have not been shown to be equal: e labels
right projective-injectives, whereas f labels left ones. Nor has
finite projective dimension of I_L on the left been proved.

## 4. The remaining obstruction

Equations (4)--(8) control the entire left resolution of E by its
projective types. They do not bound its length. In particular they
do not prove finite left pd of E, finite left id of W tensor_A W,
or Tor_{>0}^A(W,E)=0. Equation (3) cannot be applied with Y=W
unless finite right pd of W is separately established, which under
the Tachikawa hypothesis would already force self-injectivity.

Likewise, idempotence of the two trace ideals does not make either
quotient map homological. No higher Tor vanishing between a trace
quotient and itself has been proved here. The universal trace
finiteness and projectivity steps remain unresolved.

## Canonical implications

Claim 4 gains the finite-pd tensor-evaluation identity (1)--(3),
derived annihilation (4), the supported resolution (6), and
idempotence of the opposite trace (8). These are conditional
proved/agent results, not a universal proof or novelty certification.
No computation engine, manuscript edit, or new data file was involved.
