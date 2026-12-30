# All right actions on projective left columns

Date: 2026-10-15T06:50:29+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked

## Outcome and scope

The zero-reverse-action assumption in
[the projective-column theorem](2026-10-15-064102-projective-left-columns-and-zero-reverse-actions.md)
can be removed. Over its base with m≥2 parallel arrows and one return
arrow, EVERY crossed extension with single socle-path image and
kernel B e_1⊗N satisfies Gorenstein symmetry, for arbitrary finite
right B-modules N and all compatible primitive lifts.

If either regular injective dimension is finite, then necessarily
N≅e_1B, the two-dimensional right projective. This necessary
condition does not assert finiteness for every lift with that N.
In particular, Ne_1 of dimension at least two forces BOTH regular
dimensions infinite. This closes both the 37-dimensional changed
right-action input and the 52-dimensional three-forward-arrow
matrix inputs constructed below.

The proof of the previously open side is a three-degree minimal
LEFT dg-module argument. It uses the actual right reverse-arrow
action, the Euler constraint, and a socle-multiplicity inequality.
The ordinary counterexample goal is unresolved.

All algebras are over an arbitrary field k, D denotes field duality,
and paths multiply in traversal order. Right modules describe N;
the hypothetical finite model of DE below is LEFT-handed.

## 1. Data and the easy orientations

Use

    S=k(0 --a_0,...,a_(m-1)--> 1 --b--> 0)/(ba_i : all i),
    t=a_(m-1)b,       B=S/(t),       L=B e_1,       m≥2.

Let h:M→S be any crossed map with image kt and actual kernel

    K=L⊗_k N

for a finite right B-module N. Set E=(M→S), A=[[S,S],[M,S]], and

    r=dim Ne_0,       s=dim Ne_1.

The base S has global dimension two. Claim88 transfers both dg
dual-perfection tests exactly to the ordinary regular dimensions.

If s≥2, claim96 immediately excludes right perfection of DE, because

    K e_1=B e_1⊗k^s,       e_1Be_1=k.

If s=0 or 1, the dg cross-module e_0Ee_1 is free of rank m over
e_1Ee_1. For s=0 this corner is k. For s=1 it is k⊕kε with |ε|=-1,
and multiplication takes the m generators a_i to the basis w_i⊗z
of e_0Ke_1, where z spans Ne_1. The actual primitive lift lies at
(0,0), so neither this cross-module nor its differential has extra
terms. Claim93 therefore gives symmetric dual perfection for s≤1,
without any assumption on Nb.

It remains to exclude LEFT perfection when s≥2.

## 2. Euler compatibility and right socles

The Euler-dimension matrix of the right projectives of E is

    C = [ m(1-r)  m(1-s) ]
        [   1-r     1-s ].

If DE is perfect on either side, the rational row and column spaces
of C must agree, as in the numerical test of claim87. When s≥2,
C has rank one and equality is equivalent to

    r=ms-(m-1),       t_0:=r-s=(m-1)(s-1)>0.             (1)

Here t_0 is a dimension, distinct from the socle path t.

If the right socle of N meets both vertices, claim89 excludes left
dual perfection: it would imply DB≅K as LEFT B-modules, although
DB has sincere left socle and L, hence K, has socle only at 0.

If the right socle of N is supported only at 1, then Nb=0, because
every nonzero element in Nb is a right-socle vector at 0. The
preceding projective-column theorem already excludes left perfection
in this case.

The only remaining case is

    soc(N)_right is supported only at 0.                (2)

Then b:Ne_1→Ne_0 is injective. Write

    W=Ne_1,       V=Nb≅W,       T=Ne_0/V.

Thus dim W=s and dim T=t_0. The relations ba_i=0 make every a_i
kill V. The relation a_(m-1)b=0 and injectivity of b force
a_(m-1) to act by zero on all N. The remaining a_i induce linear
maps T→W. Additional right-socle vectors at 0 correspond exactly
to their common kernel in T.

## 3. A hypothetical left model has only three generator degrees

Assume DE is left-perfect and choose a finite minimal left
projective dg model P, using the model lemma of claim89. Its
cohomology is DB in degree zero and DK in degree one. Under (2),
the top of the left module DK is supported only at 0. Thus the
greatest generator degree is one, with cells E e_0 only in that
degree, and at least one such cell.

Filter P by generator degree. Its first cohomology page has B and
K rows, d_1 induced by radical degree-zero coefficients, d_2 from
B to K, and no later differentials. All K-row terms, and all their
d_1 cohomology, are direct sums of L: right multiplication on
K=L⊗N acts on N alone.

Suppose the least generator degree is g<0. Every lowest cell is
E e_1; an E e_0 cell would supply a surviving right-socle class
in total degree g-1. Let p>0 be their number, and let u be the
number of E e_0 cells in degree g+1.

The outgoing K-row map of the lowest cells is a scalar matrix
D_0:k^p→k^u tensored with the injection b:W→V. Vanishing of
H^(g-1)(P) forces D_0 injective. The right-socle classes in the
degree-(g+1) cells E e_0 are closed under every outgoing radical
coefficient. No d_2 can enter that row from generator degree g-1.
Vanishing of H^g(P) therefore forces D_0 surjective and also
forbids any additional socle of N outside V. Consequently

    u=p,       D_0 invertible,       soc(N)=V.            (3)

On the B-row, the map out of the lowest cells is consequently
right multiplication by b, in p copies, up to an invertible scalar
matrix. Its kernel is

    (k a_(m-1))^p = L_0^p.                              (4)

If g≤-2, d_2 would have to kill (4) and also exhaust its target
in K-row generator degree g+2, since that target has total degree
g+1<0. But that target is a sum L^d, whereas the image of (4)
is semisimple at 0. Since L has nonzero top at 1, surjectivity
forces d=0, leaving (4) alive. This contradiction proves g≥-1.

Let p now denote the number of degree-minus-one cells; allow p=0.
Write v for the number of degree-zero E e_1 cells, u for the
number of degree-zero E e_0 cells, and q for the degree-one
E e_0 cells. The same socle argument gives u=p also when p=0.
Thus the complete possible model is

    degree -1: (E e_1)^p;
    degree  0: (E e_0)^p ⊕ (E e_1)^v;
    degree  1: (E e_0)^q,       q>0.                     (5)

For p>0, (3) also holds. Nothing about the primitive lifts has
been discarded: they can enter the d_2 in this model.

## 4. Two necessary inequalities

The K-row of (5), after factoring out L, is a vector-space complex

    W^p → (Ne_0)^p⊕W^v → (Ne_0)^q.

The first map identifies W^p with V^p in the middle term. The
middle cohomology must vanish: its total degree is -1, and no
d_2 can enter it. Thus the induced map

    T^p⊕W^v → V^q                                      (6)

is injective. Its target is V^q because the degree-zero maps
from E e_0 to E e_0 are cycles a_i b and those from E e_1
to E e_0 are multiples of b. Hence

    t_0 p+s v ≤ s q.                                   (7)

The terminal K-row cohomology is L^d with

    d=rq-t_0p-sv ≥ (r-s)q=t_0q.                        (8)

The only possible incoming d_2 is from the bottom B-row (4).
It has image of dimension at most p, contained in the L_0-socle
of L^d. After that differential, the quotient is the higher
filtration submodule of H^0(P)=DB. Since soc(L)=L_0^m while
soc(DB) contains only one L_0, it follows that

    m d-p ≤ 1.                                         (9)

This inequality allows the largest possible cancellation by the
actual d_2, so it imposes no vanishing assumption on the lifts.

By (7), p≤s q/t_0. Combining with (8) gives

    m d-p ≥ (m t_0-s/t_0)q.                             (10)

For m≥2, s≥2 and t_0=(m-1)(s-1), the coefficient on the right
is strictly greater than one except at (m,s)=(2,2).
Indeed for m=2,s≥3 it equals 2(s-1)-s/(s-1)>1.
For m≥3, t_0≥2 and s≤t_0+1, giving the same strict inequality.
Since q>0, (10) contradicts (9).

## 5. The remaining dimensions m=s=2

Here r=3 and t_0=1. If p=0, (8) gives d≥q>0, already
contradicting (9). Thus p>0 and (3) says soc(N)=V.

Only a_0:T→W can be nonzero, since a_1 acts by zero.
It is injective because T is one-dimensional and there is no
additional socle outside V. Choose a basis so its image is
a line U⊂W. The injection (6) has the form

    T^p⊕W^v → W^q,

where the W^v map is 1_W tensored with a scalar matrix D_1,
and the T^p image lies in U⊗k^q. Injectivity forces D_1 to
have rank v. After quotienting its image, the T^p map still
has to be injective into U⊗(k^q/im D_1). Consequently

    q≥p+v.

Equation (8) now gives

    d=3q-p-2v≥2p+v,
    2d-p≥3p+2v≥3,

contradicting (9). This completes the left-dual exclusion
for every s≥2. With Section 1, both duals are nonperfect
in that range.

## 6. The only coefficient that can have a finite regular side

For s=0, the same rank-one Euler test would require
r=1-m<0, which is impossible. Thus both duals are nonperfect.

For s=1 and r≠1, C has horizontal row space and nonhorizontal
column space, again excluding both duals. The remaining
dimension vector is r=s=1. If Nb=0, the preceding theorem
still excludes both duals. If Nb≠0, b is an isomorphism and
every a_i acts by zero, so

    N≅e_1B.

This proves the necessary coefficient condition stated at the
start. For this coefficient, the free cross-module in Section 1
still gives symmetric dual perfection, for every compatible lift.
We do not assert that every such lift has finite regular dimensions.

Therefore ALL the displayed ordinary contexts satisfy GSC.
A finite regular side, if present, occurs only in ordinary
dimension 8m+12 and is accompanied by a finite opposite side.

## 7. Actual changed inputs and evidence scope

The changed two-forward-arrow coefficient was N=U_3⊕e_1B, where
U_3 is the uniserial module along a_0,b. It has dimension vector
(3,2), nonzero right reverse action, and ordinary dimension 37.

For m=3, a different coefficient has two-dimensional spaces T,W,
Ne_0=T⊕V with V≅W, b:W→V the identity, and

    a_0:T→W is the identity,
    a_1:T→W is an arbitrary matrix Φ,
    a_2=0.

All arrows kill V. This has dimension vector (4,2), ordinary
dimension 52, and dg Euler matrix

    [ -9 -3 ]
    [ -3 -1 ].

Thus it passes the Euler row-space test and has no extra right
socle at 1. Sections 3–4 nevertheless exclude its intended finite
opposite side for every matrix, field and compatible primitive lift.

Disposable GF(5) probes used qpa-rust 0.2.1 with a passed preflight.
They tested one dimension-37 input and three dimension-52 inputs
(diagonal, nilpotent Jordan and irreducible Φ), through degree five.
No complete left dual terminated. The initial presentation had
redundant arrow generators; substituting the implied paths gave
an admissible presentation before any homological calculation.
The script and output remain under
.research-scratch/gorenstein-symmetry-counterexample/2026-10-15-projective-preinjective/.
The finite prefixes are not the infinity proof and are not promoted.
No data/ files were produced.

The fixed projective-left-column construction is now closed even
with nonzero right cycles. A new candidate must change that left
bimodule factorization, the pairing image, the base relations or
the dg amplitude. No qualifying asymmetric finite dual is supplied.

## Canonical implications

Strengthen claim125 to every right B-action, keeping the zero-action
note as the first constructing argument. Replace the open nonzero-b
qualification in ACTIVE.md and LEDGER.md. The general column
obstruction in claim96 and the different injective-column theorem
in claim122 remain independently useful. The campaign is active
and unresolved; no independent or owner audit is asserted.
