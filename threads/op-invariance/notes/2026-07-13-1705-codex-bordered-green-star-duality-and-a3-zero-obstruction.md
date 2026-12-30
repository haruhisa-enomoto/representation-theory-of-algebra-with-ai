Date: 2026-07-13 17:05 JST
Agent: codex
Type: proof

# Bordered Green-star duality: exact Jacobi identities and the hereditary A3 one-sided-zero obstruction

## 0. Outcome

The ambient principal-cone criterion has a canonical complementary form in
the **full Green matrix**.  Put

```text
Phi = I-Theta^+ + Tau^+,       G=Phi^(-1),
Phi^T h=alpha,                 Phi h=beta,
```

in the split algebraically closed scope of the audited criterion.  Adjoin one
wall vertex `r` and form the corank-one nonnegative matrix

```text
Ghat = [ G    h ]
       [ h^T  c ],             c=alpha^T h=h^T beta.          (0.1)
```

It factors as

```text
Ghat = [ I ; alpha^T ] G [ I  beta ],                         (0.2)
```

so its left and right kernels are respectively `(-alpha,1)` and
`(-beta,1)`.  For a kept set `K` and `i` outside `K`, define the two
transposed almost-principal border minors

```text
Q_(K,i)=det Ghat[K union {r}, K union {i}],
S_(K,i)=det Ghat[K union {i}, K union {r}],                  (0.3)
```

with `K` placed first in both orders.  If `D=E-K`, then the exact closure
tests are

```text
E-D is quotient-closed
 iff det G_K != 0 and Q_(K,i)/det G_K >0 for every i in D,

E-D is submodule-closed
 iff det G_K != 0 and S_(K,i)/det G_K >0 for every i in D.    (0.4)
```

Thus Q and S are the outgoing and incoming bordered-minor stars at the same
principal face of one corank-one Green configuration.  This is a useful
oriented-matroid carrier which is different from the earlier complementary
basis configuration `[Phi|-I]`.

Two genuine algebraic reversal identities hold:

1. every paired product `Q_(K,i)S_(K,i)` is a difference of products of
   **principal** minors, by Desnanot--Jacobi;
2. in every cardinality, the `h_i`-weighted sum of all Q border minors equals
   the corresponding S sum.  This is the complementary Green form of the
   already proved Euler `LM/ML` projection identity.

Neither identity proves OP.  The loss is now exact: principal-minor identities
see the product of a pair of transposed border minors but not **which member
vanishes**.  In the hereditary `A_3` fork there is an actual AR face for which

```text
Q_(K,i)=1,                 S_(K,i)=0,                         (0.5)
```

while all four principal minors in the Desnanot identity are `1`.  The full
principal block is unimodular and its Q solve is strictly positive, whereas
the S solve has exactly one zero.  Hence P-matrix signs, accepted
unimodularity, Jacobi, adjugates, and corank-one Nakayama wall factorization
still do not orient the zero.  This is an obstruction inside the first
mandatory real control, not a synthetic matrix.

Finally, the aggregate assertion that the numbers of all-positive incoming
and outgoing stars agree by `|D|` is **literally OP** under (0.4).  It is a
target-equivalent restatement and must not be advertised as a remaining
lemma.  The valid new information is the carrier, the two identities, and the
one-sided-zero obstruction.

## 1. Complementary Green formula

Let `D` and `K` be complementary coordinate sets.  Jacobi's complementary
minor identity gives

```text
det Phi_D = det Phi * det G_K.                               (1.1)
```

In particular `Phi_D` is nonsingular exactly when `G_K` is.  Assume this for
the moment.  Partitioning the wall equations gives

```text
alpha_D^T = h_D^T Phi_D + h_K^T Phi_(K,D),
beta_D    = Phi_D h_D + Phi_(D,K) h_K.                       (1.2)
```

The standard complementary block-inverse identities are

```text
Phi_(K,D) Phi_D^(-1) = -G_K^(-1)G_(K,D),
Phi_D^(-1)Phi_(D,K) = -G_(D,K)G_K^(-1).                     (1.3)
```

Consequently, after transposing the Q row into a column,

```text
y_D := Phi_D^(-T)alpha_D
     = h_D-G_(K,D)^T G_K^(-T)h_K,                            (1.4Q)

z_D := Phi_D^(-1)beta_D
     = h_D-G_(D,K)G_K^(-1)h_K.                              (1.4S)
```

These are the reverse and forward Green Schur residuals of the same ambient
height.  Formula `(1.4)` is also the whole-complement version of the packet
downdate formulas in
`2026-07-13-1023-codex-packet-restoration-schur-green-formula.md`.

Now `G beta=h` and `alpha^T G=h^T`, so `(0.1)--(0.2)` hold.  Expanding the
two bordered determinants in `(0.3)` by the Schur complement of `G_K` gives

```text
Q_(K,i)=det G_K * (h_i-h_K^T G_K^(-1)G_(K,i))
         =det G_K * y_i,

S_(K,i)=det G_K * (h_i-G_(i,K)G_K^(-1)h_K)
         =det G_K * z_i.                                    (1.5)
```

Combining `(1.5)` with the independently audited ambient principal-cone
criterion proves `(0.4)`.  Quotients of arbitrary direct sums are still
present: they enter through that criterion's trace/factor-Hom proof; no
single-indecomposable quotient test has replaced it.

Although `(1.5)` was derived on the nonsingular locus, the determinant
identities below are polynomial and therefore remain valid without assuming
that every principal block is nonsingular.

## 2. Desnanot--Jacobi product law

Write

```text
g_K     =det Ghat[K,K]=det G_K,
a_K     =det Ghat[K union {r},K union {r}],
g_(K+i) =det G_(K union {i}),
a_(K+i) =det Ghat[K union {i,r},K union {i,r}].             (2.1)
```

Apply the Desnanot--Jacobi identity to the principal matrix of `Ghat` on
`K union {i,r}`, deleting `i` and `r`.  With the order convention in
`(0.3)`, it gives

```text
Q_(K,i) S_(K,i)
  = a_K g_(K+i) - a_(K+i) g_K.                              (2.2)
```

Thus the product of the incoming and outgoing star coordinates is already
fixed by principal minors.  In a strict sign-symmetric/GKK situation this
can force the two nonzero signs to agree.  It cannot distinguish

```text
(nonzero,zero) from (zero,nonzero),                           (2.3)
```

because both have product zero.  Section 4 shows that `(2.3)` is not a
pathology of abstract matrices: it occurs in hereditary `A_3` with every
principal determinant in `(2.2)` equal to one.

## 3. Rankwise weighted border-flux identity

The Euler principal-projection identity proved in
`2026-07-13-0332-codex-corank-to-global-four-outsider-euler-projection.md`
says, for `d=0,...,|E|`,

```text
sum_(|D|=d) alpha_D^T adj(Phi_D)h_D
 =
sum_(|D|=d) h_D^T adj(Phi_D)beta_D.                         (3.1)
```

On the dense locus where the relevant blocks are nonsingular, `(1.1)` and
`(1.5)` turn `(3.1)` into

```text
sum_(|K|=|E|-d) sum_(i notin K) h_i Q_(K,i)
 =
sum_(|K|=|E|-d) sum_(i notin K) h_i S_(K,i).                (3.2)
```

Both sides are polynomial in the entries of `Ghat` after multiplication by
the fixed nonzero `det Phi`, so the identity holds in general.  Equivalently,
it follows directly by complementary cofactor Jacobi from `(3.1)`.

Equation `(3.2)` is a real reversal conservation law on the common Green
carrier.  It is nevertheless only a signed first moment.  OP discards the
magnitudes, retains a face only when **every** star coordinate has the right
strict sign, and gives that face mass one.  The A3 calculation below shows
why neither `(2.2)` nor `(3.2)` performs this Booleanization.

## 4. Exact hereditary A3 obstruction

Use the established A3-fork ordering `(0,1,2,3,4,5)`.  Its Euler matrix,
walls, height, and Green matrix are

```text
Phi = [ 1  0  0  0 -1  1 ]        alpha=(1,1,1,0,0,0)^T,
      [-1  1 -1  0  1  0 ]        beta =(0,0,0,1,1,1)^T,
      [ 0  0  1  1 -1  0 ]
      [ 0  0  0  1  0  0 ]        h=(2,1,2,1,3,1)^T,
      [ 0  0  0 -1  1 -1 ]
      [ 0  0  0  0  0  1 ],

G = [1 0 0 1 1 0]
    [1 1 1 0 1 0]
    [0 0 1 0 1 1]
    [0 0 0 1 0 0]
    [0 0 0 1 1 1]
    [0 0 0 0 0 1].                                          (4.1)
```

Take

```text
D={0,1,4},                    K={2,3,5}.                      (4.2)
```

The principal Euler block and its inverse are

```text
Phi_D=[ 1 0 -1 ],            Phi_D^(-1)=[1 0 1],
      [-1 1  1 ]                         [1 1 0]
      [ 0 0  1 ],                        [0 0 1].              (4.3)
```

Hence

```text
Phi_D^(-T)alpha_D=(2,1,1)^T>0,
Phi_D^(-1) beta_D=(1,0,1)^T.                                (4.4)
```

So the complement is quotient-closed but not submodule-closed, and the
failure is exactly the middle zero.  For `i=1`, the complementary data are

```text
det G_K=1,
G_(K,i)=0,
G_(i,K)=(1,0,0),
G_K^(-1)h_K=(1,1,1)^T.                                      (4.5)
```

Equations `(1.5)` therefore give

```text
Q_(K,1)=1,                    S_(K,1)=0.                     (4.6)
```

More sharply, the six quantities in `(2.2)` are

```text
Q_(K,1)=1, S_(K,1)=0,
g_K=1, g_(K+1)=1, a_K=1, a_(K+1)=1.                          (4.7)
```

Thus Desnanot--Jacobi reads `1*0=1*1-1*1`.  Every principal determinant is
positive and unimodular; the transposed almost-principal minors still have
asymmetric zero support.  This rules out all of the following proof shapes:

1. infer the orientation of the border star from its Jacobi product;
2. infer it from positivity/unimodularity of the surrounding principal
   minors;
3. impose local zero reciprocity of the incoming and outgoing Green stars;
4. restrict the global `LM/ML` identity to accepted faces.

The last failure agrees with the independent accepted-cell obstruction in
the hammock determinant hierarchy, but `(4.6)--(4.7)` isolate its smallest
local algebraic cause.

The zero is repaired only after moving to other faces of the same rank: the
ordinary A3 Q/S profiles agree.  Therefore a viable Jacobi proof still needs
a support-changing packet differential which transports one-sided zeros
between principal faces.  The determinant identities themselves do not
choose that transport.

## 5. Circularity audit and next usable target

Define an outgoing star to be positive when every ratio
`Q_(K,i)/det G_K`, `i notin K`, is positive, and define an incoming star
dually.  Then `(0.4)` gives

```text
#{positive outgoing stars K of complement size d}
 = [q^(|E|-d)] R_Q(A;q),

#{positive incoming stars K of complement size d}
 = [q^(|E|-d)] R_S(A;q).                                   (5.1)
```

Consequently the statement

```text
positive incoming and outgoing Green stars are equinumerous in every size
                                                                    (5.2)
```

is exactly OP, not a weaker lemma.  Calling `(5.2)` an oriented-matroid star
duality does not change its strength.

A genuinely weaker next target is local and checkable: construct a
grade-preserving chain on principal faces whose boundary is the difference
of the one-sided-zero stars, with `(2.2)` supplying the invariant paired
product along each move.  It must already realize the known A3 chain

```text
abc -> acy -> axy -> xyt,
```

and must then resolve the shared-middle D4 packet.  Existence of such a
chain for every AR matrix would again need an independent construction;
merely asserting it would be OP-strength.

## Proposed ledger changes

None without owner instruction.  If later recorded, the bordered Green-star
formulas `(0.1)--(0.4)`, the Desnanot product law `(2.2)`, and the weighted
border-flux law `(3.2)` are `proved/agent`.  Record `(4.6)--(4.7)` as the
actual hereditary A3 obstruction to local zero reciprocity and
principal-minor-only Jacobi proofs.  Keep the aggregate star balance `(5.2)`
explicitly open/target-equivalent.
