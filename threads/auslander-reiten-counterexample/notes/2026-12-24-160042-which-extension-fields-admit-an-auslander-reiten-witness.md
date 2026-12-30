# Which extension fields admit an Auslander–Reiten witness?

Date: 2026-12-24T16:00:42+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

One can prescribe exactly which extension fields give failure
of Auslander–Reiten on a single finite-dimensional algebra.
The answer is the same for Tachikawa II on symmetric algebras.
In particular a **fixed algebra over the field of p elements**
can satisfy the conjecture over that field, fail over every
proper finite extension, and yet have smallest witness growing
faster than any computable function of extension degree along
the prime degrees.

Two inputs are [rigid descent](2026-12-24-155309-two-different-rules-for-how-a-change-of-field-can-create-a-counterexample.md)
and the [exceptional cycles](../../representation-at-infinity/notes/2026-12-24-153957-exceptional-modules-of-a-prescribed-minimum-size-by-testing-returns-to-a-root.md).
We add a scalar variable at the root of a cycle. Two blocks
of the relabeling in that construction read the binary digits
of the length. This lets us impose any prescribed polynomial
in that scalar without adding a self-extension. An Euler
calculation rules out all other sources of smaller witnesses.

## 1. The classification

Fix a field k, and consider classes of extension fields L/k,
using the given inclusions. The following are equivalent.

1. The class is the set of L where ARC fails over A_L for
   some fixed finite-dimensional k-algebra A.
2. The class is the set of L where Tachikawa II fails over
   R_L for some fixed connected symmetric k-algebra R.
3. Choose a finitely generated subfield F of k over the
   prime field, a computable sequence of nonconstant
   separable polynomials f_i∈F[t], i≥1, and a Σ⁰₂ set I
   of positive integers. The class is

       { L/k : f_i has a root in L for some i∈I }.                      (1)

In 3, choose an effective presentation of F by a finite
field extension of a rational function field over the prime
field, i.e. finite **degree**, with a basis and multiplication
constants. Equality and arithmetic are computable. We use
I={i:∃u ∀v D(i,u,v)} with D decidable and u,v nonnegative
integers. For a prime field one can just use F=k.

In realizing 1 we may take A connected and CM-free on both
sides, with no right witnesses. Both A and R can be obtained
over F itself. No size bound on the fixed table is asserted.
In fact the two outputs have the same minimum dimension of
a counterexample over each extension, and a description of
all the minima in §6. A witness denotes a **finite**
nonprojective M with

    Ext^{>0}(M,M⊕regular)=0.

Over a symmetric algebra this is the test on M alone.

**Necessity.** Condition 2 implies 1. For 1 take F generated
by the coefficients of the table and its identity, and apply
[the separable descent theorem](2026-12-24-155309-two-different-rules-for-how-a-change-of-field-can-create-a-counterexample.md#2-auslanderreiten-detects-finite-separable-subextensions)
to this F-algebra. For the effectivity assertion enumerate
all nonconstant monic separable polynomials f over F and
write U=F[t]/(f). Accept f if there is a module over A_F⊗_F U
with zero positive Ext into itself and the regular algebra,
nonprojective on **each** nonzero factor. Here A_F denotes
the chosen table over F. Precisely, for every nonzero
idempotent e of U require eM nonprojective, testable by
linear algebra for a given e. All positive Ext tests are
computable one degree at a time. Thus this acceptance test
is Σ⁰₂ by enumerating module matrices and universally testing
degrees and idempotents. If f has a root, its corresponding
field factor embeds and supplies a witness by base extension.
Conversely a finite separable subextension with failure
has an irreducible defining polynomial which passes. This
uses no factorization algorithm for F. It proves necessity.

## 2. A finite way to evaluate a different polynomial at each length

Use the spaces E,B of [the return test](../../representation-at-infinity/notes/2026-12-24-153957-exceptional-modules-of-a-prescribed-minimum-size-by-testing-returns-to-a-root.md#2-comparing-two-orders)
with W=(r,b;c,d) and bars on the inverse, J on B⊕B,
j=1⊕J, and the original letters m,Z. Keep its equation
jR=Dj and the invertibility tests on W,J,1+mZ. Recall that
P_n has E one-dimensional, W advancing through n states
and the root, m=Z=0. For now the notation P_n refers to
these original matrices. Number the state positions
0,…,n−1, so c inserts in position 0 and b reads the last.
Define

    A₀=J₁₁ (1−c b̄),                    A₁=J₁₂.

On P_n with n≥1, A₀ sends a positive position h to 2h
and kills position 0. A₁ sends h to 2h+1. Positions
past the end mean zero. Indeed the two lists visit
alternate positions in the consecutive tour, and b̄
reads the first state. In particular both matrices
strictly increase position on their nonzero columns.

Add one letter z:E→E. We describe fixed additional column
letters E→B with exactly one equation per column letter.
They evaluate polynomials g_n(z) on P_n. A final equation
E→E requires g_n(z)=0 there.

Here are details allowing coefficients from F. Choose
a finite tuple α generating F as a field over its prime
field. Clear denominators so the polynomials to be read
have coefficients in the ring generated by α and the
integers. Use three registers x,y,w with the following
finite list of linear instructions.

* Add y to x. Put y=w, or y=−w.
* Multiply y by any one of the α, or multiply it by the
  input variable on the right.
* Do nothing.

Each is a matrix C_s acting on a register column, with
entries polynomials of degree at most one in the variable.
Leave w unchanged. Start with x=y=0, w=1. These instructions
can build every needed polynomial in x by adding monomials
with signs, using w to reset y. Fix an order on this list,
with s read cyclically. A bit 1 advances the current
instruction to its successor without executing. A bit 0
executes the current instruction without advancing.

For every s introduce a triple Y_s of column letters, each
from E to B. Use the equations

    Y_s = δ_{s,0}(0,0,c)ᵗ + A₀ C_s(Y_s) + A₁ Y_{s−1},                 (2)

where multiplying by the input variable means postcomposing
the column on the right with z. The A_j act on each
column on the left. The final equation is

    b ∑_s (Y_s)_x = 0.                                                   (3)

On P_n the equations (2) determine every column uniquely,
by strict increase of positions, also over dual numbers
when the original matrices are held fixed. At position 0
only register group 0 is active. At position h>0 the active
group and the register entries are obtained by reading
the binary digits of h starting at the most significant
digit. Indeed the unique predecessor is ⌊h/2⌋ and the
last bit selects A₀ or A₁. Thus (3) evaluates exactly
the x-register after reading the digits of n−1. At a
one-dimensional root it is a scalar polynomial g_n(z).
Every requested polynomial, after clearing denominators,
occurs at arbitrarily large computable n. Begin a word
with a 1, rotate by additional ones before each desired
instruction and use a 0 to execute it. Extra terminal
ones do not change x. We use n≥2 for these words.

## 3. The ambient finite algebra and its Euler form

Use [the six-vertex construction](../../representation-at-infinity/notes/2026-12-24-153957-exceptional-modules-of-a-prescribed-minimum-size-by-testing-returns-to-a-root.md#4-a-six-vertex-algebra-and-exceptionality)
with all letters and equations of §2. In particular include
the inverse W̄ with its one defining equation W̄W=1.
Every intermediate product can have a letter and defining
equation, including those needed for (2) and (3). There
are two vertices E,B at each of three layers, with the
links and every letter between successive layers. Impose
commutation with links and use the equations padded to
length two with links. Denote the resulting finite algebra
by C, still of global dimension at most two.

We can and do ensure that all listed length-two relations
are linearly independent. Before layering, for each
equation h=0 from vertex a to vertex b, after reduction
to degree at most two introduce private letters v:a→a,
u:a→b. Require v=0,u=0 and replace h=0 by h+uv=0.
Use no further private letters for the two zero equations.
After layering, the private path is a pivot for that
modified equation. For each new zero letter the relation
of vanishing and the commutation use the two distinct
paths with a link. Each remaining commutation relation
has its own two paths. This proves independence and
does not change any action or extension with invertible
links. It also keeps the quiver connected.

For any two C-modules M,N with invertible links, put
e_M=dim E_M and b_M=dim B_M, reading just one layer.
Then the exact Euler form is

    dim Hom_C(M,N) − dim Ext¹_C(M,N) + dim Ext²_C(M,N) = e_M e_N.        (4)

Indeed the diagonal vertex contributions less the links
leave e_M e_N+b_M b_N. Each letter occurs twice and has
a single commutation relation, so subtract its space
of rectangular maps once. Each auxiliary definition
cancels its own letter, as do W̄, the columns in (2),
z by (3), and the private letters. The remaining entries
for W,J,m,Z and the matrix comparison give

    −(e_M+b_M)(e_N+b_N) − 4 b_M b_N − e_M b_N − b_M e_N
          + (e_M+2b_M)(e_N+2b_N).

Adding gives (4). The formula uses the projective
resolutions of the vertex simples. After the first arrows,
the independent relations count the last projectives
exactly since there are no paths of length three.

At every assigned length n of §2 with a simple scalar
root λ of g_n take the unique columns (2) and z=λ on
P_n. This gives an exceptional C-module P_{n,λ}.
Indeed it is still a brick. In a self-extension reduce
the original matrices over the dual numbers by the
n deletions from the return test. These matrices become
constant because after deletion E has rank one and no
states remain. Then (2) determines the columns and (3)
gives g_n(λ+εa)=0, forcing a=0 by separability. Thus
the extension splits, and (4) gives zero Ext² too.
This argument applies in all characteristics.

## 4. Excluding a length or a scalar

Assign a distinct length n≥2 to each pair (i,u), coding
f_i up to a nonzero multiple as in §2. Order the pairs
computably and choose the lengths strictly increasing,
also above any desired computable lower bound on the
pair. Membership in this list of assigned lengths is
decidable. Call such n active when ∀v D(i,u,v). Each
inactive length can be excluded by a program when the
first failing v appears. Exclude unassigned lengths too,
including 0 and 1.

We must exclude undesired solutions even if they are
not the cycle examples. With p,p* the root inclusion
and projection on E⊕B, let q=1−pp* and set

    a_s = p* W(q W)^{s−1} p,           h_s = p* W⁻¹(q W⁻¹)^{s−1} p.

On a cycle P_n these **first** returns are the identity
exactly at s=n+1 and zero everywhere else. At the slot
s=n+1, for any scalar polynomial g impose the two
invertibility tests

    1−(1−g(z)) a_s,              1+mZ−(1−g(z)) h_s.                    (5)

Use g=0 at every excluded length, and at every length
assigned to (i,u) also print (5) for all polynomials g
over F coprime to f_i. This is computably enumerable,
including when D is still being tested. Each polynomial
can be scaled to have coefficients in the ring of §2.
These tests require only fixed arrow shapes over F.
Indeed include the constants α times the link maps in
the fixed coefficient list, and linearize every polynomial
matrix by partial products as in [the return test](../../representation-at-infinity/notes/2026-12-24-153957-exceptional-modules-of-a-prescribed-minimum-size-by-testing-returns-to-a-root.md#5-making-the-list-depend-on-a-parameter).
An input word can use repeated coefficients. This gives
prime-field output matrices even in the presence of α.
Also impose the initial invertibility tests including
the links. Write 𝒜 for the resulting wide subcategory
of C-modules over a working field L containing F.

Every P_{n,λ} at an active length and root in L passes.
Conversely suppose M∈𝒜 has e_M=1 and its scalar z=λ
is algebraic over F. Consider the first s with at least
one of a_s,h_s nonzero. Such s exists. Until that first
return the ordinary powers and the first returns agree,
by expanding with 1=q+pp* between steps. By the
[deletion argument](../../representation-at-infinity/notes/2026-12-24-153957-exceptional-modules-of-a-prescribed-minimum-size-by-testing-returns-to-a-root.md#3-deletion)
the preceding s−1 slots allow s−1 deletions and the
two returns now equal the first two root blocks on
the shortened action, meaning the root blocks of W
and W⁻¹ respectively. These blocks satisfy r=r² and
(1+mZ)r̄=r̄², with mZ unchanged by deletion. On a
one-dimensional root a nonzero a_s therefore equals
one, and a nonzero h_s equals 1+mZ. If neither ever
occurred the number of states would allow infinitely
many deletions, impossible.

Consequently g(λ)=0 makes at least one matrix in (5)
singular at this slot. The length n=s−1 is active,
and f_i(λ)=0, since otherwise the minimal polynomial
of λ is coprime to f_i. We also have b_M≥n. If b_M=n
the n deletions leave no states, so all original
matrices are the cycle ones up to isomorphism. Thus
M≃P_{n,λ} in this equality case. The same argument
with a zero-dimensional root as in the return test
shows e_M>0 for every nonzero M∈𝒜.

## 5. Excluding all other witnesses

For a nonzero bounded X with cohomology in 𝒜 let l,u
be the least and greatest nonzero cohomology degrees.
In the ordinary construction of [the selection theorem](../../representation-at-infinity/notes/2026-12-24-152915-selecting-the-category-of-exceptions-by-an-enumerable-list-of-maps.md)
every counterexample gives such an X with no positive
self-maps. In the symmetric one it must have a=0 by
the high Ext formula, so gives a pair (X,ξ). In either
case

    0 = Hom(X,X[u−l+2]) ≃ Ext²_C(H^l X,H^u X).                          (6)

The isomorphism follows by truncations since gl.dim C≤2.
In the symmetric case reduction onto this map space is
surjective by the [stable map sequence](../../representation-at-infinity/notes/2026-12-24-144246-prescribing-the-stable-category-of-eventual-self-orthogonality.md#3-all-stable-objects-with-a0).
The obstruction is dual to maps in degree l−u−4, which
vanish by the cohomology range. This explains why the
same necessity holds for all functionals.

Choose a simple subobject M of H^l X and a simple
quotient N of H^u X **in 𝒜**. They exist by finite
length. By the long exact sequences and global dimension
at most two (6) surjects onto Ext²_C(M,N). Hence by
(4) Hom(M,N) is nonzero, so M≃N. Further

    e_M² ≤ dim End M ≤ e_M.

Indeed End M is a division ring, acting unitally on
the nonzero root space, which is therefore a vector
space over it. Thus e_M=1 and (4) forces Ext¹_C(M,M)=0.
The scalar z on M is algebraic over F even when L is
transcendental. Extend to an algebraic closure and
apply [rigid descent](2026-12-24-155309-two-different-rules-for-how-a-change-of-field-can-create-a-counterexample.md#1-a-descent-argument-using-just-linear-equations)
over the algebraic closure of F inside it. The scalar
can be read invariantly by a link and its letter at
the one-dimensional root. Thus §4 applies.

It follows that f_i has a root in L at some active
length n, precisely condition (1). In particular it
was unnecessary to describe every finite solution of
the extra equations (2). The whole test has forced
an actual algebraic scalar at a root of dimension one.

## 6. Exact minima and the two outputs

Take A and R from the selection theorem for this fixed C
over F with no extra shifts and with (1) in
[the minimum size theorem](../../representation-at-infinity/notes/2026-12-24-154222-the-first-cohomology-degree-and-the-exact-minimum-size-of-a-witness.md).
All entries are fixed over F, with C split and the same
radical quotients after extension. Use the prime-field
base for the isolated simple as in the
[earlier field calculation](2026-12-24-155309-two-different-rules-for-how-a-change-of-field-can-create-a-counterexample.md#3-realizing-root-conditions).
That argument gives connectedness and the same descriptions
over arbitrary extensions. CM-freeness on both sides of A
follows by [the shift argument](../../representation-at-infinity/notes/2026-12-24-153416-one-hundred-possibilities-for-left-and-right-homological-vanishing.md#2-how-to-use-the-inputs).

For a witness Y, the minimum size theorem and §5 give

    |Y| ≥ |H^l X| ≥ |M| ≥ 3(n+1),

where n is an active length with a root in L. Conversely
every P_{n,λ} there inflates to a witness of that size
on both algebras by exceptionality. If n₀ is the least
such length, the minimum is exactly 3(n₀+1). Equality
forces all three inequalities to be equalities, hence
Y the inflation of P_{n₀,λ} for a root λ of that length's
polynomial in L. Different λ give different modules by
the root letter. If no such length exists there are
no witnesses. This proves the classification and the
additional assertions at once.

## 7. Examples on one fixed algebra

Take k the field with p elements. A class of its finite
extensions giving failure is specified exactly by a Σ⁰₂
set of positive degrees closed upwards under divisibility.
Necessity follows by enumerating module matrices over
each finite field and using ascent. Conversely, for each
degree i choose an irreducible polynomial of degree i,
effectively by finite search. Its root test on the field
of order p^n is i dividing n, by the elementary description
of the subfields of a finite field. This gives the assertion
by (1), including for symmetric algebras.

Here is a size consequence. For each prime degree q choose
such a polynomial of degree q. Give it one certificate u
for each potential time bound on all halting machines
with indices ≤q, running on blank inputs. Require that
none of them halts after time u, a universal decidable
test over finite times. Some u works for each q. Choose
assigned lengths ≥u. Then ARC and Tachikawa II on the
respective fixed algebras hold at degree one and fail
at **every** larger finite degree. At prime degree q
the matching polynomial can only be that for q. Thus
the minimum witness size is at least the largest halting
time of the first q machines.

For the last statement choose a conventional effective
enumeration of programs by binary description, allowing a
literal integer in binary. This maximum eventually exceeds
every total computable function of q. Indeed for a given
function g use programs with a hardwired m, computing
the maximum of g(j) for j≤2^m, then running longer than
that number. Their indices are bounded by a fixed polynomial
in m+1 since the binary literal costs O(log(m+1)) bits.
For large q use m=⌈log₂ q⌉. Its program occurs by index
q, proving the assertion. Thus even allowing knowledge
of the entire fixed algebra there is no computable size
bound in extension degree along the prime degrees.
In characteristic zero the same size conclusion holds on
the fields ℚ(2^{1/q}) at prime q, by using t^q−2 and
Eisenstein irreducibility. Only the polynomial indexed by
q can have a root there by the tower law.
