# Global torsion JHP does not force brick finiteness in finite rank

Date: 2026-10-03T13:16:24+09:00
Agent: /root
Status: `proved/agent`; constructing-agent proof, not independently audited
or owner-checked. No publication novelty claim.

## Resolution

The owner asked for a complete settlement of the following implication:

> An abelian length category with finitely many simple isomorphism
> classes and JHP for every torsion class has finitely many bricks.

The implication is false. Over any field k, the construction below gives
an essentially small, k-linear, Hom-finite abelian length category C with
exactly two simple objects, both with endomorphism ring k, such that:

- every torsion class has JHP;
- there are infinitely many bricks and infinitely many torsion classes;
- every brick is uniserial and all its nonzero subobjects are bricks;
- there are no nonzero injective objects in C.

In fact C is the full category of finite-length right modules over an
explicit countable-dimensional k-algebra R. The brick and torsion-class
classifications, including a direct JHP proof, are given below. The
argument does not depend on the previously established categorical
characterization in Claim 48.

## The algebra and its finite quotients

Index rows and columns by the nonpositive integers, in their usual order.
Let R consist of upper triangular matrices whose diagonal is

```text
..., a, a, a, b                     (a,b in k),
```

with b in position 0, and with only finitely many nonzero strictly upper
triangular entries. Multiplication is ordinary matrix multiplication.
Every entry of a product is a finite sum, and the finiteness condition on
off-diagonal support is preserved. The identity has a=b=1.

Write e for the diagonal idempotent supported on the negative positions,
f=E_(0,0), and J for the ideal of finitary strictly upper triangular
matrices. Thus R=k e + k f + J. The ideal J is locally nilpotent: any
finite set of its elements lies in a finite strictly upper triangular
matrix algebra. In particular, for x in J and r in R, rx is nilpotent,
so 1-rx is invertible. Hence J is contained in the Jacobson radical.
Since R/J is k times k, J is exactly the Jacobson radical.

There are precisely two simple right modules:

```text
S: e acts as 1, f acts as 0, J acts as 0;
T: e acts as 0, f acts as 1, J acts as 0.
```

Both are one-dimensional over k. Consequently the finite-length right
R-modules are exactly the finite-dimensional right R-modules, and their
ordinary length is their k-dimension. Let C be this category. It is an
essentially small, k-linear, Hom-finite abelian length category.

For n>=1, restriction to rows and columns -n,...,0 is a surjective
algebra map R -> A_n, where

```text
A_n = {upper triangular (n+1)-by-(n+1) matrices
       with the first n diagonal entries equal}.
```

The maps A_(n+1) -> A_n delete the first row and column. Thus finite
quotients contain compatible module categories by inflation. The proof
below concerns all of C, not merely the union of these subcategories.

For example,

```text
A_3 consists of the matrices
        [ a  x  y  z ]
        [ 0  a  u  v ]       (a,b,x,y,z,u,v,w in k).
        [ 0  0  a  w ]
        [ 0  0  0  b ]
```

An equivalent quiver presentation of R has vertices S,T, an arrow
a:S->T, and loops x_i at S for i>=2. With paths composed left to right,
the only nonzero length-two paths are x_i x_(i-1) for i>=3 and x_2 a.
The correspondence is x_i=E_(-i,-i+1) and a=E_(-1,0); all longer allowed
paths are their consecutive products. This presentation is optional;
the matrix definition fixes the conventions used in the proof.

## The proposed bricks

For m>=0, let B_m be the right row representation on coordinates
-m,...,0, with R acting through the corresponding trailing block.
For m=0 this is T. The nonzero submodules of B_m are exactly its final
coordinate tails:

```text
B_0 subset B_1 subset ... subset B_m.
```

Indeed, if a submodule has a vector with a nonzero coordinate in
position p<0, multiplication by E_(p,q), for each q>p, puts the pure
coordinate vectors in all later positions into the submodule. Starting
at its earliest nonzero coordinate and subtracting those later vectors
gives the whole corresponding tail. The idempotent f separates the
last coordinate. This proves the asserted list.

In particular B_m is uniserial, with factors from top to socle

```text
S, ..., S, T                         (m copies of S).
```

Its socle is T and [B_m:T]=1. Any nonzero endomorphism killing T would
have image both a quotient with no T factor and a nonzero submodule
containing T, which is impossible. Restriction to T therefore embeds
End(B_m) into End(T)=k. Scalars are endomorphisms, so End(B_m)=k.
Thus S and all the pairwise nonisomorphic B_m are bricks.

## Completeness of the brick list

Let M be a nonsimple brick in C. The simple T=fR is projective. Hence
T cannot occur in the top of M: an epimorphism M -> T would split and
contradict indecomposability. The top of M consists only of copies of S.
If S occurred in its socle, a surjection M -> S followed by an injection
S -> M would be a nonzero noninvertible endomorphism. Therefore

```text
soc M = T^r                         for some r>=1.
```

We may use an injective module in the ambient category of all R-modules,
without asserting that it belongs to C. Put

```text
I = Hom_k(Rf,k).
```

The natural isomorphism Hom_R(X,I)=Hom_k(Xf,k) shows that I is injective.
As a right representation, I is the space of arbitrary rows indexed by
the nonpositive integers, with the specified matrix action. Its socle
is the last coordinate T and is essential: a nonzero coordinate in
position p<0 can be moved to position 0 by E_(p,0). Consequently the
socle embedding T^r -> I^r extends to an injection M -> I^r.

Write W=k^r. First, the image of M is supported in finitely many
coordinates. Otherwise some vector x in a finite basis of M would have
nonzero coordinates arbitrarily far to the left. For every negative j,
choose p<j with x_p nonzero. Then x E_(p,j) is a nonzero vector supported
only at j. Infinitely many such vectors are linearly independent and
belong to M, contradicting finite k-dimension. A finite basis therefore
gives a common bound -n on all the supports.

The image of M contains the entire last coordinate W, since its socle
embedding is an isomorphism onto soc(I^r). The idempotents e,f give

```text
M = V direct-sum W,                 V subset W^n.
```

Here V is stable under every operation moving coordinate i to a later
source coordinate j. If V=0, then M=T^r and brickness forces r=1.
Otherwise let p be the earliest source coordinate with nonzero projection
of V, and let U be that projected subspace of W. For every later source
coordinate q, the pure-coordinate copy of U at q is contained in V.

If 0<U<W, choose a nonzero k-linear map beta:W->W with image in U and
beta(U)=0. Acting by beta on every coordinate gives an R-linear map on
I^r. It preserves M: on V the coordinates through p become zero, and
all later coordinates land in U, whose pure-coordinate copies belong
to V. Its action on the socle W is nonzero and its square is zero.
This contradicts brickness.

Thus U=W. All later pure-coordinate copies of W then lie in V, and
surjectivity of the p-th projection gives the whole copy of W at p
as well. Hence M is a direct sum of r copies of the corresponding
tail B_m. Brickness again forces r=1.

We have proved the complete classification

```text
brick C = {S} union {B_m : m>=0}.
```

The same proof inside A_n, or inflation followed by this classification,
shows that its bricks are exactly S,B_0,...,B_n. Conversely, B_m with
m>n does not factor through A_n, since E_(-m,0) acts nontrivially.

## All torsion classes and their Jordan–Hölder factors

We use an elementary fact valid in any abelian length category: every
object of a torsion class has a filtration by bricks belonging to that
torsion class. If X is not a brick, choose a nonzero noninvertible
endomorphism h of X. Both im h and coker h are strictly shorter nonzero
quotients of X and belong to the torsion class. Induction applied to

```text
0 -> im h -> X -> coker h -> 0
```

proves the fact. In particular a torsion class is determined by its bricks.

Every nonzero map B_i -> B_j is monic: a nonzero kernel would contain T,
whereas the image would be both a T-free quotient and a submodule
containing T. Thus such maps exist precisely when i<=j, using the tail
inclusions for existence. Also Hom(S,B_j)=0 for all j.

Let L=Filt(S), and for m>=1 put

```text
C_m = perpendicular-left(B_(m-1))
    = {X in C : Hom_R(X,B_(m-1))=0}.
```

This is a torsion class. Its bricks are S and exactly the B_j with j>=m.
Every such B_j has an S,B_m filtration, since B_j/B_m has only S factors.
The brick-filtration fact therefore gives

```text
C_m = Filt(S,B_m).
```

The full list of torsion classes and relative simples is

| Torsion class | Relative simple objects |
|---|---|
| 0 | none |
| L=Filt(S) | S |
| add(T) | T |
| C_m=Filt(S,B_m), for m>=1 | S,B_m |
| C | S,T |

For completeness, a torsion class containing B_m with m>=1 also contains
its simple quotient S, and then all B_j with j>=m by extension closure.
If it contains both S and B_0=T it is all of C. Otherwise the nonempty
set of indices of its B_j bricks has a least element, and the preceding
classification determines the class. If it has no B_j brick, it is 0 or L.
The only remaining possibility is add(T), since T is projective.

To verify the relative-simple entry for C_m, S is already ordinary simple,
and every nonzero proper subobject of B_m is B_j with j<m and hence lies
outside C_m. All objects have an S,B_m filtration, so these are exactly
the relative simples.

Write the ordinary composition vector of X as (a,b)=([X:S],[X:T]). In
any relative composition series in C_m, the multiplicities are forced:

```text
number of B_m factors = b,
number of S factors   = a-mb.
```

This follows from v(S)=(1,0) and v(B_m)=(m,1), which form an integral
basis. It proves JHP directly for C_m. The other rows have JHP with their
displayed ordinary simple factors. Thus every torsion class has JHP.

There is a strictly descending infinite chain

```text
C > C_1 > C_2 > C_3 > ... > L,
```

whose intersection is L. In particular the torsion lattice is infinite,
as is the brick set. More precisely, the displayed list is countable.
The extra class add(T) is incomparable with L and all the C_m.

## Injectives and the finiteness boundary

The simple T cannot embed into any finite-length injective object of C.
Such an embedding would extend along T -> B_m to a map B_m -> I for
every m. The essential socle of B_m makes each extension monic, which
contradicts the fixed finite length of I.

There are infinitely many independent self-extension classes of S: for
each i>=2 take a two-dimensional source module on which x_i is a fixed
nonzero square-zero Jordan matrix and all other x_j act as zero. These
classes are linearly independent; in a self-extension of S, the scalar
actions of the x_i on a lift of the top record the extension class and
add under Baer sum. If S embedded into an injective I in C, the exact
sequence 0->S->I->I/S->0 would give a surjection

```text
Hom(S,I/S) -> Ext^1_C(S,S).
```

The source is finite-dimensional and the target is not, a contradiction.
Every nonzero object has S or T in its socle, so C has no nonzero injectives.

For each finite n, mod A_n has global torsion JHP and exactly n+2 bricks,
although it has only two ordinary simple types. Thus there is also no
bound on the number or lengths of bricks depending only on the number
of simples, even for finite-dimensional split algebras with global torsion
JHP. The finite-dimensional implication to brick finiteness itself is
unaffected.

The example is Hom-finite but not Ext-finite. It settles the owner's
unrestricted abelian-length question, including the scalar-simple case.
No claim about an additional Ext-finiteness hypothesis is made here.

## Canonical implications

- Add the finite-rank counterexample and its exact scope to the claim
  catalog. The previously unresolved implication is refuted.
- Retain the categorical characterization of Claim 48: the example
  satisfies it, including the uniserial formulation.
- Retain the Artin finiteness result of Claim 38 and the finite-dimensional
  descriptions in Claims 46–47; none is contradicted.
- This is an analytic construction. No QPA computation, independent audit,
  manuscript edit, or data output was performed.
