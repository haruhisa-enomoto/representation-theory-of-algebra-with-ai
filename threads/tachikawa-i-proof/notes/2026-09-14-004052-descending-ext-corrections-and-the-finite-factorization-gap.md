# Descending Ext corrections and the finite-factorization gap

Date: 2026-09-14T00:40:52+09:00
Agent: /root
Status: proved/agent

Let A be a finite-dimensional algebra over any field k, put W=DA,
and assume Ext_A^{>0}(W,A)=0. Modules are left modules. In this
note the class

    P = {Y in Mod A : Ext_A^r(W,Y)=0 for every r>0}

includes arbitrary modules. Write L_i=Omega_A^i W, with L_0=W,
and F=Thick_mod A(proj A union inj A).
Fix resolutions and extension representatives as needed; no
functorial choice of the approximations is asserted.

The [previous calculation](2026-09-14-002504-universal-extensions-and-the-trace-quotient-syzygy.md)
identified lower Ext groups introduced by an ascending sequence
of minimal corrections. Those groups do not obstruct finite-range
vanishing: correcting degrees in descending order always works.
The remaining issue is finite factorization of the resulting
all-degree approximation. The argument below does not assume
projectivity over the trace quotient or vanishing of the groups V_s.

## 1. A correction of one degree, with no lower-degree hypotheses

Fix i>=0 and a finite module N. Choose a k-basis e_1,...,e_t
of Ext_A^1(L_i,N), and use it to form an extension

    0 -> N -> E -> L_i^t -> 0.                              (1)

If that Ext group is zero, use t=0 and the identity N->N.
Then the map in the long exact sequence

    Ext_A^i(W,L_i^t) -> Ext_A^(i+1)(W,N)                     (2)

is surjective, where Ext^0 means Hom. Indeed, let theta_i
be the canonical i-extension from the first i steps of the
projective resolution of W; theta_0 is the identity of W.
Its coordinate copies in the domain of (2) map to
e_j composed with theta_i. These classes form a basis by
source dimension shifting. This comparison needs no vanishing
assumption on the lower Ext groups of N.

For r>i, target dimension shifting and the Tachikawa hypothesis
give

    Ext_A^r(W,L_i) = Ext_A^(r-i)(W,W) = 0.                  (3)

For i=0 this is injectivity of W. For i>0, shift through
0->L_j->P_(j-1)->L_(j-1)->0, using Ext_A^{>0}(W,P_(j-1))=0;
all degrees used before reaching W are at least two.
Consequently (1) satisfies

    Ext_A^(i+1)(W,E)=0,
    Ext_A^r(W,N) -> Ext_A^r(W,E) is an isomorphism
        for every r>i+1.                                  (4)

Lower degrees may change. Formula (4), not their preservation,
is what permits a descending correction.

## 2. A nested finite-range construction

For every finite M construct monomorphisms

    M=E_0 -> E_1 -> E_2 -> ...

as follows. At stage n>=1, start with E_(n-1) and apply (1)
successively for i=n-1,n-2,...,0, using the current module N
at each step. Let E_n be the final module of this block, and
write u_n:M->E_n and C_n=coker u_n. Then

    Ext_A^r(W,E_n)=0                       for 1<=r<=n,
    Ext_A^r(W,u_n) is an isomorphism        for r>n.          (5)

Each correction clears one degree and leaves every higher
degree unchanged. Induction on the descending block and then
on n proves (5), including that the displayed isomorphism is
induced by the actual embedding u_n.

The module C_n has a finite filtration with factors finite sums
of L_0,...,L_(n-1). All these syzygies belong to F. Moreover

    C_n in F,
    Ext_A^r(C_n,Y)=0 for r>0 and every Y in P,
    Ext_A^r(W,C_n)=0 for r>=n.                              (6)

The second assertion follows from
Ext_A^r(L_i,Y)=Ext_A^(r+i)(W,Y)=0 and extension closure.
The third follows from (3) and the same filtration. In
particular all positive regular Ext of C_n vanish, because
A belongs to P under the Tachikawa hypothesis. For n>=2 the
long exact sequence and (5) also give

    Ext_A^r(W,C_n) = Ext_A^(r+1)(W,M) for 1<=r<n.            (7)

These finite cokernels therefore have controlled, not uniformly
bounded, Ext amplitude as n varies.

## 3. The all-degree union and its special approximation property

Identify the monomorphisms with inclusions, and set

    H_M = union_n E_n,
    C_M = H_M/M = union_n C_n,
    eta_M: M -> H_M.

Every term of a projective resolution of the finite module W
can be taken finitely generated. Thus Ext_A^r(W,-) commutes
with filtered colimits: Hom from those terms commutes with
the colimit, and filtered colimits are exact. Equation (5)
therefore gives H_M in P. This is a module of at most countable
k-dimension.

There is also all-degree orthogonality in the other direction:

    Ext_A^r(C_M,Y)=0 for every r>0 and every Y in P.         (8)

Here is an explicit check for the infinite cokernel. Its chain
of finite submodules can be refined so that each successive
quotient is a finite sum of the L_i. For an extension
0->Y->Z->C_M->0, its pullback to every finite stage splits
by (6). Choose the sections compatibly. Given one section on
a stage, the difference from the restriction of a section on
the next stage is a map into Y. It extends to the next stage,
because Ext^1 of the successive quotient into Y is zero.
Adjust the next section by this extension. The union of these
compatible sections splits the original extension. Hence
Ext_A^1(C_M,Y)=0.

For higher degrees, P is closed under injective cosyzygies:
if 0->Y->I->Y'->0 with I injective and Y in P, then
Ext_A^r(W,Y')=Ext_A^(r+1)(W,Y)=0 for r>0. Target dimension
shifting now reduces every positive degree in (8) to the
first-degree case.

Thus

    0 -> M -> H_M -> C_M -> 0                              (9)

is a special left P-approximation in arbitrary modules:
H_M belongs to P, and every map M->Y with Y in P extends
to H_M because Ext_A^1(C_M,Y)=0. This assertion tests all
modules Y in P, not only finite ones. Taking Y=A in (8)
also gives, naturally,

    Ext_A^r(H_M,A) = Ext_A^r(M,A) for every r>0.             (10)

The construction removes Ext from W without removing the
positive regular Ext of M.

## 4. Exactly when the constructed map has a finite factorization

For every finite M the following conditions are equivalent:

1. Ext_A^r(W,M)=0 for all sufficiently large r.
2. eta_M factors through some finite Y in P.
3. The construction stabilizes at a finite stage; H_M is finite.

For 2=>1, write eta_M=b a with M->Y->H_M and Y finite.
Since Y is finitely presented, b factors through some E_N.
Since E_N->H_M is monic, the resulting equality of maps into
H_M gives an equality already in E_N:

    u_N: M -> Y -> E_N.

Applying Ext_A^r(W,-) for r>N makes Ext_A^r(W,u_N) both an
isomorphism by (5) and zero because Y belongs to P. Hence
Ext_A^r(W,M)=0 for r>N. This argument uses the finite middle
module, not finite presentation of M alone.

For 1=>3, choose d>=0 such that Ext_A^r(W,M)=0 for r>d.
Equation (5) puts E_d in P (with E_0=M if d=0). Every
subsequent correction has zero Ext class, so the stipulated
choice t=0 makes all subsequent maps identities. Finally
3=>2 follows by taking Y=H_M.

In particular, if H_M is a filtered colimit of finite modules
belonging to P, finite presentation of M factors eta_M through
one of them. That would imply all three conditions above.
This assertion allows arbitrary transition maps in that colimit;
it is not restricted to a union of submodules.

## 5. Application to the universal target

Put R=A/rad A and use the preceding construction for M=R.
In a minimal projective resolution P_bullet of W, applying
Hom_A(-,R) gives zero differentials. Also Hom_A(P_r,R) is
nonzero whenever P_r is nonzero. Therefore eventual vanishing
of Ext_A^r(W,R) is equivalent to finite projective dimension
of W.

Under the Tachikawa hypothesis this implies W projective.
For completeness, if its finite minimal resolution had a last
nonzero term P_d with d>0, the last regular Ext would be
nonzero. Otherwise every map P_d->A would extend to P_(d-1).
An embedding of P_d as a summand of some finite A^t would
then extend coordinatewise, making P_d->P_(d-1) split.
Minimality puts its image in rad P_(d-1), which cannot contain
a nonzero projective direct summand of P_(d-1). This is a
contradiction. Finally projectivity of DA gives self-injectivity
of A, by finite duality and the projective/injective count for
finite-dimensional algebras.

Consequently, under the Tachikawa hypothesis,

    A is self-injective
      iff eta_R factors through a finite module in P
      iff H_R is finite
      iff P consists of filtered colimits of its finite modules. (11)

For the last equivalence, filtered-colimit closure of P was
proved in section 3. If the stated generation holds, apply it
to H_R and use section 4. Conversely, for self-injective A
the module W is projective, P=Mod A, and every module is the
filtered union of its finite submodules.

In any hypothetical counterexample, Ext_A^r(W,R) is nonzero
in every positive degree. Every block E_(n-1)->E_n is then
proper: its first correction must remove a nonzero group.
Thus H_R is countably infinite-dimensional and belongs to P,
but eta_R does not factor through any finite member of P.
In particular no finite submodule of H_R containing eta_R(R)
belongs to P, and H_R is not a filtered colimit of finite
members of P. No actual counterexample is asserted.

## Canonical implications

The trace-quotient kernel from the preceding note is not a
necessary obstruction to clearing finitely many Ext degrees.
Descending corrections always clear them. There is even an
explicit all-degree special approximation, but in arbitrary
modules. A proof by this route must establish finite
factorization of eta_R, or another genuinely finite approximation;
closure of P under filtered colimits is insufficient.

These constructions and implications are proved/agent and
make no novelty claim. They do not establish the finite
factorization, generation assertion in (11), or self-injectivity.
The universal goal remains open. No new literature inputs,
computation engine, data files, or manuscript edits were involved.
