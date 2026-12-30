# A specified raising operator and its product formula

Date: 2026-09-26T10:32:30+09:00
Agent: codex
Status: proved/agent for the construction and product theorem; verified-computationally only for the twelve base presentations in the linked manifest

The simple-object and perpendicular-generator encodings give a fixed
operator on the rational vector space with basis `wide(A)`. Its Lefschetz
property would imply wide-Sperner. This property is preserved by direct
products, and exact certificates establish it for the twelve recorded
presentations over `F_2`. The assertion for an unrestricted
representation-finite algebra remains open.

## 1. Definition and support

Let `A` be tau-tilting finite over a field `k`, with `n` simple modules.
The campaign only needs the representation-finite case. Put

    V_i(A) = Q-span{e_W : W in wide(A), rk W=i}.

The coefficient field `Q` here is independent of the module field `k`.
Use the encodings proved in
[the shadow note](2026-09-26-100011-two-sided-shadow-bounds.md), Section 1:
`S(W)` is the simple-object semibrick, and `G(W)` is the summand set of
the unique basic gen-minimal tau-rigid module `M` with `J(M)=W`.
Thus `|S(W)|=rk W` and `|G(W)|=n-rk W`.

For adjacent ranks define two operators by their matrix coefficients:

    U_G[V,U] = 1 if G(V) is a proper subset of G(U), and 0 otherwise;
    U_S[V,U] = 1 if S(U) is a proper subset of S(V), and 0 otherwise.

Here a row is indexed by `V` and a column by `U`, with
`rk V=rk U+1`. Each nonzero coefficient is supported on a cover `U<V`
of the wide lattice. The first operator deletes one generator summand;
the second adjoins one simple object to a semibrick. Global injectivity of
both encodings ensures that these descriptions have no hidden choices or
multiplicities.

For a fixed rational number `c` put

    L_c = U_G + c U_S.                                    (1)

The computation below takes `c=1`. An edge belonging to both constructions
then has coefficient two. This is a specified operator in the basis `e_W`;
neither a matching nor a change of basis enters its definition.

Say that `L_c` is **strong Lefschetz** if all maps

    L_c^(n-2i) : V_i(A) -> V_(n-i)(A),   0<=i<=n/2,       (2)

are isomorphisms. The middle map, when `n` is even, is the identity.

**Sufficient criterion.** If (2) holds, then `wide(A)` is strongly
Sperner. Indeed, every power of (1) is supported on containment. A nonzero
determinant in (2) has a nonzero permutation term and hence supplies a
perfect matching of the corresponding ranks. Claims 1 and 34--35 give
the conclusion.

This criterion is stronger than the main conjecture: failure of this
particular operator would not refute wide-Sperner. It also differs from
the direct union of endpoint graphs in opportunity O5. A power of (1)
can alternate generator deletion and simple adjunction, so its support
can contain endpoint pairs belonging to neither individual endpoint graph.
The present certificates do not establish a universal matching theorem
for that smaller union.

## 2. Compatibility with direct products

Let `A` and `B` have `n` and `m` simple modules. There are canonical
identifications

    wide(A x B) = wide(A) x wide(B),
    V(A x B) = V(A) tensor_Q V(B),

with total grading. To justify the first, any module over `A x B` is a
pair `(X,Y)`. Its two summands are images of idempotents, so a wide
subcategory contains them separately. Conversely, a product of two wide
subcategories is wide.

For `W=(W_A,W_B)`, the simple-object encoding is the disjoint union
`S(W_A) disjoint-union S(W_B)`. The same is true for `G`: tau-rigidity,
gen-minimality and the perpendicular construction are componentwise, and
uniqueness identifies the indicated union with `G(W)`.

In a cover, exactly one component changes rank. Consequently

    U_G(A x B) = U_G(A) tensor 1 + 1 tensor U_G(B),
    U_S(A x B) = U_S(A) tensor 1 + 1 tensor U_S(B),

and, for the same parameter `c` in both factors,

    L_c(A x B) = L_c(A) tensor 1 + 1 tensor L_c(B).        (3)

**Product theorem.** If `L_c(A)` and `L_c(B)` are strong Lefschetz,
then `L_c(A x B)` is strong Lefschetz.

For completeness, the linear-algebra step is as follows. A graded space
`V_0,...,V_n` with the isomorphisms (2) decomposes into symmetric strings

    v, Lv, ..., L^(n-2i)v,       v of degree i.            (4)

One obtains the starting vectors by taking a basis of
`P_i=ker(L^(n-2i+1):V_i -> V_(n-i+1))`. The restriction of
`L^(n-2i+1)` to `L V_(i-1)` is an isomorphism onto `V_(n-i+1)`, by
the Lefschetz isomorphism in degree `i-1`. Thus
`V_i=L V_(i-1) direct-sum P_i` below the middle, and (2) extends the
resulting string basis to the upper half. For `i=0` take `V_(-1)=0`.

On a string `e_r=L^r v`, `0<=r<=a=n-2i`, set

    E e_r = e_(r+1),
    F e_r = r(a-r+1)e_(r-1),
    H e_r = (2r-a)e_r,

with missing endpoint vectors zero. Direct calculation gives
`[E,F]=H`, `[H,E]=2E`, and `[H,F]=-2F`; moreover `H` acts in degree
`j` as `2j-n`. These are the usual finite-dimensional sl_2 strings.
On a tensor product use the sums of the two `E`, `F` and `H` operators.
They obey the same relations, and `H` acts in total degree `j` as
`2j-(n+m)`. Finite-dimensional sl_2 decomposition in characteristic zero
therefore gives symmetric strings about `(n+m)/2`, proving (2) for (3).

This last decomposition can also be seen without invoking a
complete-reducibility theorem: make the vectors in each string orthogonal
with squared norms `r! a!/(a-r)!`. Then `E` and `F` are adjoint and `H`
is self-adjoint. Tensor these positive inner products. A lowest-weight
vector generates a symmetric string by the displayed commutator
relations, and its orthogonal complement is invariant under all three
operators. Induction decomposes the real vector space. Since the maps in
question have rational matrices, invertibility over `R` implies
invertibility over `Q`.

The theorem iterates to any finite number of factors. In particular, a
counterexample to the proposed universal Lefschetz property has a
connected counterexample factor; direct products cannot create the first
failure from successful connected factors.

## 3. Small ranks and a genuine noncommutativity

For one simple module, `L_c e_0=(1+c)e_top`.
For two simple modules, write `b` for the number of bricks. The two ambient
simples account for the two atoms arising by deleting a projective from
`G(0)`. Therefore the coefficients of `L_c e_0` are `1+c` at these two
atoms and `c` at every other atom. The coefficients from the atoms to the
top are `1+c` at the two ambient simples and one elsewhere. Hence

    L_c^2 e_0 = [2(1+c)^2+(b-2)c] e_top
              = [2c^2+(b+2)c+2] e_top.                   (5)

Thus `L_c` is strong Lefschetz for `c>0` in ranks at most two. Together
with the product theorem this settles the operator for all finite products
of tau-tilting finite algebras having at most two simple modules per block.

These calculations also locate a limitation of a potential geometric proof.
When `n=2`,

    U_G U_S e_0 = b e_top,       U_S U_G e_0 = 2 e_top.    (6)

For example, the hereditary algebra of type `A_2` has `b=3`, so the
operators do not commute. They cannot in general both be multiplication
by classes in one commutative graded algebra under the same identification.
In particular, (1) cannot acquire a Lefschetz proof merely by declaring
its two summands to be two commuting nef multiplications. This does not
exclude a different geometric or representation-theoretic explanation
for their sum.

## 4. Exact finite certificates and the remaining question

The [computation manifest](../../../results/wide-sperner/two_shadow_lefschetz.md)
records `L_1` on the twelve previously enumerated presentations over `F_2`.
All 28 maps in (2) below the middle, including the twelve rank-zero maps,
are invertible over `Q`. The certificates are inverse matrices modulo
`1000003`; verification rebuilds the operator from the recorded encodings
and checks matrix multiplication, without repeating elimination. A modular
inverse proves the corresponding integer determinant nonzero.

The product theorem extends these verified base instances to their finite
direct products. This extension is an analytic implication, not a claim
that infinitely many algebras were enumerated. The module field remains
`F_2`; no field-extension statement to `C` is inferred from these data.

For the active full campaign, the unresolved assertion is now quite
concrete: prove (2) for the specified operator `L_1` on every
representation-finite algebra over the chosen field, or identify an
obstruction to this stronger route. Neither endpoint Hall nor an arbitrary
basis change is built into its definition. The separate generator and
simple operators can each fail, as the earlier outfork certificates show;
their successful sum still lacks a general proof.

## Canonical implications

Record the specified construction, its strong-Sperner implication and its
product theorem as `proved/agent`. The finite instances belong in the
linked computation manifest. Refine the operator opportunity to this
explicit choice, while retaining the direct endpoint-union route as a
distinct unproved possibility. The main conjecture and the campaign remain
open.
