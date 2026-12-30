# Projective-map balance for the inverse simple-minded system

Date: 2026-08-02T11:51:31+09:00
Agent: codex

## Scope and status

This note uses the stable orthogonality of all inverse images of the target
simples, rather than only their lengths. It identifies the Cartan matrices of
their ordinary endomorphism algebras and gives an exact adjacent-syzygy
balance for the ideal of maps through the unique source projective. It is a
module-theoretic strengthening of Claim `9`, but it does not yet prove that
the simple-minded system has one member.

Use the notation and hypotheses of Claim `9`. In particular, `A` is local
symmetric of dimension `d`, and

`X_r=direct-sum_(i=1)^n X_(r,i)`

is the inverse image of the canonical target simple-minded system under the
shifted equivalence `F_r`. Thus

`Hom_st_A(X_(r,i),X_(r,j))=delta_(ij) k`.

Write `a_r` for the top vector of `T_r`; Claim `9` gives

`[top X_(r,i):S]=a_(r-1,i)`,

`[soc X_(r,i):S]=a_(r,i)`,

and write `m_r` for the vector of the lengths of the `X_(r,i)`.

## Proposition

Let `E_r=End_A(X_r)`, and let `J_r` be its ideal of maps which factor through
projective `A`-modules. Then

`J_r=rad(E_r)` and `E_r/J_r~=k^n`.                         `(1)`

Define the matrix `Q_r=(q_(r,ij))` by

`q_(r,ij)=dim_k Hom_A(X_(r,i),X_(r,j))-delta_(ij)`.

Thus, up to the harmless source/target transpose convention,
`I+Q_r` is the Cartan matrix of the basic algebra `E_r`, and `Q_r` records
the dimensions of the projective-map blocks of its radical.

Put

`k_(r,ij)=dim_k Hom_A(X_(r,i),X_(r-1,j))`

and let `K_r=(k_(r,ij))`. Then

`Q_r=m_r a_(r-1)^tr-K_r`,                                 `(2)`

`Q_(r-1)=a_(r-1)m_(r-1)^tr-K_r`.                          `(3)`

Consequently

`Q_r-Q_(r-1)=m_r a_(r-1)^tr-a_(r-1)m_(r-1)^tr`            `(4)`

` =m_r a_(r-1)^tr+a_(r-1)m_r^tr`

`  -d a_(r-1)a_(r-1)^tr`.

The right side is symmetric, so

`Q_r-Q_r^tr=Q_(r-1)-Q_(r-1)^tr`                           `(5)`

for every `r`: the antisymmetric part of the radical-dimension matrix is
constant along the whole syzygy orbit.

There are also componentwise bounds

`K_r>=a_(r-1)a_(r-1)^tr`,                                 `(6)`

`a_(r-1)a_r^tr<=Q_r`

`                  <=(m_r-a_(r-1))a_(r-1)^tr`.            `(7)`

In particular every entry of every `Q_r` is strictly positive.

## Proof

Stable orthogonality gives `E_r/J_r~=k^n`. A projective-factor endomorphism
of an indecomposable nonprojective module is not invertible, and every map
between two distinct indecomposable summands belongs to the categorical
radical. Hence `J_r` is contained in `rad(E_r)`. The quotient by `J_r` is
semisimple, so the reverse inclusion also holds. This proves `(1)` and the
interpretation of `Q_r`.

For each `j`, use the minimal projective-cover sequence from Claim `9`:

`0 -> X_(r-1,j) -> A^(a_(r-1,j)) -> X_(r,j) -> 0`.         `(8)`

Apply `Hom_A(X_(r,i),-)`. Since `A` is injective and

`Ext_A^1(X_(r,i),X_(r-1,j))`

` ~=Hom_st_A(X_(r-1,i),X_(r-1,j))~=delta_(ij)k`,

the resulting exact sequence shows that

`q_(r,ij)=m_(r,i)a_(r-1,j)-k_(r,ij)`.

Here `dim Hom_A(X_(r,i),A)=m_(r,i)` because `A` is symmetric. The image in
`Hom_A(X_(r,i),X_(r,j))` is exactly the projective-map ideal: every final
map from a projective to `X_(r,j)` lifts through its projective cover. This
proves `(2)`.

Apply `Hom_A(-,X_(r-1,j))` to `(8)` for the index `i`. The same terminal
`Ext^1` has dimension `delta_(ij)`, and

`dim Hom_A(A,X_(r-1,j))=m_(r-1,j)`.

Because `A` is also injective, every first map from `X_(r-1,i)` to a
projective extends across its injective envelope in `(8)`. Thus the image is
the full projective-map ideal in the `(i,j)` block of `E_(r-1)`, which proves
`(3)`.

Subtracting `(3)` from `(2)` proves the first line of `(4)`. Claim `9` gives

`m_(r-1)+m_r=d a_(r-1)`,

which gives the second line. It is visibly symmetric, proving `(5)`.

The composites through the top of `X_(r,i)` and the socle of
`X_(r-1,j)` give a subspace of the Hom-space defining `K_r` of dimension
`a_(r-1,i)a_(r-1,j)`, proving `(6)`. Substitution in `(2)` gives the upper
bound in `(7)`.

Similarly, the top-to-soc maps from `X_(r,i)` to `X_(r,j)` form a subspace
of dimension `a_(r-1,i)a_(r,j)`. They lie in the radical described in `(1)`:
off the diagonal stable orthogonality kills every stable class, while on the
diagonal these maps are noninvertible because the modules are nonsimple.
This proves the lower bound in `(7)`. All `a_r` are strictly positive, so
every entry of `Q_r` is positive.

## Canonical implications

- The full inverse-image system supplies a second family of positive
  matrices, now coming from actual ordinary Hom-spaces and their
  multiplication rather than stable filtrations.
- Its adjacent change is symmetric and completely determined by the source
  length and top vectors; all antisymmetry is conserved along syzygy.
- A successful next step must compare these projective-map Cartan matrices
  `Q_r` with the filtration matrices `P_r`, or exploit the multiplication of
  `rad End_A(X_r)`, because dimension positivity alone admits the arithmetic
  model already recorded.
