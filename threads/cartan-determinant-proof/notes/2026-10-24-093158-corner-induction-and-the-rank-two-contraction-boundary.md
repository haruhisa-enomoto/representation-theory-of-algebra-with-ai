# Corner induction and the two-simple boundary for radical-quotient contractions

Date: 2026-10-24T09:31:58+09:00
Agent: /root/geometric_orientation (construction); /root (proposed mechanisms); /root (integration)
Constructing agent: /root/geometric_orientation
The local-corner reduction and induction characterization were suggested
by /root; the statements and complete arguments below develop them.
Status: proved/agent; not independently audited or owner-checked.

This note develops the existence hypothesis of Claim 108, as recorded in
[the contraction theorem](2026-10-24-091819-radical-quotient-subalgebras-preserve-cartan-determinants.md).
The source condition is characterized below without assuming universal
existence. An explicit all-field failure appears in the companion
[flat-family note](2026-10-24-093158-radical-quotient-contractions-fail-in-a-flat-quadratic-family.md). No algebra or module
computation is used.

All modules are finite-dimensional right modules. Let A be a finite-
dimensional basic algebra over an arbitrary field k, with primitive
orthogonal idempotents e_1,...,e_n, projectives P_i=e_i A, and simples
S_i=top P_i. The structural results do not require A to be split. Their
application to Claim 108 uses its split basic scope. Write J=rad A.

## 1. Exact corner-induction characterization

Fix s, put f=1-e_s and R=fAf, and assume f!=0. Regard fA as an
(R,A)-bimodule. For any right A-module Q there is a multiplication map

    epsilon_Q:Qf tensor_R fA -> Q,
              qf tensor fa |-> qfa.                       (1)

Theorem. The following conditions on Q are equivalent.

1. Q has a finite projective A-resolution with every term in add(fA).
2. X=Qf has finite projective dimension over R, the map (1) is an
   isomorphism, and Tor_i^R(X,fA)=0 for every i>0.

Whenever these hold,

    pd_A Q=pd_R(Qf).                                       (2)

For Q!=0, the common projective dimension is nonnegative. The zero module
may be omitted from dimension statements. If r=pd_R X<infinity, it suffices
to check the Tor vanishing for 1<=i<=r.

Proof. The functor (-)f is exact: it takes the direct summand of a module
cut out by the idempotent f. For i!=s,

    P_i f=e_i R,
    (P_i f) tensor_R fA ~=P_i,                             (3)

the latter isomorphism being multiplication. Apply (-)f to a resolution
as in condition 1. It gives a finite projective R-resolution of Qf.
Tensoring this resolution with fA recovers the original A-complex term
by term, by the natural isomorphisms (3). Its positive homology vanishes,
so all the stated Tor groups vanish. Its degree-zero homology is Q, with
the natural identification being epsilon_Q. This proves condition 2.

Conversely, take a finite projective R-resolution of X=Qf. Tensor it with
fA. The Tor vanishings make the augmented complex exact, and epsilon_Q
identifies its last module with Q. Every resulting term lies in add(fA),
which proves condition 1.

For (2), choose the minimal A-resolution supplied by condition 1. Its
terms remain in add(fA): cancellation of contractible summands in a finite
projective resolution does not introduce new projective types. The corner
radical is

    rad R=fJf.                                            (4)

Indeed fJf is nilpotent and R/fJf is the semisimple corner of A/J. Hence
restricting the minimal A-resolution by (-)f gives a minimal R-resolution:
its matrix entries remain radical. Every nonzero term stays nonzero, since
it is a sum of P_i with i!=s. The two lengths are therefore equal. QED.

In derived language, condition 2 says precisely that the derived counit

    (Qf) tensor_R^L fA -> Q

is an isomorphism and Qf is perfect over R. The underived statement above
keeps its three separate requirements visible. No homological-epimorphism
or stratifying-ideal hypothesis on the whole corner is required, and none
is asserted: the Tor vanishings concern this particular module Qf.

The elementary parts of (1) also distinguish two finite approximation
conditions. The map epsilon_Q is surjective exactly when Q=QfA. It is an
isomorphism exactly when Q has a presentation

    F_1 -> F_0 -> Q -> 0,             F_i in add(fA).        (5)

For one direction apply (-)f to (5), then tensor back using (3) and right
exactness. For the other, tensor a projective presentation of Qf over R
and use epsilon_Q. Thus generation away from s alone is weaker than the
required presentation, and a presentation alone does not give the higher
Tor vanishings or finite corner projective dimension.

When pd_A Q is finite, the resolution condition in the theorem is also
equivalent to

    Ext_A^j(Q,S_s)=0 for every j>=0.                        (6)

Indeed Hom_A(-,S_s) has zero differentials on a minimal projective
resolution; its j-th term is nonzero exactly when P_s occurs in degree j.
This argument works over a nonsplit basic algebra as well: the nonzero
endomorphism division algebra of S_s replaces k in the multiplicity
calculation. Under gldim A=d<infinity, only 0<=j<=d need checking.

## 2. A map-level recipe for the desired quotients

Let U=rad P_s, and suppose U is generated by f, namely U=UfA. Put T=Uf
and let

    theta:T tensor_R fA -> U                               (7)

be multiplication. This is surjective by the stated assumption.

Then the nonzero quotients Q of U satisfying the theorem in Section 1
are obtained exactly as follows. Choose a surjective R-map

    pi:T -> X !=0

such that

    pd_R X<infinity,
    Tor_i^R(X,fA)=0 for i>0,
    (pi tensor 1)(ker theta)=0.                            (8)

Set Q=X tensor_R fA. The last condition in (8) makes pi tensor 1 descend
to a map

    U -> Q,                                               (9)

which is surjective because pi tensor 1 is surjective. This is the actual
required quotient map, not only an equality of dimension vectors. Also
Qf~=X, so Q!=0. The counit for an induced module is an isomorphism here:

    (X tensor_R fA)f ~= X tensor_R R ~=X.

Together with the first two conditions of (8), Section 1 shows that Q
has a finite resolution avoiding P_s.

Conversely, given a quotient phi:U->Q with such a resolution, restricting
phi to f gives a surjection pi:T->Qf. The multiplication square for phi
commutes. Identifying Q with Qf tensor_R fA by Section 1, that square
says exactly that (pi tensor 1)(ker theta)=0. The remaining conditions in
(8) follow from the same theorem. This proves the asserted exhaustion.

The hypothesis U=UfA is equivalent to Hom_A(U,S_s)=0, since U/UfA has
no simple top except possibly S_s; if it is nonzero, it has a simple
quotient S_s. Equivalently, using Section 4 below, it is
Ext_A^1(S_s,S_s)=0. The recipe is stated with this explicit condition;
no no-loop theorem is used or needed in its proof.

Condition (8) separates three genuine obligations: finding a finite-
projective-dimension quotient over the corner, preserving its resolution
under tensor induction, and making the induced quotient respect the
relations in the source multiplication map theta. Finite global dimension
of A alone has not supplied these obligations here.

## 3. The local-corner obstruction and the exact two-simple reduction

Lemma. Every finite-dimensional module of finite projective dimension
over a finite-dimensional local algebra R is projective.

Proof. Finitely generated projectives over R are finite free modules.
Suppose a minimal finite free resolution has positive length m. Its last
map R^b->R^a is injective, b>0, and all its matrix entries lie in rad R.
Choose z!=0 with (rad R)z=0. Such an element exists: if rad R=0 use z=1;
otherwise use any nonzero element of the last nonzero power of rad R.
The vector in R^b with z in one coordinate and zero elsewhere is killed
by the matrix. This contradicts injectivity. Thus the minimal resolution
has length zero. QED.

Corollary. Let A have exactly two simple modules, indexed s and t. Any
module Q having a finite projective resolution supported only on P_t is
isomorphic to P_t^m for some m>=0.

Proof. Here f=e_t, so R=e_t A e_t is local. By Section 1, Qf has finite
projective dimension over R. The lemma makes it free, say Qf~=R^m, and
the counit gives Q~=R^m tensor_R e_t A~=P_t^m. Equivalently, applying
(-)e_t directly to the minimal A-resolution gives the impossible finite
minimal free resolution in the lemma unless its length is zero. QED.

Consequently, for a two-simple algebra A of finite global dimension and
a fixed s, the following conditions are equivalent:

- there is a nonzero quotient Q of rad P_s satisfying
  Ext_A^j(Q,S_s)=0 for every j>=0;
- rad P_s has a nonzero projective direct summand;
- rad P_s has a direct summand isomorphic to P_t, t!=s.

For the first implication, Q is projective by the corollary, so the
quotient map rad P_s->Q splits. Conversely a projective direct summand
of rad P_s cannot contain P_s: an injective map P_s->rad P_s would
contradict dim P_s>dim rad P_s. Thus it is a sum of copies of P_t, and
projection onto one such summand gives the desired Q and Ext vanishing.

This does not prove that such a summand always exists. It shows that
Claim 108's more general quotient premise offers no additional existence
flexibility in rank two. The companion flat-family note supplies a two-simple source without
projective radical summands, refuting universal applicability of the
premise. The criterion here remains available for individual sources.

More generally, the same conclusion holds at any vertex s for which the
corner R=fAf has the property that every finite-projective-dimension
R-module is projective. Section 1 then makes every module resolved away
from s projective. Hence genuine nonprojective radical quotients require
the deleted-vertex corner to have a nonprojective module of finite
projective dimension. This is a source obstruction stronger than the
mere possibility of a nonzero signed Euler row.

## 4. Exceptional simples and projective radicals

The exact sequence

    0 -> rad P_s -> P_s -> S_s -> 0

gives, for all j>=0, natural isomorphisms

    Ext_A^j(rad P_s,S_s) ~= Ext_A^(j+1)(S_s,S_s).           (10)

For j>0 these are dimension shifting. For j=0, the map
Hom_A(S_s,S_s)->Hom_A(P_s,S_s) is an isomorphism: every map to S_s
factors through the top of P_s. The long exact sequence then gives
the same conclusion.

Thus, provided rad P_s!=0, the particular choice M=0, Q=rad P_s in
Claim 108 works exactly when all positive self-Ext groups of S_s vanish.
For a split basic algebra this says that S_s is exceptional. If it holds,
the contraction bound specializes to

    gldim B<=gldim A+pd_A(rad P_s).

If pd_A S_s<=1 and rad P_s!=0, its radical is projective and contains no
P_s summand, so it also satisfies the criterion directly. For a two-simple
finite-global-dimension algebra, the converse implication from vanishing
positive self-Ext to pd S_s<=1 holds by Section 3: rad P_s must be
projective. If rad P_s=0, the simple is already projective and supplies
no nonzero quotient for this contraction.

The twenty-five-dimensional tensor example from Claim 108 falls outside
the local-corner obstruction: its selected nonprojective quotient has a
two-term resolution through two distinct retained vertices. The theorem
of Section 1 therefore forces its three-vertex corner to have a
nonprojective finite-projective-dimension module. This is a consequence
of the earlier constructing proof, not an independent recheck of it.

## Scope and remaining existence problem

These results characterize the available quotients by actual induction
maps and corner homology, identify the exceptional-simple sufficient
case, and prove an exact collapse to projective summands in rank two.
They do not produce an eligible quotient in an arbitrary source.

For a general vertex the residual source problem is to construct a
nonzero X and pi in (8), or to establish a different source replacement
that supplies them. Neither finite pd_A of all source modules nor a
formal signed Cartan row supplies the finite corner resolution, its Tor
compatibility, or the factorization through theta automatically.

## Canonical implications

Claim 109 records the corner-induction characterization and the exact
rank-two equivalence with projective radical summands. Claim 108 remains
a valid sufficient contraction theorem; its source condition now has
three explicit corner obligations and a proved failure of universal
availability in the companion family.
