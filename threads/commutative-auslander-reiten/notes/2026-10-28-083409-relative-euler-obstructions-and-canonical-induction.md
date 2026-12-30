# Relative Euler obstructions and canonical induction

Date: 2026-10-28T08:34:09+09:00
Agent: /root
Status: proved/agent. Not independently audited or owner-checked;
novelty is unassessed.

The graded parameter ladders escape the Euler obstruction attached
to their original ring. A different derivation nevertheless excludes
all split canonical covers on their unchanged underlying modules.
The argument applies to finite modules over positive-dimensional
Noetherian local coefficient rings as well.

## 1. Inner commutators over a split local endomorphism ring

Let (A,m,k) be a commutative Noetherian local ring with coefficient
field k, and let M be a nonzero finite A-module. Assume

    E=End_A(M) is local,       E/J≅k,       J=rad E,

compatibly with the coefficient field. For every Z∈E and every
nonzero λ∈k, the equation

    [Z,H]=λH,       H∈E,                                (1)

forces H=0.

Indeed, write Z=c·1+j with j∈J. Equation (1) gives H∈J;
if H∈J^n it gives H∈J^{n+1}. Hence H lies in every J^n.
The algebra E is a finite A-module and mE⊂J. Since E/mE is
a finite-dimensional local k-algebra, J^s⊂mE for some s.
Krull intersection for the finite A-module E gives

    ⋂_n J^n ⊂ ⋂_n m^n E = 0.

This proves the assertion. When A is Artinian, J is nilpotent and
the last step is immediate. No completeness hypothesis is used.

## 2. A positive grading on the added algebra

Suppose char k=0 and T=⊕_{d≥0}T_d is a graded central A-algebra
with T_0=A. Centrality is essential here: every T-action operator
must be A-linear. No finiteness or commutativity assumption on T
is otherwise needed. Give M any compatible T-action; it need not
be a graded module.

Let δ(t)=d t for t∈T_d be the relative Euler derivation, which
vanishes on A. The derivation extension on M⊕M is

    t·(x,y)=(tx,ty+δ(t)x).                               (2)

If (2) splits, its connection Z is A-linear because δ|_A=0.
For homogeneous t∈T_d, the connection identity says

    [Z,H_t]=d H_t,                                       (3)

where H_t is the T-action of t on M. Section 1 implies H_t=0
for every d>0. Conversely, if T_+M=0, the extra term in (2)
vanishes and the sequence splits. Thus

    (2) is nonsplit exactly when T_+M≠0.                 (4)

If T_+M=0, M is inflated through the graded augmentation T→A.
Inflation induces an injection

    Ext_A¹(M,M) → Ext_T¹(M,M):                           (5)

an A-extension is a T-extension via the augmentation, and any
T-linear splitting would be A-linear.

Consequently, if Ext_A¹(M,M)≠0, no compatible action of any such
T can make M rigid. A rigid T-action on an M with the stipulated
endomorphism ring must have T_+M=0 and Ext_A¹(M,M)=0.

This is a relative grading, with the entire ring A in degree zero.
It requires no grading or Euler connection for A or M. In
particular it is different from the obstruction of claim 85.

For a split square-zero extension T=A⋉I, put I in degree one.
The argument works in every characteristic: the only nonzero
weight used in (3) is one. Thus a nonzero action of I always
supplies the nonsplit self-extension (2), whereas a zero action
retains (5). The ideal I may be any central A-module, including
a canonical module when one is available.

## 3. Consequences for the graded parameter ladders

The modules L_q from
[claim 86](2026-10-28-081615-dual-number-connections-and-graded-parameter-ladders.md)
are absolutely indecomposable, their endomorphism rings have
residue field k, and Ext_R¹(L_q,L_q)≠0. Therefore every compatible
action of a positive graded central R-algebra with degree-zero
part R remains nonrigid, for every q≥1.

This includes every split square-zero enlargement R⋉I with an
arbitrary, possibly nonzero action of I. In particular the canonical
cover R⋉DR cannot repair an unchanged L_q, even though that
cover is Gorenstein and makes regular-target Ext vanish automatically.

It also includes every finite iteration of split canonical covers
starting from R. To see the grading, start with R in degree zero.
If A is finite-dimensional and positively graded over R, the dual
DA has its usual graded A-module structure. Shift its grading by
an integer larger than the largest degree of A. The resulting
grading on A⋉DA has degree-zero part R and puts its whole new
ideal in positive degrees. Repeating this construction gives the
required relative grading on every finite iteration.

Tensoring R with any connected nonnegatively graded k-algebra is
covered for the same reason. An additional construction that
destroys this relative grading is not covered merely because an
earlier stage had it.

For a successful split canonical action, a change to an underlying
R-module whose endomorphism ring is no longer split local is
therefore necessary. Over the present finite-dimensional split
setting, this means leaving these unchanged indecomposable inputs.
It is not sufficient: the next section excludes a natural such
module change as well.

## 4. Canonical induction preserves the existing self-extensions

Let A be a finite-dimensional commutative local k-algebra, put
T=A⋉DA, and let M be a finite A-module satisfying

    Ext_A^i(M,A)=0             for every i>0.              (6)

Consider the changed module X=T⊗_A M. Finite duality gives

    Tor_i^A(DA,M)≅D Ext_A^i(M,A)=0.

Thus tensoring an A-free resolution of M with T gives a T-free
resolution of X. Adjunction and the A-module decomposition
T=A⊕DA give, for every i≥0,

    Ext_T^i(X,X)
      ≅ Ext_A^i(M,M) ⊕ Ext_A^i(M,DA⊗_A M).              (7)

In particular every pre-existing first self-extension remains.

There is also an explicit description of the ordinary endomorphism
ring. Put E=End_A(M) and V=Hom_A(M,DA⊗_A M). Then

    End_T(X)≅E⋉V.                                      (8)

The split map E→End_T(X) sends f to T⊗f. A map corresponding
to V sends the M summand into DA⊗M and vanishes on DA⊗M,
so two such maps compose to zero. The mixed products give the
natural E-bimodule structure on V, proving (8).

If E is local, (8) is local. Canonical induction therefore
preserves indecomposability; if E/J=k it preserves that residue
field as well. If X were free over T, tensoring along T→A would
make M free over A. Thus induction of a nonfree indecomposable
M satisfying (6) gives a nonfree indecomposable module, but cannot
remove a nonzero self-Ext group.

For the input L_q, (6) holds in every positive degree. Canonical
induction is therefore excluded, including an attempt to extract
a different indecomposable summand of its output. The final ring
T is self-injective, so taking further syzygies or cosyzygies of
this output preserves its positive self-Ext groups. Adding finite
free summands does not remove the obstruction either. Repeating
canonical induction retains the same problem at every stage.

## 5. Remaining construction requirements

The two excluded operations are different. An arbitrary action
of a split canonical ideal on the unchanged L_q is excluded by
the relative Euler extension. Inducing to the canonical cover
changes the module, but is excluded by the Ext decomposition (7).

A different module with decomposable restriction to the original
ring, or a genuinely nonsplit or differently related acting
algebra without the relative grading, remains outside these
arguments. Such a construction still needs all-degree self-Ext
and regular-target control. No counterexample or universal ARC
proof is obtained.

## Canonical implications

Add claim 87 for the relative Euler obstruction and canonical
induction. Amend the present description of claim 86: the ladders
remain explicit graded regular-orthogonal inputs, but unchanged
actions of positive graded enlargements and canonical induction
cannot repair them. The new theorem uses no finite calculation;
the coefficient family retains its previously recorded provenance.
