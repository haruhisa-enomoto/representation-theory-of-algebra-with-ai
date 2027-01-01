# Finite global dimension quadratic in algebra dimension over every field at once

Date: 2027-01-01T07:02:43+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

For every s≥1 there is one associative integral table of
rank 264s+4 whose specialization A over **every** field
is split basic, connected, has 46s+2 simple modules, and

    (rad A)³=0,                264s²+19s−2 ≤ gl.dim A < ∞.               (1)

The global dimensions have order exactly quadratic by
the n²−n bound of [Zimmermann-Huisgen](https://doi.org/10.1006/jabr.1993.1205)
with n simple modules, or by the upper estimate used below.
For instance s=1 gives dimension 268 and global dimension
at least 281. All quivers here are loopless.

Use the [quadratic global dimension construction](2027-01-01-070056-quadratic-global-dimension-when-the-radical-cube-vanishes.md)
at proved/agent status, especially the graph calculation
of §2. See §1 there for comparison with Tang,
[hexagon:2612.00441v1, Part VII](https://hexagonmath.org/pdf/2612.00441v1#page=74),
the earlier refutation of the
[Happel–Zacharia dimension bound](../../fd-atlas-problem-resolution/status/FDA23-043.md).
For scalar parameters that calculation already gives
quadratic growth in algebra dimension over infinite fields.
Here the distinct labels are **lengths**. They affect
the matrices in projective resolutions through the
polynomial z²+z, which sends −1 to 0 and fixes 0 over
every field. This keeps the total dimension linear in
the number of labels without assuming a large field.

## 1. A line with three arrows

Use H on vertices 0,…,h, with three arrows p,q,r on
each forward step. Products are in composition order.
At every pair of consecutive steps keep two independent
length-two positions. The products, expressed in their
two coordinates, are specified by the rows

    r p − p q,                        r q − p r + p q.                  (2)

Precisely, a pair of arrows has as its first and second
coordinates its coefficients in these expressions. In
particular p q has coordinates (−1,1). Kill every longer
product. Thus dim H=6h−1.

For each length a with 1≤a≤h take the module Y_a
supported on its first two positions h−a and h−a+1,
one-dimensional at each. It is the cokernel of the
following first differential. Use projective P_i=H e_i
in left modules. In degree zero take P_{h−a} and
in degree j≥1 through a take

    P_{h−a+j} ⊗ W_j,                  W₀=k,        W_j=W_{j−1}².

The coefficients of the degree-j map along the arrows
p,q,r are

    P, Q, R=X_{j−1} P : W_j→W_{j−1},

where P,Q now denote the coordinate projections and

    X₀=−1,                 X_j = ( 0        1 ).
                                  ( X_{j−1} −1 )

The upper and lower rows are on the two copies of W_{j−1}.
These formulas give a minimal resolution. Indeed the map
from the top to the first layer is injective and, when
a next step exists, the two rows of (2) on input coordinates
(v,w,u) for p,q,r in W_j are

    P u−Q v,                   Q u−R v+Q v.

They give a surjection with kernel parametrized by
(v,w) and u=X_j v. This is exactly the next top. The
maps also hit all second layers of their targets, and
the last source is simple projective up to multiplicity.
This proves exactness and the asserted support. In the
cokernel the p and r coordinates at the first step
agree and q acts by zero.

For φ(z)=z²+z one has

    φ(X_j) = diag(X_{j−1},X_{j−1}).

In particular every eigenvalue of X_j over an algebraic
closure maps under φ^j to −1. No eigenvalue is common
to X_j and X_i for i≠j, since after −1 every further
iterate is zero.

## 2. Pairing two lines

Use a second line Hᵒᵖ on the right of H, with vertices
numbered in its own opposite direction, so h on the
first line is a sink and h on the second a source.
Form the triangular algebra Γ by adding an Hᵒᵖ–H-bimodule
M from the first line to the second. Its spaces, indexed
by second-line vertex then first-line vertex, are

    M_{h,h}=k²,              M_{h,h−1}=k²,             M_{h−1,h}=k².

These use two connecting arrows, with coordinates u,v
at (h,h). A right multiplication by first-line arrows
from this space is given by the two output coordinates

    p u−q v,                     q u−r v+q v.                          (3)

Here the notation again specifies coefficients. For
example right p takes u to the first coordinate, and
right q takes v to minus the first plus the second.
Use exactly the same coefficients on the left by
the corresponding second-line arrows. Kill all other
arrow actions. These rules give a bimodule since successive
actions, including mixed actions, vanish. The two output
spaces are spanned by the products. Thus Γ has radical
cube zero, dimension 12h+4 and global dimension at most
2h+1 by the vertex order.

Inflate Y_a on the first line to a left Γ-module. On
the second line take the corresponding right Γ-module
Z_b defined by the same H-module Y_b on Hᵒᵖ. We claim

    Z_b ⊗ᴸ_Γ Y_a ≠ 0     iff   a=b,

and in the nonzero case the highest homology degree
is 2a+1.

In fact the tensor is

    (Z_b ⊗ᴸ_{Hᵒᵖ} M ⊗ᴸ_H Y_a)[1].

To see this, induce the resolution of Y_a from H to Γ.
Its projection to the original complex has kernel M
tensored with that resolution, supported on the second
line. The derived tensor by Z_b kills the induced terms.
On the kernel it agrees with derived tensor over Hᵒᵖ,
since those vertex projectives are projective also over
Γ. This gives the formula.

Before the shift there are just two degrees, a+b and
a+b−1, by the three positions of M. The upper term
consists of two copies of W_b⊗W_a, with coordinates
u,v. Each of the two lower summands has the dimension
of one copy, since at the corresponding end the preceding
W has half the dimension. By (3) the kernel of the
differential to the first-line lower summand is

    u=(1⊗X_a)v.

Indeed its two equations recover the two coordinates
of u. For the second-line summand the equation is
u=(X_b⊗1)v. A possible totalization sign multiplies
one whole pair of equations and is immaterial. Thus
the square differential is invertible exactly when
X_a and X_b have disjoint spectra, as seen by
triangularization. This proves the claim over every
field.

## 3. The global dimension

Put h=17s and m=12s. Use m additional vertices as in
§2 of the cited quadratic global dimension proof, with
left and right inputs at vertex i given by

    Y_{5s+i−1},                        Z_{5s+i}.

Both are killed by the square of the radical of Γ.
The graph is exactly m→m−1→⋯→1, proving finite global
dimension. Each transition j+1→j contributes at least
2(5s+j)+3, since the top Tor degree is 2(5s+j)+1.
At vertex 1 the final contribution is at least 5s+1.
Indeed pd_Γ Y_{5s}≥5s by restricting the resolution
calculation to the first line. Restriction here takes
projectives to projectives or zero. Consequently the
simple at vertex m has pd at least

    ∑_{j=1}^{m−1} (2(5s+j)+3) + 5s+1
         = (12s−1)(22s+3) + 5s+1 = 264s²+19s−2.

Each additional vertex costs five dimensions. The full
counts are

    dim A=12h+4+5m=264s+4,              n=2(h+1)+m=46s+2.

The coefficients of all actions are 0,1 or −1. The
position rules specify a free integral table, with the
same basis and identities in every field. This proves (1).
