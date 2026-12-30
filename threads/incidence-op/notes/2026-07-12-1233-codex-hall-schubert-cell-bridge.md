Date: 2026-07-12 12:33 JST
Agent: codex
Type: proof

# The tilted Hall algebra is a quantum Schubert cell after one explicit rotation

## Outcome

The proposed Hall-cell bridge is valid, but **not from Peng--Tan alone** and
not in the literal form suggested by their displayed embedding.

Let `H=kQ` be hereditary, let `T` be a tilting `H`-module, and put

```text
B=End_H(T).
```

Assume that `B` is representation directed (in particular this applies to a
representation-finite incidence algebra).  Let

```text
a=s_(u_r)...s_(u_1),       b=s_(v_1)...s_(v_s),
w=ab
```

be the two AIRT sector words.  Thus `a` enumerates `Fac_H(T)`, `b`
enumerates `F={X:Hom_H(T,X)=0}`, and `ab` is the reduced word whose inversion
sequence labels all indecomposable `B`-modules in the order

```text
M_1,...,M_N
 = Y(U_r),...,Y(U_1), X(F_1),...,X(F_s).                 (0.1)
```

At a finite-field specialization, let

```text
Psi : H_tw(B) -> D(H)
```

be Peng--Tan's monomorphism, let `omega` be their Chevalley involution, and
let `T_a` be the composite Hall/BGP operator attached to `a`, identified with
the corresponding Lusztig braid operator.  Then

```text
Theta = T_a o omega o Psi                                  (0.2)
```

has image exactly the quantum Schubert cell

```text
U_v^+[w].                                                   (0.3)
```

After choosing the usual compatible root-vector normalizations, every
indecomposable class goes to a nonzero scalar times the corresponding
Lusztig root vector.  Moreover, ordered divided-power products are scalar
multiples of the **direct-sum Hall classes**.  Thus the full module basis and
the Lusztig PBW basis differ only by a diagonal rescaling; there is no
triangular mixing.

This works when `Q` is Dynkin, affine, or wild.  In the latter two cases one
must use the hereditary **composition** algebra, not identify the full Hall
algebra of `H` with `U_v^+`.  All roots used here are real roots in the finite
inversion set of `w`.

For a representation-directed algebra the Hall-polynomial/Z-order package
also makes exact-sequence support independent of the algebraically closed
base field.  Consequently the generic cell model controls quotient-existence
support in every characteristic, not only characteristic zero.

This theorem validates the Hall-cell input.  It does **not** by itself prove
that quotient-closed subsets are Bruhat or sorted supports; that is a separate
coordinate-coideal assertion.

## 1. What Peng--Tan actually proves

Peng--Tan work over one finite field.  Their abstract explicitly assumes a
finite-dimensional hereditary algebra over a finite field and asserts an
embedding into the full Drinfel'd double, not into a positive quantum
Schubert cell:

```text
references/derived/text/
  peng-tan-derived-categories-tilted-drinfeld-doubles.txt:10-18
```

For the Brenner--Butler sectors, every `B`-module is uniquely of the form

```text
Y(U) direct-sum X(F),
```

and formula (3.7), followed by Theorem 3.1, is

```text
Psi(u_(Y(U) + X(F)))
  = v^(<U,F>-<F,F>) u_U^+ K_(-F) u_F^-,                  (1.1)
```

with `Psi` a monomorphism.  The exact source is the extracted text at lines
`1525-1534`.  In particular:

1. the `Y` sector lands in the positive half;
2. the `X` sector lands in the negative half with a torus factor;
3. Peng--Tan do not state a generic embedding;
4. their Section 4 gives a double isomorphism only under the extra assumption
   that the tilted algebra is itself hereditary (`1609-1615`).

Thus the bare assertion `Psi(H_tw(B))=U_v^+[w]` is false.  Formula (0.2) is
the missing rotation.

Peng--Tan's automorphism is

```text
omega(u_A^+) = v^(-<A,A>)u_A^- K_A,
omega(u_A^-) = v^(-<A,A>)u_A^+ K_(-A),
omega(K_gamma)=K_(-gamma),                                 (1.2)
```

at lines `1181-1188`.

## 2. The two-sector root calculation

Put

```text
delta_j   = s_(u_1)...s_(u_(j-1))(alpha_(u_j)),
epsilon_j = s_(v_1)...s_(v_(j-1))(alpha_(v_j)).             (2.1)
```

The AIRT construction gives

```text
dim U_j = delta_j,          dim F_j = epsilon_j.
```

For the reduced concatenation `w=ab`, its inversion sequence is

```text
beta_(r-j+1) = -a(delta_j),
beta_(r+j)   =  a(epsilon_j).                               (2.2)
```

I independently checked the reducedness argument used in
`2026-07-12-1405-codex-airt-projective-adapted-root-word.md`: the roots of
the two hereditary sectors are respectively `Inv(a^-1)` and `Inv(b)`; they
are disjoint because a positive real root has a unique indecomposable
hereditary module and the two torsion sectors are disjoint.  Hence `a` sends
every root in `Inv(b)` to a positive root, which is exactly the
reduced-concatenation criterion.

AIRT do more than identify dimension vectors.  Their `c`-sortable modules
are constructed by iterated source reflection functors, and their
co-`c`-sortable modules by iterated sink reflection functors.  See

```text
references/items/arxiv/1002.4131/source/csortable5.tex:
  727-751, 847-874, 1060-1121.
```

Xiao--Yang prove that these BGP operators induce isomorphisms of the
composition doubles (Theorem 4.5) and, under the Green--Ringel
identification, are exactly Lusztig's braid symmetries (Theorem 6.3):

```text
references/derived/text/xiao-yang-bgp-lusztig-symmetries.txt:
  4963-5044, 7543-7653.
```

Iterating those two theorems along the AIRT reflection constructions gives
nonzero Laurent scalars `c_i` such that

```text
T_a omega Psi(u_(Y(U_j))) = c_(r-j+1) E_(beta_(r-j+1)),
T_a omega Psi(u_(X(F_j))) = c_(r+j)   E_(beta_(r+j)).        (2.3)
```

The degree check makes the role of `omega` transparent.  Peng--Tan assigns
degrees `delta_j` and `-epsilon_j` to the two sector classes.  Applying
`omega` changes their signs, and `T_a` then gives

```text
-a(delta_j),       a(epsilon_j),                            (2.4)
```

which are precisely (2.2).  On the `b` block, (2.3) is the ordinary prefix
root-vector formula.  On the `a` block, the inverse suffix BGP operators in
the co-sortable construction cancel against `T_a`; the remaining prefix is
the first-block Lusztig root vector.  This proves (2.3), not merely equality
of root degrees.

Chen--Xiao give a second useful check.  Their Corollary 5.2 says that every
exceptional hereditary module class belongs to the composition algebra, and
the following remark says that its formula is universal in the field and
belongs to the generic composition algebra.  See

```text
references/derived/text/chen-xiao-exceptional-sequences-hall-quantum.txt:
  1904-1920.
```

Their introduction explicitly places the result in every symmetrizable
Kac--Moody type (`108-116`).  Therefore the possible affine or wild type of
`H` creates no imaginary-root obstruction here.

## 3. The direct-sum Hall basis is the PBW basis diagonally

The order (0.1) is Hom-forward:

```text
Hom_B(M_j,M_i)=0                 for i<j.                    (3.1)
```

Within each AIRT block this is the reflection-functor Hom vanishing (for the
`c`-sortable side, see `csortable5.tex:847-860`); the co-sortable statement is
dual.  Across the splice it is `Hom_B(X,Y)=0` for the Brenner--Butler torsion
pair `(X,Y)`.

Representation-directedness then gives

```text
Ext^1_B(M_i,M_j)=0               for i<j.                    (3.2)
Ext^2_B(M_i,M_j)=0               for i<j.                    (3.2')
```

Indeed, if `M_i` is nonprojective, AR duality turns a nonzero class in
`Ext^1(M_i,M_j)` into a nonzero stable map `M_j -> tau M_i`.  The almost
split sequence ending at `M_i` supplies a path

```text
tau M_i -> ... -> M_i.
```

Thus `M_j` precedes `M_i` in the Hom/reachability order, contradicting
`i<j`.  If `M_i` is projective, the Ext group is already zero.

For `Ext^2`, dimension-shift through a projective cover.  If
`Ext^2(M_i,M_j)` were nonzero, then for some indecomposable summand `L` of
`Omega M_i` one would have `Ext^1(L,M_j) nonzero`.  The preceding AR argument
gives a path from `M_j` to `L`; the inclusion `L -> P(M_i)` followed as a
chain by the nonzero projective-cover map `P(M_i) -> M_i` gives a reachability
chain from `M_j` to `M_i`, again impossible for `i<j`.  Since a tilted algebra
has global dimension at most two, these are all higher terms in its Euler
form.

Let

```text
m=(m_1,...,m_N),       M(m)=direct-sum_i M_i^(m_i),
h_ij=dim Hom_B(M_i,M_j).
```

Since (3.1) rules out maps from the later block to the earlier block and
(3.2) rules out nonsplit extensions in the Hall multiplication direction,
the only middle term of each ordered product is the direct sum, with split
Hall number one.  Equations (3.2)--(3.2') also reduce the tilted Euler twist
in this direction to `h_ij`.  For split exceptional indecomposables, Chen--Xiao's
divided-power normalization is

```text
u_(M_i)^(t) = v^(t(t-1)) u_(M_i^t)                           (3.3)
```

(`chen-xiao...txt:391-404`).  Hence

```text
prod_(i=1)^N u_(M_i)^(m_i)
 = v^kappa(m) u_(M(m)),                                    (3.4)

kappa(m)
 = sum_i m_i(m_i-1)
   + sum_(i<j) m_i m_j h_ij.                               (3.5)
```

Applying (2.3) gives the exact diagonal basis comparison

```text
Theta(u_(M(m)))
 = v^(-kappa(m)) (prod_i c_i^(m_i))
   E_(beta_1)^(m_1)...E_(beta_N)^(m_N).                    (3.6)
```

The ordered divided-power monomials on the right are the Lusztig PBW basis
of `U_v^+[w]`.  In particular every Hall basis element belongs to the algebra
generated by the indecomposable classes, and (2.3) shows that its image is
both contained in and contains the algebra generated by all root vectors.
Together with Peng--Tan injectivity, this proves

```text
Theta : H_tw(B)  ~=  U_v^+[w]                               (3.7)
```

at every compatible finite-field specialization.

There is one harmless but genuine meaning-of-"literal" caveat.  With the raw
Hall basis and raw Lusztig divided powers, equality is not coefficient one:
already `u_M^(2)=v^2 u_(M^2)`.  Thus a demand for unscaled literal equality is
false.  Equation (3.6) is the strongest correct statement: the change of
basis is diagonal by nonzero Laurent scalars, never a sum of module classes.
For support and coordinate-subspace questions this diagonal rescaling is
invisible.

## 4. Generic lift and characteristic

### 4.1 Generic algebra

Ringel's Hall-polynomial theorem for a directed AR quiver `Gamma` gives one
polynomial

```text
phi_(c,a)^b(T) in Z[T]
```

for every triple of module multiplicity functions, and it evaluates to the
Hall number over every finite field realization with AR quiver `Gamma`.  The
exact statement is at

```text
references/items/arxiv/0902.3348/source/main.tex:650-678.
```

Define the generic twisted Hall algebra by substituting `T=v^2` and adding
the Euler twist.  For an incidence algebra, choose a finite-field
specialization, a tilted presentation, and a finite extension over which all
the tilting data are defined.  The same presentation persists over every
finite extension.  Equations (2.3)--(3.7) therefore hold at infinitely many
values `v^2=|k_0|^m`.  Since both the Hall structure constants and the
Lusztig/BGP formulas are Laurent rational functions in `v`, equality at these
infinitely many values gives

```text
H_gen(Gamma) ~= U_v^+[w].                                  (4.1)
```

This is an abstract isomorphism attached to the chosen tilted/AIRT
presentation; it is not asserted to be canonical under changing that
presentation.  No finite-Dynkin assumption occurs.

### 4.2 Exact-sequence support over algebraically closed fields

Kasjan--Kosakowska prove a uniform Z-form theorem for every
representation-directed algebra.  It supplies a Z-order, integral frames for
all indecomposables, and the same directed AR quiver over **every** field:

```text
references/items/arxiv/0902.3348/source/main.tex:700-707,750-784.
```

For fixed integral module frames `A,C,B`, let `E_(A,C)^B` be the locally
closed finite-type Z-scheme of short exact sequences

```text
0 -> C -> B -> A -> 0.
```

Its number of points over every finite field is the same Hall polynomial
`phi(T)` evaluated at the field size.  Therefore, for every algebraically
closed field `K`,

```text
E_(A,C)^B(K) is nonempty   iff   phi is not the zero polynomial. (4.2)
```

Proof in characteristic `p`: if `phi` is nonzero, it cannot vanish at all
`p^r`, so a point exists over some finite extension `F_(p^r)` and hence over
`K`.  Conversely, a nonempty finite-type scheme over an algebraically closed
field of characteristic `p` has a closed point over some finite extension of
`F_p`, forcing a nonzero Hall value.

Proof in characteristic zero: the image of a finite-type constructible set
in `Spec Z` is constructible.  If `phi` is nonzero, (4.2) has a point in every
positive characteristic after a finite extension, so the image cannot be a
finite set of closed primes and must contain the generic point.  Conversely,
a characteristic-zero point spreads to all but finitely many primes, forcing
`phi` to be nonzero.

An epimorphism from a fixed direct sum onto an indecomposable has some kernel;
there are only finitely many possible kernel multiplicity functions.  Hence
(4.2), summed over those kernels, proves:

```text
existence of epimorphisms between the integral module frames,
and therefore quotient-closed subsets of ind B,
is independent of the algebraically closed characteristic.  (4.3)
```

For incidence algebras the natural integral incidence order is already of
the zero/commutativity form used in the Z-form theorem, and finite type is
field-independent.  Thus (4.3) applies directly to the campaign class.

## 5. Boundary of the result

The following distinctions remain binding.

1. Peng--Tan alone proves only the mixed-double embedding (1.1).  The
   composition with `T_a omega`, AIRT, and Xiao--Yang is essential.
2. In affine/wild hereditary type, the full Hall algebra of `H` is larger
   than its composition algebra.  The argument uses only exceptional classes
   and the composition double; it never identifies the full hereditary Hall
   algebra with `U_v^+`.
3. Equation (4.1) is a generic/formal algebra.  There is no point-counting
   Hall algebra over an infinite algebraically closed field.  What transfers
   to that field is exact-sequence **support**, by (4.2)--(4.3).
4. The cell isomorphism and diagonal PBW comparison do not yet identify
   quotient-closed coordinate spans with Bruhat, Cauchon, or sorted-support
   families.  That further assertion must be proved separately; it cannot be
   read off from the equality of algebras.

## Proposed ledger changes

- Add `proved/agent`: for a representation-directed tilted incidence algebra,
  the generic twisted Hall algebra is isomorphic, after the explicit
  `T_a omega Psi` rotation, to the quantum Schubert cell `U_v^+[ab]` attached
  to the AIRT two-sector word.
- Add `proved/agent`: in the AIRT Hom-forward order, the direct-sum Hall basis
  is diagonally equal to the Lusztig divided-power PBW basis, with the exact
  scalar formula (3.6); do not state unscaled coefficient-one equality.
- Add `proved/agent`: for a representation-directed Z-family, nonemptiness of
  every exact-sequence variety is equivalent to nonvanishing of its Hall
  polynomial and is independent of algebraically closed characteristic;
  quotient-closed support is consequently characteristic-independent.
- Record the source boundary: Peng--Tan by itself is fixed-finite-field and
  mixed-double; affine/wild full hereditary Hall algebras must not be
  identified with the quantum positive half.
- Keep open the genuinely downstream step relating quotient-closed coordinate
  subsets to Bruhat/sorted supports; the Hall-cell theorem alone does not
  supply it.
