# The orbit-wide filtration defect

Date: 2026-08-02T11:37:45+09:00
Agent: codex

## Scope and status

This note applies the positive filtration construction at every point of the
rank-one syzygy orbit. It identifies an alternating integral vector which is
exactly the discrepancy between the general triangle setting and the stronger
Cartan identity previously obtained from a Morita-type lift. The result does
not yet prove the rank-one theorem.

Retain the symmetric-source triangle rank-one setup of Claims `2`--`8`. Thus
`A` is local symmetric of dimension `d`, `B` is basic weakly symmetric with
Cartan matrix `C`, and

`F: stmod A -> stmod B`

is a triangle equivalence. Let `S` be the simple `A`-module, put
`T_r=F(Omega_A^r S)=Omega_B^r T`, and write `u_r` and `a_r` for the
composition and top vectors of `T_r`. Assume that the target has `n>1`
simple modules.

Choose nonprojective representatives `X_(0,i)` of `F^(-1)(L_i)` and set

`X_(r,i)=Omega_A^(-r)X_(0,i)`.

Then `X_(r,i)` represents the inverse image of `L_i` under the shifted
equivalence `F_r=F composed with Omega_A^r`. Define

`m_(r,i)=length_A X_(r,i)`,

and let `m_r` be the resulting column vector.

## Proposition

For every `r in Z`:

1. The top and socle multiplicities of the local modules are

   `[top X_(r,i):S]=a_(r-1,i)`,

   `[soc X_(r,i):S]=a_(r,i)`.                              `(1)`

   Consequently their minimal projective-cover/injective-envelope sequence
   is

   `0 -> X_(r,i) -> A^(a_(r,i)) -> X_(r+1,i) -> 0`,        `(2)`

   and

   `m_r+m_(r+1)=d a_r`.                                    `(3)`

2. There are `P_r in M_n(N_0)` and `ell_r>0` such that

   `I+C P_r=u_r m_r^tr`,

   `m_r^tr u_r=1+d ell_r`, and `|det P_r|=ell_r`.           `(4)`

3. The vector

   `g_r=d C^(-1)u_r`                                       `(5)`

   is strictly positive and integral. It obeys the same complementary
   recurrence as `m_r`:

   `g_r+g_(r+1)=d a_r`.                                    `(6)`

   Hence, with

   `y_r=m_r-g_r`,                                          `(7)`

   one has

   `y_(r+1)=-y_r`.                                         `(8)`

4. The filtration and transition identities can be written

   `d C^(-1)+dP_r=g_r m_r^tr`,                             `(9)`

   `P_(r+1)-P_r=d a_r a_r^tr-a_r m_r^tr-m_r a_r^tr`

   `                 +y_r a_r^tr`.                        `(10)`

   In particular,

   `d(P_r-P_r^tr)=m_r y_r^tr-y_r m_r^tr`,                 `(11)`

   and

   `a_r^tr C y_r=0 mod d`.                                 `(12)`

Thus the single alternating vector `y_0` measures the failure, throughout
the whole orbit, of the Morita-type numerical identity `C m_r=d u_r`. It
vanishes at one orbit point if and only if it vanishes at every orbit point.

## Proof

The shifted triangle equivalence `F_r` sends `S` to `T_r` and sends
`X_(r,i)` to `L_i`. Maps from a nonprojective module to a simple module do
not factor nontrivially through a projective: a map to the relevant
indecomposable projective whose image meets its top is surjective and splits.
Likewise, because `A` and `B` are weakly symmetric, maps from a simple module
to a nonprojective module do not factor nontrivially through projectives: a
map from the relevant indecomposable projective which is nonzero on its
essential simple socle is injective and splits. Therefore the relevant stable
Hom-spaces compute ordinary top and socle multiplicities.

Under `F_r`,

`Hom_A(X_(r,i),S) ~= Hom_st_B(L_i,T_r)`,

`Hom_A(S,X_(r,i)) ~= Hom_st_B(T_r,L_i)`.

Claim `7` says that the socle vector of `T_r` is `a_(r-1)`, while its top
vector is `a_r`. This proves `(1)`. Since `A` is local symmetric, the
projective cover and injective envelope of a sum of `c` copies of `S` are
both `A^c`. Minimal syzygy and cosyzygy representatives give `(2)`, and
taking lengths gives `(3)`.

Apply Claim `3` to every `F_r`. This proves `(4)`, including nonsingularity
of `P_r`, because `n>1`.

Claim `2` gives `|det C|=d`, so `dC^(-1)` is integral and hence `g_r` is
integral. To prove positivity, apply the first identity in `(4)` to `u_r`:

`C P_r u_r=(m_r^tr u_r-1)u_r=d ell_r u_r`.

Thus

`P_r u_r=ell_r g_r`.

The vector `u_r` is strictly positive, and the nonsingular nonnegative matrix
`P_r` has no zero row. Hence `P_r u_r`, and therefore `g_r`, is strictly
positive. Claim `4` gives

`u_r+u_(r+1)=C a_r`.

Multiplying by `dC^(-1)` proves `(6)`. Subtracting `(6)` from `(3)` proves
`(8)`.

Multiplication of the first identity in `(4)` by `dC^(-1)` gives `(9)`.
Using `(3)`, Claim `4`, and `C y_r=Cm_r-du_r`, direct expansion gives
`(10)`. Since `C` is symmetric, so is `C^(-1)`; subtracting the transpose of
`(9)` proves `(11)`.

Finally, subtract the scalar identities in `(4)` at `r` and `r+1`. Equations
`(3)` and Claim `4` give

`d(ell_(r+1)-ell_r)`

` =d a_r^tr(u_(r+1)-u_r)-a_r^tr C y_r`.

This proves the divisibility assertion `(12)`.

## Canonical implications

- The inverse images of the target simples and the singleton image have
  synchronized projective-cover multiplicities along their two-sided syzygy
  orbits.
- General triangle rank one differs from the Morita-type Cartan identity by
  one fixed vector with alternating sign, rather than by unrelated errors at
  different syzygies.
- The next arithmetic target is to eliminate a nonzero alternating defect
  using nonnegativity of every `P_r`, its controlled antisymmetric part in
  `(11)`, and the adjacent endomorphism constraints of Claim `7`.
