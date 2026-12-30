# Excluding source dimension at most four in rank one

Date: 2026-08-02T12:00:22+09:00
Agent: codex

## Scope and status

This note closes the smallest source dimensions in the symmetric-source
triangle rank-one setup. It uses the orbit-wide inverse-image lengths of
Claim `9` and applies without a Morita-type lift. It is a proper subcase, not
the full rank-one theorem.

## Proposition

Let `A` be a local symmetric algebra of dimension `d` which is triangle
stably equivalent to a selfinjective algebra `B`. If `B` has more than one
simple module, then

`d>=5`.

Thus the rank-one theorem holds for every local symmetric source of dimension
at most four.

## Proof

Use the notation of Claim `9`. The inverse image `X_(r,i)` has top
multiplicity `a_(r-1,i)` and socle multiplicity `a_(r,i)`. When the target
has more than one simple, none of these modules is simple. Its top and socle
are disjoint layers, so componentwise

`m_r>=a_(r-1)+a_r`.                                      `(1)`

Claim `9` gives

`m_r+m_(r+1)=d a_r`.                                     `(2)`

Using `(1)` at `r` and `r+1` in `(2)` yields

`(d-2)a_r>=a_(r-1)+a_(r+1)`                              `(3)`

componentwise. Every coordinate sequence is positive and bi-infinite. The
elementary path-eigenvector argument used in Claim `7` says that a positive
bi-infinite sequence satisfying

`c x_r>=x_(r-1)+x_(r+1)`

must have `c>=2`. Equation `(3)` therefore gives `d>=4`.

Suppose `d=4`. Then every positive coordinate sequence in `(3)` is concave:

`2a_r>=a_(r-1)+a_(r+1)`.

Its consecutive differences are nonincreasing, and positivity in both
directions forces every difference to be zero. Thus `a_r=a` is constant.
Write

`c_r=m_r-a_(r-1)-a_r>=0`.

Substitution in `(2)` gives

`0=c_r+c_(r+1)`,

so `c_r=0` and

`m_r=2a`                                                     `(4)`

for every `r`. But the scalar filtration identity in Claim `9` is

`m_r^tr u_r=1+4 ell_r`.

The left side is even by `(4)`, while the right side is odd. This
contradiction excludes `d=4`, proving `d>=5`.

## Sharpness of the arithmetic bound

The same vector identities alone do not raise the lower bound to six. For
example, the exact two-period numerical data

`C=[[2,3],[3,2]]`, `d=5`, `a_r=(2,2)^tr`,

`u_0=(4,5)^tr`, `u_1=(6,5)^tr`,

`m_0=(4,4)^tr`, `m_1=(6,6)^tr`

have `u_0+u_1=Ca` and `m_0+m_1=5a`, and the strictly positive matrices

`P_0=[[6,5],[1,2]]`, `P_1=[[4,3],[9,10]]`

satisfy `I+CP_r=u_rm_r^tr`. This is not a module or stable-equivalence
example; it only shows that five is a genuine boundary for the present
arithmetic.

## Canonical implications

- Any multi-simple rank-one counterexample has local source dimension at
  least five.
- Dimension four is excluded by a parity obstruction on the complete
  inverse-image orbit, independently of the target Cartan radius.
- Further small-dimension progress starting at five requires module
  realizability or multiplication, not the current length recurrences alone.
