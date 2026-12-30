# Both universal-extension tests are essential

Date: 2026-09-09T14:10:35+09:00
Agent: codex
Status: proved/agent

## Statement

The two tests in Claim 127 are independently necessary, even for
tau-tilting-finite algebras with exactly three bricks. In particular,
rigidity of B, uniqueness of its brick quotient detecting Ext, and
functorial finiteness of every wide subcategory do not make one universal
extension tau-rigid. The failure can occur entirely in the map into Ext^2.

All proofs below hold over every algebraically closed field. Modules are
right modules, paths are multiplied in traversal order, and arrow actions
are described as linear maps in the arrow direction.

## A rigid brick with a unique witness

For n>=2 let A_n have vertices s,t, a loop x at s, an arrow a:s -> t,
and relations

    x^n=0,   x a=0.                                    (1)

Its basis consists of e_s,e_t,a,x,...,x^(n-1), so dim A_n=n+2.
The element x is central and nilpotent: both products with a vanish.
It acts as zero on every brick. Thus the bricks of A_n are exactly the
three bricks of A_n/(x), the path algebra of s -> t:

    I=S_s,  J=S_t,  B=(k --1--> k),                     (2)

with x acting as zero. This uses only the elementary classification of
one linear map by its rank. Consequently A_n is tau-tilting finite,
by the standard brick-finiteness criterion. Functorial finiteness of
all wide subcategories can also be checked directly. The only possible
semibricks are the empty set, the three singletons, and {I,J}.
Their extension closures are respectively zero, Filt(I), Filt(J),
Filt(B), and mod A_n. Here Filt(I) is mod R_n on vertex s, Filt(J)
is add(J), and Filt(B)=add(B) by rigidity, proved below. Each of the
three middle categories has only finitely many indecomposables and is
therefore functorially finite. Every wide subcategory is the extension
closure of its simple objects, so this list is exhaustive.

Write R_r=k[x]/(x^r). Define

    E_r(s)=R_r,   E_r(t)=k,   a=augmentation,            (3)

for 1<=r<=n. The loop acts by multiplication by x. Thus E_1=B and
E_n=P_s, the indecomposable projective at s. Every endomorphism of E_r
is multiplication by an element of R_r at s, with its constant term
acting at t. Hence

    End(E_r)=R_r.                                      (4)

The projective cover E_n -> E_r has kernel x^r R_n supported at s.
There are no maps from a module supported at s to B, because a acts
injectively on B. Every map P_s -> I kills xP_s. Taking Hom into B
and I therefore gives

    Ext^1(E_r,B)=0,
    dim Ext^1(E_r,I)=1 if r<n, and 0 if r=n.            (5)

In particular B is rigid but not tau-rigid. Its only nonzero proper
quotient is I, so I is its unique brick quotient detecting Ext^1(B,-).
We also have Hom(I,B)=0 and Hom(B,I)=k.

For r<n, the sequence

    0 -> I -> E_(r+1) -> E_r -> 0                      (6)

uses the last source basis vector x^r for the inclusion. It is nonsplit,
since E_(r+1) has local endomorphism ring. By (5), it represents a basis
of Ext^1(E_r,I). For r=1 it is exactly Claim 127's universal extension.
Nevertheless E_2 is not tau-rigid when n>=3, since Ext^1(E_2,I)=k and
I is a quotient of E_2.

## The failed map is the second-extension map

Let xi denote (6) for r=1. For every brick quotient Q of B, the first
test

    Hom(I,Q) -> Ext^1(B,Q),   h |-> h_*xi               (7)

is surjective: the only possibilities are Q=I and Q=B, and the maps
are respectively an isomorphism and a map to zero.

The syzygy of I is xR_n direct-sum J. Its maps to I form a line,
and restrictions from P_s are zero. Hence Ext^1(I,I)=k, represented
by V=(R_2,0). Put L=Omega B=xR_n, a module of length n-1 supported
at s. Its projective cover has kernel I direct-sum J, so

    Ext^2(B,I)=Ext^1(L,I)=k.                           (8)

Under dimension shifting, Yoneda multiplication

    Ext^1(I,I) -> Ext^2(B,I),   eta |-> eta xi          (9)

is pullback along the top projection L -> I. This projection lifts
through V -> I exactly when n>=3: a map from the cyclic module of
length n-1 to R_2 can hit its top exactly in that case. Therefore (9)
is an isomorphism for n=2 and is zero for every n>=3. This also follows
from (5) and the long exact sequence of xi.

For Q=B, the other second-extension test has zero source. Indeed
Ext^1(I,B)=0: the maps Omega I -> B come only from the summand J,
and are restrictions of maps P_s -> B. Thus the five-dimensional
example n=3 satisfies every test in Claim 127 except injectivity in
(9). This failure occurs with a rigid B and its complete set of brick
quotient witnesses consisting of the single proper quotient I.

## Iteration and the covering module

The only brick quotients of E_r are I and B. There is no nonzero map
E_r -> J because its arrow a is onto. Consequently, for every r<n,
I is again the unique quotient-minimal witness. Successive universal
extensions by it are exactly

    B=E_1, E_2, ..., E_n=P_s.                          (10)

The last term is projective; every earlier term fails tau-rigidity by
(5). Thus this procedure requires exactly n-1 extension steps despite
the number of bricks always being three and the number of simples two.
The radical-image quotient of P_s is B, while its kernel xP_s is a
uniserial I-filtered module of length n-1. Its endomorphism radical has
nilpotency index n. The final kernel is therefore not a semisimple
object of Filt(I) when n>=3.

These bounds vary the algebra. They give no unbounded iteration over a
single fixed algebra. Moreover ann(B)=(x) has dimension n-1. In
particular these examples do not establish the same obstruction for
faithful bricks in a minimal brick-infinite algebra.

## A separate failure of the first test

Let C=k(s -> t) tensor_k k[z]/(z^2). Equivalently its quiver has loops
x at s and y at t, one arrow a:s -> t, and relations

    x^2=y^2=0,   x a=a y.                              (11)

It has dimension six. The central nilpotent element x+y annihilates
every brick, so again its bricks are exactly I,J,B from (2), with the
loops acting as zero. The same five semibricks list all wide
subcategories. The categories Filt(I) and Filt(J) are each mod R_2
on one vertex. The category Filt(B) consists exactly of the modules
with a invertible, and is also equivalent to mod R_2. Thus each proper
nonzero wide subcategory has two indecomposables, and all wide
subcategories are functorially finite.

Here Omega B is isomorphic to B, with its inclusion in P_s having
image zP_s. Every map from P_s to I or B kills that image. Therefore

    Ext^1(B,I)=Ext^1(B,B)=k.                           (12)

The only quotient-minimal witness is still I: B has I as a proper
quotient detecting Ext. Its universal extension is the module E with
source R_2, target k, source loop multiplication by x, target loop
zero, and arrow augmentation. Its endomorphism ring is R_2. Its
projective cover has kernel J, giving

    Ext^1(E,I)=0,   Ext^1(E,B)=k.                      (13)

For the second equality, Hom(J,B)=k and restrictions from Hom(P_s,B)
are zero on this kernel. Thus E is not tau-rigid. The first test at
Q=B is the nonsurjective map

    Hom(I,B)=0 -> Ext^1(B,B)=k.                        (14)

All other tests pass. At Q=I the first map is an isomorphism and the
second is injective by Ext^1(E,I)=0. At Q=B the second has zero
source, since Ext^1(I,B)=0. To verify that last equality directly,
Omega I has source k and target R_2, with its arrow hitting xR_2;
every map Omega I -> B factors through the top at t and extends to
P_s. Unlike the first family, B in this example is not rigid.

## Verification

The [QPA verifier](../../../experiments/brick-semibrick-bicompact/verify_universal_quotient_extension_obstructions.py)
checks (3)--(6), the lifting test for (9), and the separate tensor
example over GF(2), GF(3), and GF(5), for n=2,3,4,5. It checks 42
modules E_r across the three fields, the displayed extension maps,
projective identifications, and the relevant Hom and Ext dimensions.
These finite checks audit the formulas; the proofs above establish
the unrestricted field and n statements. The
[computation manifest](../../../results/brick-semibrick-bicompact/2026-09-09-universal-quotient-extension-obstructions.md)
records the exact command and local JSON output.

## Canonical implications

Claim 127's two tests are sharp even under all-wide functorial
finiteness. A rigid brick with only one detecting proper brick quotient
can require a nonsimple filtered extension kernel. The second-extension
injectivity condition cannot be discarded or inferred from finiteness
of the witness monobrick. The example also prevents a bound on this
iteration based solely on rank or the number of bricks.

The extra faithfulness and minimality available in a putative campaign
counterexample remain possible sources of a stronger theorem. None of
the four full-scope targets is resolved by these examples.
