# A single matrix algebra in a three-vertex construction over every field

Date: 2026-12-24T03:11:39+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

We give a bounded presentation for the [three-vertex construction](../../gorenstein-symmetry-counterexample/notes/2026-12-12-112521-a-proper-wide-copy-of-an-entire-three-vertex-module-category.md)
of Codex (proved/agent). The original uses five tensor positions and
a parameter chosen sufficiently large after fixing the operations
on these positions. Here one position of size 229 suffices. The
main simplification is to store the old arrows as rows and columns.
Their product is a table of paths. Reading its diagonal permits one
to impose all the equations on the same table, including the
instructions for reading it.

We use only the simultaneous lifting and vanishing results from
the present thread for the homological conclusions. The following
presentation and its verification are self-contained. We do not
claim optimality of the numerical bounds.

**Theorem.** Over every field k there is a split basic connected
algebra R with three simples, Loewy length at most six, and
dimension at most 176,975,616, with the following properties.

* The little and big finitistic dimensions are two on the left
  and infinite on the right.
* Finite right modules include a sequence starting at a nonzero
  projective with Ω M_{j+1}≅M_j for all j≥0 and at most exponential
  dimension.
* Every module in either Gorenstein class is projective or
  injective, respectively, in arbitrary dimensions on both sides.
  The quotient by projectives and injectives is zero.

The construction uses one prescription with integer coefficients
for the arrows, relations and matrices, interpreted over the given
field. It concerns an algebra with small numbers of simple modules
and radical layers. The dimension bound is large.

## 1. The two algebras to be constructed

For a presentation with quadratic or lower equations in letters,
write B for the unital algebra and A for the directed algebra with
vertices 0,1,2 and copies of every letter on both steps, together
with an extra arrow u on each step. Write x_a for the arrow 0→1
of name a and y_a for the arrow 1→2. Use composition order. The
relations are

    y_a x_u = y_u x_a         for each letter a,

and all displayed equations of B with ab replaced by y_a x_b,
a by y_a x_u and 1 by y_u x_u. A presentation uses only a finite
list of polynomials, with no closure under consequences when making
this homogeneous list.

We give a presentation for which

    B ≅ M_m(A),                   m=229.                                (1)

More precisely a left B-module has underlying space k^m⊗ₖZ for
a left A-module Z, naturally after the isomorphism provided by the
matrix units. Conversely the action formulas on k^m⊗ₖZ recover Z
and all its maps. These formulas work for arbitrary modules. We
specify them for the generators by equations that force the formulas.

## 2. Matrix units, controls and old arrows

Use indexed letters p_i,q_i for 1≤i≤m, with p₁=q₁=e a single
letter. Impose the indexed equations

    q_i p_j=δ_{ij} e,             Σ_i p_i q_i=1.                         (2)

Then p_i e=p_i and e q_i=q_i by multiplying by the sum. Thus
p_i q_j are the matrix units with first corner e. On all modules
p_i and q_i are E_{i1}, E_{1i} on the m positions.

All other letters will be called scalar letters, referring just
to their single name in the list. There are 22 among them called
controls C, with prescribed scalar matrices (c_{ij}) and indexed
equations

    C = Σ_{i,j} c_{ij} p_i q_j.                                        (3)

They are the cyclic shift K of the m positions, a projection P
onto the positions assigned tags below, eight diagonal matrices
D_l giving the eight bits of i−1, and twelve matrices specified
in Section 4. Equations (2),(3) are the entire indexed list.
Everything else below is a scalar equation.

Use z₀,z₁,z₂,t with six equations

    z₀²=z₀,   z₂²=z₂,   z₀z₂=z₂z₀=0,   t=z₀+z₂,   z₁=1−t.

Here the two zero products count separately, as they do in
the presentation. Require each of z₀,z₂,X_u,Y_u,Y_e to commute
with K and e. We count the two equations for each of these
five letters. Commutation forces a uniform diagonal matrix since
K and e generate the full matrix algebra. In particular the
common space Z decomposes as Z₀⊕Z₁⊕Z₂ by the z's.

Use the following six letters to store maps. Impose the left
and right label projections in the table separately, for instance
z₁ X_p=X_p=X_p z₀. For a row U impose eU=U, and for a column
U impose Ue=U. Thus there are three equations on each letter.

| Letter | Source and target labels | Positions | Entries |
| --- | --- | --- | --- |
| X_p | 0→1 | row | x_{p_i} |
| Y_p | 1→2 | row | y_{p_i} |
| X_q | 0→1 | column | x_{q_i} |
| Y_q | 1→2 | column | y_{q_i} |
| X_s | 0→1 | row | x_a at tag a |
| Y_s | 1→2 | column | y_a at tag a |

Use tag 1 for u and distinct tags thereafter for all scalar
letters. Write τ(a) for the tag of a. Set

    X_s P=X_s,                P Y_s=Y_s,
    X_p e=e X_q,              Y_p e=e Y_q,
    X_s e=e X_u,              e Y_s=Y_u e,             Y_p e=e Y_e.

Thus the old arrows in the two positions named e agree, and the
uniform diagonal letters have exactly their indicated old entries.
The last two arrays vanish off the tags. No one has to identify
the **action of a letter** with the **entry at its tag**. The
entries of the six arrays are the old arrow maps, which at this
point have only their stated sources and targets.

## 3. Reading the indexed equations

Use the two slides on the indexed letters and the two tests for
(2) as follows, with one new letter R₀.

    Y_p X_u=Y_u X_p,           Y_q X_u=Y_u X_q,
    R₀=Y_s X_u,                Y_q X_p=Y_e X_u,         Y_p X_q=e R₀.

The middle product Y_q X_p is the whole table of old products.
The product Y_p X_q sums the matching entries in the first corner,
where e R₀ is y_u x_u.

For each control C use one additional letter L_C and two equations

    L_C=Y_p C,                 L_C X_q=q_{τ(C)} R₀.                    (4)

On the left in the second equation we obtain the weighted sum
Σ c_{ij} y_{p_i} x_{q_j} at the first corner. On the right we
obtain y_C x_u there. Thus (4) reads exactly the homogenization
of (3), regardless of the weights. No other entries are involved.
The definitions of R₀ and the L_C are among the scalar equations.

## 4. Reading the scalar equations using the diagonal of one matrix

The following instructions involve twelve control matrices C from
Section 2, in three groups of four. Give them the names
A_j,B_j,C_j,E_j for j=1,2,3. Use six letters with definitions

    L_j'=A_j Y_s + B_j Y_q,          R_j'=X_s C_j + X_p E_j.

These matrices are respectively a column and a row. Form their
sum of products, with two additional letters, by

    N'=L₁' R₁' + L₂' R₂',              N₀=N' + L₃' R₃'.

To impose vanishing of the diagonal of N₀ use four further names
per bit. For l=1,…,8 put

    H_l=1−D_l,       V_l=D_l N_{l−1},          W_l=H_l N_{l−1},
    N_l=V_l D_l + W_l H_l.

Finally impose N₈=0. The two projections preserve a matrix entry
at each step precisely when the row and column bits agree. Thus
these equations impose exactly the desired diagonal condition,
in every characteristic. All the equations in the present section
are **scalar equations**, with at most three terms after moving
one side to the other. This finishes the list of equations before
choosing the numerical control data.

### Counting the positions

| Source | Scalar letters | Scalar equations |
| --- | ---: | ---: |
| z's and t, with commutations counted below | 4 | 6 |
| controls including K, P and the eight D_l | 22 | 0 |
| X_u,Y_u,Y_e and the ten commutations | 3 | 10 |
| six arrays and their support | 6 | 18 |
| P on the two arrays, duplicates and first tags | 0 | 7 |
| R₀, slides for p,q and tests of (2) | 1 | 5 |
| L_C and (4) | 22 | 44 |
| three groups of column and row, then N',N₀ | 8 | 8 |
| bits and the final zero | 32 | 33 |
| Total | 98 | 131 |

Use the first 99 positions as tags, including u. Give the 131
scalar equations one row each and use 98 further rows for the
homogeneous slides of all scalar letters. The total is 229.
Every scalar equation is a sum of at most three signed terms.
In its homogenization a letter alone uses x_u as right factor,
and a constant uses y_u x_u. Every left factor comes either from
Y_s or from Y_q. Indeed the only indexed letters used on the left
are e and q_{τ(C)}, and e is q₁. Every right factor comes either
from X_s or from X_p, using e=p₁. The same assertions hold for
the slides of the scalar letters.

### Choosing the entries

For term j in row i, select the prescribed left factor by a single
entry in row i of A_j or B_j in the required column, using its
coefficient as the entry. Select the right factor by a single 1
in column i of C_j or E_j in the required row. All unspecified
entries are zero. Missing terms require no selections. Now (N₀)_{ii}
is exactly that row's expression in the old arrows. This works also
when the row tests an equation using one of the twelve control
letters. The row uses the **old arrows** of those names. Their
numerical matrices are prescribed only in the indexed equations
(3), whose homogeneous tests were already provided by (4).
Thus the choices are finite and do not depend recursively on their
own values. The signs are valid also when 1=−1.

## 5. Verification and dimensions

Given a B-module, Sections 2–3 recover old arrows satisfying
the indexed slides and homogenizations. Section 4 imposes all
remaining homogeneous laws of A. Conversely on any left A-module Z
put the matrix units and controls on k^m⊗ₖZ, take the label
projections, fill the six arrays and take the uniform operators.
All further letters are determined by their displayed definitions.
Equations (4) and the two tests of (2) follow from the old laws,
and the diagonal of N₀ vanishes for exactly the reason just proved.
Thus this is a B-module. A B-map respects all matrix units and
label projections, so it is the amplification of a triple of maps.
The arrays force exactly the old intertwining conditions, and all
other letters are then respected. This proves (1), including the
underlying-space identification, by taking natural endomorphisms
as in [Section 3 of the lifting theorem](2026-12-24-025647-lifting-three-term-complexes-through-a-presentation.md).

There are n=(2m−1)+98+1=556 arrows on each step of A. Among
the homogeneous relations, the n−1 slides, the m²+1 relations
from (2) and the 22 relations from (3) are linearly independent.
Indeed the slides can first be detected on the monomials y_u x_a
for a≠u. Then the control relations have their individual y_C x_u
and the sum relation has y_u x_u. Finally the q_i p_j products
are distinct. Thus

    dim A ≤ 3+2n+n²−(n−1)−m²−1−22 = 257232.

Put the representation of B on all three vertices of A with both
u maps identities. This exact fully faithful self-embedding F
has extension-closed image since its image is precisely where
both arrows act invertibly. Its bimodule J=F(A) is a sum of 3m
regular modules on the right. All simple multiplicities are m.
Also gldim A=2 since the algebra is directed on the three levels
with genuine quadratic relations. The split square-zero extension

    R=A⋉J

therefore has dimension (1+3m) dim A. The global dimension two
argument of [the vanishing note](2026-12-24-025512-a-missing-extension-class-can-force-the-quotient-to-vanish.md) applies. So
do Sections 1,2,5 of [the sequence construction](2026-12-24-025821-from-a-wide-self-embedding-to-an-infinite-sequence-of-finite-syzygies.md).
Indeed the only required presentation properties there were
precisely (1), the two-step homogenization, and the identification
of the underlying space. This proves all assertions.
