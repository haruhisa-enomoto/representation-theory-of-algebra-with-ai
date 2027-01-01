# All four finitistic dimensions infinite with zero positive Hochschild homology

Date: 2027-01-01T08:38:38+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. Result

There is a computable sequence of connected split basic integral
tables indexed by programs e, with the following dichotomy over
every field simultaneously.

* If e halts, the algebra has finite global dimension.
* If e never halts, **all four finitistic dimensions are infinite**.

In both cases its Loewy length is 8, the quiver is loopless, the
positively graded Cartan determinant is 1 and Hochschild homology
vanishes in every positive degree. One may exclude parallel arrows
at Loewy length at most 17 and in addition impose homogeneous
path relations and graded Cartan determinant one at Loewy length
at most 29. In the homogeneous version the grading is the usual
path grading. Thus even under the promise of this dichotomy and
these vanishing tests, deciding which case holds is impossible.

In each table there are constants c>0 and λ>1, independent of
the field and side, such that for each finite module M

    β_n(M) ≥ c λⁿ                  whenever pd M ≥ 2n,               (1)

where β_n is the number of indecomposable projectives in term
n of the minimal resolution. In particular **every** infinite
minimal resolution of a finite module grows at least exponentially,
with a common rate bound on the algebra. In the negative cases
the ordinary singularity categories have no nonzero periodic
objects.

We use the [ordinary global dimension proof](2027-01-01-083505-finite-ordinary-global-dimension-is-undecidable-even-with-hochschild-homology-concentrated-in-degree-zero.md)
and [derived stack identities](2027-01-01-082716-two-stack-symbols-by-derived-tensors-over-one-algebra-of-global-dimension-two.md),
both proved/agent. The same proof of (1) applies to the original
tables of that global dimension proof.

## 2. A reserved stack symbol

Use the machines of §2 of the global dimension proof. Keep the
graph there, except that each stack symbol 0 or 1 now uses a
fixed two-bit code, say 00 or 01 in top-first order. This leaves
11 as an unused code. A push is implemented by two binary pushes
in reverse code order, a pop by two binary pops in code order.
Use private intermediate nodes for each chain and separate pop
chains for each choice. Implement each binary push as two ordinary
edges and each binary pop as one, as before. Thus a whole
instruction takes six edges.

Any surviving sequence of whole instructions still has an actual
machine realization. Starting at the top of each stack, the
initial symbols needed for that finite sequence are requested
in whole valid codes, and the unused tail can be filled with
valid codes. Conversely any actual run gives a surviving walk.
A periodic infinite sequence of whole instructions remains
impossible. The proofs of §§3–7 of the global dimension proof
apply unchanged apart from the length estimates, with

    6h ≤ m ≤ 6h+n+10

in the notation there, since at most five edges at either end
need be discarded to obtain whole instructions after the initial
chain. In particular the Cartan and Hochschild conclusions,
radical and quiver bounds and the finite-global-dimension test
all persist. At the level of binary operations there is still
no nonempty closed walk surviving all repetitions.

Hereafter suppose the machine is immortal. Write A=G⋉I for the
table before subdivision, with G the product of node algebras.
Recall the resolution calculation for any bounded complex X of
finite G-modules inflated to A. For right modules,

    p_A(X)=max{p_G(X),1+p_A(X⊗_G^L I)},

where p is the highest degree detected by derived tensor with
the semisimple quotient. It agrees with projective dimension
on nonzero modules. There is the symmetric formula for left
modules, with I on the left. We put p(0)=−∞. Each surviving
nonnegative-degree walk tensor contributes a lower bound by
its length, and vanishing of all sufficiently long walk tensors
on X ensures p_A(X)<∞.

## 3. Little dimension on the right

There are arbitrarily long **finite halting runs**. Indeed keep
a prescribed finite initial segment of an immortal run and
replace all tape entries beyond the visited interval of that
segment by zeros. The new start is recursive and must therefore
halt by the machine property in the global dimension proof.

Fix such a halting run of length q. Starting from its initial
control v prescribe exactly the initial tape symbols between
the two extreme visited cells, excluding the scanned cell.
This prescribes two finite stack prefixes of total length
l≤q in tape symbols, since the head moves by at most one
per step. All completions give exactly the same q steps and
then halt.

Realize these prefixes in the two factors of R_v=B⊗B by the
products of the binary push complexes, ordered to put the
requested prefixes on top. Use their exterior tensor product,
as a right complex X supported at v. It has terms in degrees
0 through 4l since each bit costs two degrees. The empty product
on a factor is B. Tensoring into the machine graph, a whole
walk survives exactly when compatible with those initial
prefixes. This is the word test of the stack proof with the
prefix pushes prepended. No ambiguity from unused codes is
possible because all inspected symbols belong to the prescribed
prefixes or were written by the machine. The halting run gives
a surviving walk of length 6q and there is a finite bound on
all surviving lengths from X. Hence

    6q ≤ p_A(X) < ∞.

For any finite complex concentrated in degrees 0 through w with
finite p_A(X)=d≥w, a minimal projective resolution P ends in
degree d. The cokernel of P_{w+1}→P_w has projective dimension
d−w when d>w, by exactness above w and minimality. Apply this
with w=4l. It yields a finite right module of projective
dimension at least 2q. This proves infinite little dimension
on the right.

## 4. Little dimension on the left

Use the same halting run and its entire visited interval, now
in **terminal** coordinates. At the terminal control prescribe
the written contents in this interval on either side of the
head. Immediately after each prescribed prefix append the
unused code 11.

Appending the corresponding binary pop modules in order tests
these terminal conditions. Specifically take the product of
the F_i on each factor and their exterior tensor product, viewed
as a left R-module at the terminal control, then inflate. This
is an ordinary finite module Z because each F_i is free on
the right. A product of whole instructions before Z survives
iff its terminal stacks can have the indicated prefixes with
the two reserved symbols. This follows by the stack test on
the concatenation, allowing arbitrary tails. The chosen run
survives, since the two cells just outside the interval are
never visited.

All such surviving instruction sequences have bounded length.
To see this, use the stack model with all four two-bit symbols
temporarily available on the tape. Each moving transition
uses only the two valid codes for writing and inspection.
A stationary transition has the same property. Thus in a
realization of a whole sequence followed by the terminal
tests, the positions with reserved codes just outside the
terminal interval cannot have been visited. Indeed any
visited cell would end with a valid code, whether it was
written and left or is the terminal scanned cell. The head
therefore remained inside that fixed finite interval. There
are finitely many configurations on it, including the head
position and the state. A repetition would give an infinite
periodic transition sequence on an ordinary binary tape,
by filling unused cells with valid symbols. This is impossible.

Allowing a partial instruction at the beginning or the finite
chain of extra nodes cannot remove the bound. In the left
resolution formula the product is taken in traversal order
**ending** at Z, so

    6q ≤ pd_A Z < ∞.

This proves infinite little dimension also on the left, hence
both big assertions. The exact induction and restriction of
§7 of the global dimension proof preserve the projective
dimension of old modules under induction on both sides,
giving all the claims after subdivision too.


## 5. A lower bound at every high resolution degree

A consecutive segment of sufficiently many ordinary edges
either has zero product or has product of the form

    Y ⊗_k (k⊕k[1])                                                      (2)

in the derived category of its endpoint bimodules. The length
threshold a can be chosen once for the graph. Indeed discard
initial and terminal incomplete binary pushes. In each stack
erase operations on the other stack. If a push is immediately
followed by a pop in one of the resulting words, the match
or mismatch identity gives the assertion, by associativity
including the discarded edges. Otherwise each stack changes
sign at most once, from pops to pushes. As in §5 of the global
dimension proof each of the at most three constant-sign
segments cannot repeat an R node. This bounds the length
by a constant depending only on the finite graph, proving
(2). By splitting into consecutive segments it follows that
I^{⊗_G^L r} has the factor

    (k⊕k[1])^{⊗ floor(r/a)}                                             (3)

as a tensor over k, including when the product vanishes.
The statement holds for G-bimodules by taking the direct
sum of the walk decompositions.

Let M be any finite right A-module. Put S=A/rad A=G/rad G,
C=M⊗_A^L G and abbreviate I^{⊗_G^L j} by I_j, with I₀=G.
The ideal sequence gives a triangle over G

    C⊗_G^L I → M|_G → C → .

Here I as an A–G-module is inflated on the left. Tensor the
triangle over G with I_j and then S. Write

    D_j=C⊗_G^L I_j⊗_G^L S.

The middle term after those tensors has homology in degrees
0 through 6(j+1) because gl.dim G≤6. The first and last
terms are D_{j+1} and D_j. The long exact sequence gives

    H_t(D₀) ≃ H_{t−r}(D_r)                for t≥7r+1.                 (4)

Indeed at step j<r one uses t−j≥6(j+1)+2. This holds for
unbounded resolutions by derived associativity, or by using
bounded-below projective representatives throughout. Moreover
dim H_t(D₀)=β_t(M), by minimality and split basicness.
The same argument on the left uses (3) in identical form.

Set D=dim A, so β_{j+1}≤D β_j by bounding the dimension
of the kernel in term j. For sufficiently large n take

    r=⌊n/8⌋,              m=⌊r/a⌋,              s=⌊m/(2D²)⌋.

If pd M≥2n then β_{n+s}≠0, so by (3)–(4) the corresponding
homology of D_r contains a nonzero contribution from some
degree j of (3), 0≤j≤m. Choose j' by moving j into [s,m−s]
by the shortest distance. The same complementary homology
group now contributes with multiplicity at least

    binom(m,s) ≥ (m/s)^s ≥ (2D²)^s,

using n large enough that s>0. The new position on the
left of (4) is n+s+j'−j between n and n+2s. Therefore

    β_n(M) ≥ (2D²)^s / D^{2s} = 2^s.

This proves (1) after reducing c for the finite initial range
of n. For n=0 the assertion is for nonzero M, as usual with
pd 0_module=−∞.

For an expanded algebra A' of §7 of the global dimension proof,
restriction by e takes projectives to projectives. The exact
sequence there gives pd_{A'} M≤max{2,pd_A eM} for left modules
and the analogous right inequality. Restrict a minimal
resolution. The Betti numbers of the restriction are at most
a fixed multiple of the original ones by splitting off disks,
or by reducing the restricted projective resolution modulo
the radical. The multiple can be dim A'. This transfers (1)
after a change in c.

Finally an ordinary periodic singularity object represented
by a shift of a finite module would give an eventual periodic
stable syzygy, by the syzygy colimit description of maps in
the singularity category. Indeed representatives of the
isomorphism and its inverse have both composites equal to the
identities after finitely many further syzygies. Further minimal
syzygies then have bounded dimensions by cancellation of
projective summands. This contradicts (1) unless the object
is zero.
