# Submodules of powers of a path module and the two-repetition test

Date: 2026-12-22T19:45:51+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

## Statement

Use any field k. Take a path in a finite quiver, allowing repeated
vertices and arrows. Write D for its representation with one basis
vector e_i at each position 1≤i≤m. Index from the bottom. Each arrow
acts by sending e_{i+1} to e_i when that step bears its name and
to zero otherwise. We can work over any bound quiver algebra through
which D factors. All submodules and maps on its direct sums are
tested on the quiver. The sum J of the arrows is the downward shift.
In particular D is uniserial with submodules D_i on positions 1 to i.

Consider configurations

    (H,X),    X ⊆ D⊗H a submodule,

with H a finite-dimensional k-space. A map is a linear map on H
carrying X into the indicated submodule after tensoring by D.
Use the exact structure given by exactness on H and on X. A brick
has division endomorphism ring. Its rank here means dim H.

Write [i,j] for the segment on positions i through j, including
vertices and arrows. Matching means equality of these words.
A period p of a segment [i,j] is an integer 1≤p<j−i+1 such that

    [i,j−p] and [i+p,j] match.

This includes a possible match of single vertices. On a segment
of length l, a period p gives an endomorphism J^p of that section,
using its truncated shift. The test is the existence of a segment
with **least period p, 2p<l, and a further period q distinct from
p and 2p**. The two matches at distances p and 2p are automatic
once the first repeats far enough.

* If the test succeeds, the configurations contain a fully faithful
  exact copy of the finite-dimensional k[t]-modules, with rank twice
  the vector space dimension. The same formula works on arbitrary
  modules with arbitrary H.
* Otherwise the full list of bricks is as follows, up to isomorphism.
  All have scalar endomorphisms.
  1. In rank one take D_i, 0≤i≤m.
  2. In rank two take any segment [i+1,j] with a period p satisfying
     2p<j−i. Between D_i² and D_j² take the inverse image of the
     graph of J^p in (D_j/D_i)². Each such segment contributes one
     isomorphism type, with no coincidences.

In particular finiteness of the bricks is detected using rank two
over an infinite field. Over any field the test detects finiteness,
and the infinite case has generic bricks after allowing arbitrary
spaces. This also explains the first occurrence at four consecutive
positions for one repeated loop.

The earlier [calculation for a square](2026-11-29-152601-submodules-of-a-square-at-a-scalar-socle-leaf.md)
and [unique inclusion argument](2026-12-16-194102-the-cokernel-of-a-unique-inclusion-between-bricks.md)
use the four entries 1,x,y,yx. The issue addressed here is passage
from that obstruction to control of *every* rank, including paths
with repeated vertex labels and no bound on their length.

## The infinite case

We may work on a section, as inverse image in D_j⊗H induces a fully
faithful exact functor. For an operator T on V take H=V⊕V and use
the graph of

    x_T = J^p⊗1 + J^q⊗T

on the section tensored with V. For a block map with rows (a,b)
and (c,d) between two such pairs the equation is

    c + d x_T = x_{T′}(a + b x_T).

Compare first the constant, then the J^p and J^{2p} terms. We get
c=0, d=a and b=0, since q>p and q≠2p. The J^q term gives aT=T′a.
Conversely these equations suffice. All comparisons use independent
shifts with exponent smaller than the length. Exactness follows
from the graphs and from taking the inverse image with the fixed
bottom tensored by H. In particular distinct irreducibles give
orthogonal bricks even over a finite field. For arbitrary spaces
k(t) has endomorphism field k(t) and finite dimension over this
field throughout the configuration.

For one period with 2p<l, the same calculation with x=J^p
gives a rank-two brick.

## Cuts

Suppose henceforth that the test fails on every segment. For a
configuration write

    P_i = {v in H : e_i⊗v belongs to X},
    R_i = {x_i : x=Σ e_j⊗x_j belongs to X}.

Both decrease with i by J. In fact P_i describes copies of D_i,
and φ∈H* kills R_i iff the projection (1⊗φ)X lies in D_{i−1}.
We call c a cut of X if P_c=0 and R_c=H.

A brick of rank >1 has a cut. Otherwise take a largest a with
P_a≠0, using P_0=H. Then R_{a+1}≠H by absence of a cut at
a+1 if a<m, and by the convention R_{m+1}=0 if a=m.
Then v⊗φ with 0≠v∈P_a and 0≠φ killing R_{a+1} is a rank-one
endomorphism, impossible.

One can trim to a segment by removing all full bottom rows and
all zero top rows. This changes no morphism conditions for that
object. A cut survives, relabeled, since neither kind of row can
be a cut. We call a nonzero configuration reduced if P_1≠H and
R_m≠0. All arguments below with a cut assume H≠0.

The dual configuration is the annihilator in D*⊗H* over the
opposite quiver, renumbered in reverse order. Its pure spaces
are annihilators of the projection spaces and conversely.
Thus it interchanges the ends and preserves the cut property.

## Finding a period from a cut

Say there is a square at c of step p if [c−p,c] and [c,c+p]
match. Two distinct steps p>r at the same c are impossible.
Indeed the segment [c−p,c+p] of length 2p+1 then has periods
p, 2p and 2p−r, the last by matching its two end segments of
length r+1. Its least period is ≤p, so the test succeeds.

Every cut forces a square, even without the hypothesis on the
test. Trim first and use duality to suppose m−c≥c−1. Apply the
path from m down to c to an element with nonzero top component.
Its component in row c is nonzero. As P_c=0, another occurrence
of this path contributes at a lower row c−p. Thus

    [c,m] = [c−p,m−p]       as words,    1≤p≤c−1≤m−c.

In particular there is a square at c. This argument includes
the length-one impossibility by P_c=0 and R_c=H.

Return to failure of the test and keep the reduced configuration.
The displayed periodic segment implies m−c<2p, since otherwise
a segment of length 3p+1 would have three periods p,2p,3p.
Thus c−1<2p as well. Apply the same path argument from the
opposite end. It gives a match [1,c]=[1+r,c+r] with r≤m−c.
If r>c−1 then r>p. The two occurrences [c−p,c] and
[c−p+r,c+r] of the block of p arrows are in the p-periodic
part [c−p,m]. Equal blocks there start at distances divisible
by p. Indeed equality at a different phase would give a cyclic
period strictly dividing p, hence a smaller square at c. A block
of p arrows determines its vertices. Since r<2p this is impossible.
For r≤c−1 one gets a square and r=p. We have proved that the
whole reduced word is p-periodic, with

    m=2p+s,     1≤s≤p,      c=p+t,     1≤t≤s.                 (1)

The bound on s again uses the three periods. The vertices in
positions 1,...,s are distinct. Indeed two equal vertices i<j
there give periods p,2p and 2p+j−i on [i,j+2p]. Consequently
positions p+1,...,p+s also have distinct vertices. Each of these
positions has a square of step p and hence no shorter square.

## Removing one repetition

For any x∈X apply the path of p arrows from c+p down to c.
It acts just at rows c+p and c, by (1) and the distinct phases
of the block of p arrows proved above. Thus

    e_{c−p}⊗x_c + e_c⊗x_{c+p} ∈ X.

Since P_c=0 and R_c=H this defines a unique linear F on H with

    x_{c+p}=F x_c,      e_{c−p}⊗v + e_c⊗Fv ∈ X   for all v∈H.

In particular F²=0 (apply the equation to the displayed elements).
Put B=im F, K=ker F.

Use the doubly infinite periodic word, with finite-support vectors.
The shift S up by p positions is an automorphism of this quiver
representation. It commutes with the vertex projections and arrow actions. No relations
on the doubly infinite word are needed. Extend X by all rows ≤0,
keeping rows >m zero. This is a subrepresentation, namely an inverse
image in the infinite word. Apply 1−S⊗F to it, with inverse 1+S⊗F,
to get Y. Denote the extension by X̃. With row notation,

    y_j=x_j−F x_{j−p},       x_j=y_j+F y_{j−p}.

The following bounds and cut conditions will be used.

* Y contains all rows ≤c−p and has zero rows ≥c+p. Indeed the
  displayed two-row elements give the full pure row c−p, and
  the formula for x_{c+p} gives zero row c+p. Apply downward
  shifts for both statements.
* Y contains B on all rows ≤p, since X̃ contains every row ≤0
  and Y already contains those rows. At rows >m−p its entries
  belong to K by the inverse formula and the zero rows above m.
* P_c(Y)∩K=0 and R_c(Y)+B=H by the inverse formula at pure
  vectors killed by F and by R_c(X)=H respectively.

We now work on rows 1 through m by removing the full nonpositive
rows. All three statements continue to hold there.

## The residual cut

We prove K=B. Take a complement C to K in H. Write

    Z=Y∩(D⊗K),     Z_B=Y∩(D⊗B),
    T=image of Z in D⊗(K/B),     Q=image of Y in D⊗C.

One has

    D_p⊗B ⊆ Z_B ⊆ D_{c−1}⊗B,
    D_c⊗C ⊆ Q ⊆ D_{p+s}⊗C.                                   (2)

For the first upper bound a nonzero entry at or above c can
be moved to the highest position c by shifting down from a
highest nonzero row. Project to the vertex at c, and clear
rows ≤p using the lower bound. The distinct vertices of the
middle segment give a forbidden pure vector there. For Q the
projection onto row c is full by R_c(Y)+B=H. Project to its
vertex, killing all higher entries, and then use downward shifts.
Surjectivity on the highest row generates D_c⊗C, by descending
induction from the shifts or by Nakayama's lemma.

As the middle segment has distinct vertices, its submodules
in any power are flags. Thus Z_B splits in a basis of B as
columns D_i with p≤i<c, and Q in a basis of C as columns D_j
with c≤j≤p+s.

Here is the map calculation needed for (2). Whenever
p≤i<c≤j≤p+s, every map

    D_j → D_{c+p−1}/D_i                                      (3)

is a scalar multiple of the natural map. Indeed it commutes
with J and is determined by the image of e_j. For highest
nonzero coordinate l of that image, one has l−i≤j.
If l<j this contradicts the distinct vertices on the middle
segment. If l>j take h=l−j. The words [i+1−h,j] and [i+1,l]
match. This follows by applying successive arrows from j to
the leading component, which must survive down to i+1 by
commutation with J. It gives a square at i+1 of step h<p,
impossible. If l=j subtract a multiple of the natural map.

The module Z defines a map T→(D_{c+p−1}⊗B)/Z_B after choosing
a splitting of K→K/B. It records the B-component of lifts.
If e_c⊗v is pure in T, restrict that map to D_c⊗v. By (3)
its value at e_c⊗v is represented by a pure row at c.
Thus the vector lifts to a pure vector in Z, forcing v=0.
We have P_c(T)=0.

Dually R_c(T)=K/B. In detail, apply the same argument to the
annihilator of Y with B,K replaced by K^∘, B^∘ respectively,
where ° denotes annihilator in H*. The three bounds above
dualize by row reversal (the new cut is m+1−c). The residual
space in that calculation is the annihilator of T under
B^∘/K^∘=(K/B)*, by taking annihilators of the intersection
and image. This gives the asserted surjectivity.

If K/B≠0, T gives a cut on the shorter section
[c−p+1,c+p−1], since its lower rows are full and its upper
rows zero outside that section. A cut forces a square there.
This contradicts uniqueness of the step p, proving K=B.

## Two flags suffice

Now Z=Z_B and Y is given by (2) and a map
Q→(D_{c+p−1}⊗B)/Z_B. By (3) this map is induced by a matrix
C→B. Change the complement C by its graph. This makes

    Y=Z_B ⊕ Q,      F:C → B an isomorphism,     F(B)=0.

The two flags on B, from Z_B and from Q via F, have a common
adapted basis. For example take complements in their pairwise
intersections modulo the sum of the preceding intersections
in either index. Projections onto the resulting lines and their
partners in C preserve Y and commute with F. They therefore
preserve X̃ by the inverse shift formula, and preserve X.
For a brick there can be just one line. Hence dim H=2.

In this case Y consists of one B-column through i and one
C-column through j. If i>p the inverse formula gives a full
bottom row in X (use the B-column at 1 and at 1+p to clear
the shift on the C-column). If j<p+s there is no top row.
Reduction forces i=p and j=p+s. With the B-column first,
the inverse formula gives exactly the graph of J^p. Indeed
the B-entries up to p are arbitrary, those above p equal
the C-entries p rows lower, and all C-entries above m−p
vanish. Conversely this graph has no full bottom and has
nonzero top. The trimmed segment is intrinsic and its period
is unique among those with 2p smaller than its length, by the
test. This proves the classification.
