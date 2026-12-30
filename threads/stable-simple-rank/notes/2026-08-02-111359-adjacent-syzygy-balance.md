# Adjacent-syzygy balance in the rank-one orbit

Date: 2026-08-02T11:13:59+09:00
Agent: codex

## Scope and status

This note gives an exact relation between the ordinary endomorphism radicals
at two consecutive points of the sincere syzygy orbit. It applies to the
abstract triangle rank-one setup and does not require a Morita-type lift. It
strengthens the numerical obstruction, but does not by itself prove that the
target has one simple module.

Let `k` be algebraically closed. Let `B` be a basic selfinjective
finite-dimensional `k`-algebra without semisimple summands, and suppose that
`B` is weakly symmetric. Let `T_r`, for `r in Z`, be indecomposable
nonprojective modules such that

`T_(r+1)=Omega_B(T_r)`

and `End_st(T_r)=k` for every `r`. This includes the orbit in Claim `4`.
Write `L_1,...,L_n` for the simple `B`-modules, `C=C_B`, `u_r` for the
composition vector of `T_r`, and `a_r,b_r` for its top and socle
multiplicity vectors. Put

`q_r=dim_k rad End_B(T_r)=dim_k End_B(T_r)-1`

and

`h_r=dim_k Hom_B(T_r,T_(r+1))`.

## Proposition

For every integer `r`:

1. The projective-cover sequence

   `0 -> T_(r+1) -> P_r -> T_r -> 0`,

   where `P_r=direct-sum_i P_i^(a_(r,i))`, is also the injective-envelope
   sequence of `T_(r+1)`. Consequently,

   `b_(r+1)=a_r` and `a_(r-1)=b_r`.                       `(1)`

2. The two neighboring endomorphism radicals satisfy

   `q_r=a_r^tr u_r-h_r`,

   `q_(r+1)=a_r^tr u_(r+1)-h_r`.                         `(2)`

   In particular,

   `q_r+q_(r+1)=a_r^tr C a_r-2h_r`,

   `q_(r+1)-q_r=a_r^tr(u_(r+1)-u_r)`.                   `(3)`

3. There is a subspace of `Hom_B(T_r,T_(r+1))` of dimension

   `sum_i a_(r,i)^2`.

   Hence

   `h_r>=a_r^tr a_r` and

   `q_r+q_(r+1)<=a_r^tr(C-2I)a_r`.                       `(4)`

In the multi-simple rank-one setup of Claims `4` and `6`, all entries of
`a_r` are positive and `q_r>=n`. Therefore every point of a putative
counterexample satisfies the Cartan quadratic obstruction

`a_r^tr(C-2I)a_r>=2n`.                                   `(5)`

In particular, the rank-one theorem holds whenever no strictly positive
integral vector `a` satisfies `(5)` for the target Cartan matrix.

There is also a global consequence which uses the whole two-sided orbit.
Let `rho(C)` denote the Perron--Frobenius spectral radius of `C`. In the
multi-simple rank-one setup,

`rho(C)>=4`.                                                `(6)`

If equality holds in `(6)`, then for every `r`:

`u_r=a_r+a_(r-1)`,

`(C-2I)a_r=a_(r-1)+a_(r+1)`,                               `(7)`

`h_r=a_r^tr a_r`, `q_r=a_r^tr a_(r-1)`.                   `(8)`

Thus every `T_r` has Loewy length two,

`rad End_B(T_r)={T_r -> top(T_r) -> soc(T_r) -> T_r}`

is the full top-to-soc space and has square zero, and `rad(B)^4=0`.
The vector sequences `(a_r)` and `(u_r)` are periodic. If the orbit is the
image of the simple module `S` of a local symmetric source `A`, then the
Betti numbers of `S` are bounded; equivalently, `S` has complexity one.
Consequently `S`, and hence `T`, is periodic. Moreover, if
`dim_k A=4`, the equality case `rho(C)=4` cannot occur in a multi-simple
counterexample.

## Proof

Let `pi:P_r -> T_r` be the minimal projective cover and put
`N=ker(pi)=T_(r+1)`. Decompose `P_r` into indecomposable projective
summands. The restriction of `pi` to any such summand `Q` cannot be
injective: since `Q` is also injective, an embedding of `Q` into the
indecomposable nonprojective module `T_r` would split and make `Q` a
projective direct summand of `T_r`. Thus the restriction has nonzero
kernel. The simple socle of the indecomposable injective `Q` is essential,
so it is contained in that kernel. It follows that

`soc(P_r) subseteq N`.

Every simple submodule of `N` is a simple submodule of `P_r`, whence

`soc(N)=soc(P_r)`.

Because `B` is weakly symmetric, `soc(P_i)=L_i`. Thus
`b_(r+1)=a_r`. Moreover `N subseteq P_r` is essential, since every
nonzero submodule of the injective module `P_r` meets its socle. Hence
`P_r` is the injective envelope of `N`. Applying the same conclusion to
the preceding syzygy gives `a_(r-1)=b_r`. This proves `(1)`.

Apply `Hom_B(T_r,-)` to the displayed short exact sequence. Since `P_r`
is injective, this gives

`0 -> Hom(T_r,N) -> Hom(T_r,P_r) -> End(T_r)`

`  -> Ext_B^1(T_r,N) -> 0`.                              `(12)`

The last term is

`Ext_B^1(T_r,N) ~= Hom_st(Omega T_r,N) ~= End_st(N) ~= k`.

The image in `End(T_r)` in `(12)` consists exactly of maps through
projectives: any map through a projective has its final map to `T_r`
lift through the projective cover `P_r`. By Claim `6`, this image is
`rad End(T_r)`. Weak symmetry gives

`dim Hom_B(T_r,P_i)=dim Hom_B(P_i,T_r)=u_(r,i)`,

so `(12)` yields the first identity in `(2)`:

`q_r=a_r^tr u_r-h_r`.

Now apply `Hom_B(-,N)` to the same sequence. Since `P_r` is projective,

`0 -> Hom(T_r,N) -> Hom(P_r,N) -> End(N)`

`  -> Ext_B^1(T_r,N) -> 0`.                              `(13)`

Its image in `End(N)` is again the ideal of maps through projectives.
Indeed, every map from `N` to an injective-projective module extends across
the injective envelope `N subseteq P_r`. Therefore `(13)` and

`dim Hom_B(P_r,N)=a_r^tr u_(r+1)`

give the second identity in `(2)`. Claim `4` gives
`u_r+u_(r+1)=C a_r`; adding and subtracting `(2)` proves `(3)`.

Finally, `(1)` identifies both `top(T_r)` and `soc(T_(r+1))` as
`direct-sum_i L_i^(a_(r,i))`. The composites

`T_r -> top(T_r) -> soc(T_(r+1)) -> T_(r+1)`

therefore contain the direct sum of matrix spaces
`direct-sum_i Mat_(a_(r,i))(k)`, and distinct matrices give distinct module
maps. This proves the lower bound for `h_r`, and `(4)` follows from `(3)`.
In the rank-one campaign, sincerity gives `a_(r,i)>=1`, while Claim `6`
gives `q_r,q_(r+1)>=n`; combining these with `(4)` proves `(5)`.

It remains to prove the spectral assertions. Since `T_r` is nonsimple and
indecomposable, `soc(T_r)` is contained in `rad(T_r)`. Therefore its top and
socle layers are disjoint in a composition series, and `(1)` gives the
componentwise inequality

`u_r>=a_r+a_(r-1)`.                                        `(9)`

Adding `(9)` for `r` and `r+1` and using
`u_r+u_(r+1)=C a_r` gives

`(C-2I)a_r>=a_(r-1)+a_(r+1)`                              `(10)`

componentwise.

The target has one block, so the nonnegative symmetric Cartan matrix `C`
is irreducible. Let `w` be a strictly positive Perron vector and set
`x_r=w^tr a_r`. Multiplying `(10)` by `w^tr` gives

`(rho(C)-2)x_r>=x_(r-1)+x_(r+1)`.                         `(11)`

We use the elementary fact that a positive bi-infinite sequence satisfying
`c x_r>=x_(r-1)+x_(r+1)` must have `c>=2`. Indeed, restrict to any interval
of length `m`, multiply the inequalities by the positive Perron vector of
the length-`m` path, and sum. The two positive boundary terms show that
`c` is greater than `2 cos(pi/(m+1))`; now let `m` tend to infinity.
Applying this fact to `(11)` proves `(6)`.

Suppose `rho(C)=4`. Then `(11)` says that the positive sequence `(x_r)` is
concave. Its differences are nonincreasing. Any positive or negative
difference would, in one of the two infinite directions, eventually make
the sequence negative. Hence `x_r` is constant. The nonnegative residual
in `(10)` has zero scalar product with the strictly positive vector `w`, so
`(10)` is equality. If

`c_r=u_r-a_r-a_(r-1)>=0`,

then the residual in `(10)` is `c_r+c_(r+1)`. Thus `c_r=0` for every `r`,
which proves `(7)` and shows that `rad(T_r)=soc(T_r)`.

The top-to-soc endomorphisms of `T_r` form a square-zero subspace of its
endomorphism radical of dimension `a_r^tr a_(r-1)`. Consequently

`q_r+q_(r+1)>=a_r^tr(a_(r-1)+a_(r+1))`

`                  =a_r^tr(C-2I)a_r`.

The reverse inequality follows from `(3)` and
`h_r>=a_r^tr a_r`. Equality throughout proves `(8)` and identifies the
whole endomorphism radical with the top-to-soc space.

The projective `P_r` is an extension of the Loewy-length-two modules
`T_r` and `T_(r+1)`, so `rad(B)^4P_r=0`. Every indecomposable projective
occurs in `P_r` because `a_r` is strictly positive; hence `rad(B)^4=0`.
Finally, the constant value of `w^tr a_r` bounds every positive integral
vector `a_r`. There are only finitely many such vectors, and the recurrence
in `(7)` makes the sequence of adjacent pairs deterministic in both
directions. Thus `(a_r)`, and then `(u_r)`, are periodic.

For a local source, minimality of the resolution of its unique simple `S`
gives

`beta_r(S)=dim_k Ext_A^r(S,S)=dim_k Hom_st(Omega_A^r S,S)`.

The equivalence identifies the last space with
`Hom_st(T_r,T_0)`. Periodicity of the finite-dimensional composition
vectors `u_r` bounds these Hom-spaces, so the Betti numbers are bounded and
nonzero. This is precisely complexity one. Dugas proves that every simple
module of complexity one over a selfinjective algebra over an algebraically
closed field is periodic at
`references/items/arxiv/1203.2408v1/source/arxiv-source.tex:129-134`.
The triangle equivalence then makes `T` periodic as well.

For the last assertion, suppose `d=dim_k A=4` and the target has more than
one simple. A basic local symmetric algebra has one-dimensional socle. If
`e=dim_k rad(A)/rad(A)^2` is one, then `A` is a local Nakayama algebra, and
Koenig--Liu's Nakayama cardinality theorem
(`references/items/arxiv/1009.1427v1/source/arxiv-source.tex:1751-1783`)
already forces the target simple count to be one.

Otherwise `e=2`, `rad(A)^2=soc(A)` is one-dimensional, and
`rad(A)^3=0`. Let `beta_r` be the rank of the projective cover of
`Omega_A^r S`, with `beta_0=1` and `beta_1=e=2`. Every positive syzygy is
contained in the radical of a free module, hence has Loewy length at most
two. Starting with `Omega_A S=rad(A)`, induction using `(1)` and the
projective-cover dimensions shows that these syzygies are nonsimple and

`length(Omega_A^r S)=beta_r+beta_(r-1)` for `r>=1`.

Taking dimensions in the projective-cover sequences gives

`beta_(r+1)=2 beta_r-beta_(r-1)`.

Thus `beta_r=r+1`, contrary to the bounded Betti numbers forced by
`rho(C)=4`. This excludes the equality case when `d=4` and `n>1`.

## Canonical implications

- Consecutive top and socle vectors are not independent: the top of one
  orbit point is exactly the socle of its next syzygy.
- The ordinary multiplication obstruction of Claim `6` now satisfies an
  exact adjacent balance controlled by the Cartan form.
- Every multi-simple counterexample requires a bi-infinite sequence of
  strictly positive top vectors on which `C-2I` has value at least `2n`.
- More globally, every counterexample has Cartan spectral radius at least
  four. At the boundary value four it collapses to a periodic vector orbit
  of Loewy-length-two modules over a target with fourth radical zero, and
  the local source simple must be periodic. For a four-dimensional local
  source, even this boundary case is impossible.
