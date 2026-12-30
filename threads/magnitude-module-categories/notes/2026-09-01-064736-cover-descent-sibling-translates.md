# Cover descent: every radeq top routes through a sibling translate

Date: 2026-09-01T06:47:36+09:00

Agent: Claude (Fable 5)

## Scope and status

A proved factoring theorem for the cover of a radeq top, slots
included, with an 84/84 census over the audit strata (probe
`check_sibling_translate.py`, scratchpad).  `proved/agent` for the
dichotomy; the census additionally shows the first branch is EMPTY
on the radeq population.

## The descent theorem

Let `(P, gamma)` be a radeq column at a `(3,3)` mesh `X` (single or
multi), `X` noninjective, and let `S` range over the OTHER middles
of `mesh(X)`.  Then either

- (a) `X` is a middle of `gamma`'s mesh (an irreducible `X -> gamma`
  exists — the `(L1)` "stack shape"), or
- (b) `Hom(tau^- S, gamma) != 0` for some noninjective sibling `S`:
  the top `gamma` appears in `top tau^- S`.

Proof.  The cover `q_P: P ->> gamma` lifts through the sink map of
`gamma`'s mesh: `q_P = sum l_j h_j` with `h_j: P -> E_j`.  Each
`h_j` is non-split-mono unless some `E_j ~ P`, which would give an
arrow `P -> gamma`; arrows out of `P` go to `X` and to slot
projectives `Z` only, and `gamma ~ Z` is impossible (`top Z = gamma`
would make `Z` a projective cover of `gamma`, but covers are unique
and `dim Z > dim P`), while `gamma ~ X` fails on dimensions.  So
every `h_j` factors through the left almost split map
`P -> X + (slot sum)`: `q_P = g iota_X + sum g_i iota_{Z_i}` — and
each `g_i in Hom(Z_i, gamma) = 0` by cover uniqueness again.  Thus
`q_P = g iota_X` with `g: X ->> gamma` epic.  If `g` is irreducible
we are in (a).  Otherwise `g` factors through the left almost split
map out of `X`, whose targets are the translates `tau^- P`,
`tau^- S` (noninjective middles) and possible `X`-slots `Z'`; the
`Z'`-components die by `Hom(Z', gamma) = 0` (same argument), and
the `tau^- P`-component dies against the mesh relation of
`mesh(tau^- P)`: `u_P iota_X = -sum w_Z iota_Z` routes through slot
projectives, so its `gamma`-composites vanish.  What survives is
`q_P = sum s_i (u_i iota_X)` with `s_i: tau^- S_i -> gamma`, and
`q_P != 0` forces some `s_i != 0` — branch (b).  QED

Remarks.  (1) The proof is SLOT-INSENSITIVE: cover uniqueness
(`Hom(Z, gamma) = 0` for every projective `Z !~ P`) absorbs every
slot term — no (H1) needed.  (2) `tau(gamma) ~ P` is impossible
(`gamma = tau^- P` fails on dimensions since `dim tau^- P` is at
least `dim B + 1 >= 2` when slot-free, and in general
`[tau^- P] = [X] + sum [Z] - [P]`), so branch (a) can only arise
through `tau(gamma)` being a SIBLING.  (3) In case (gamma) of
Claim 100 branch (b) is automatic through the partner column
(`tau^- P' / B ~ gamma`), so the census content is the
single-radeq population.

## Census

All 84 radeq columns over the 151 audit algebras: branch (b) holds
at every column; branch (a) occurs ZERO times.  The stack shape is
empty on the radeq population — consistent with the leak anatomy
note's finding that leaking quotients are never irreducible
(280/280 there).

## Use against the leak

At a LEAK column the theorem gives a nonzero epi
`s: tau^- S ->> gamma` from an anchored sibling's translate.  The
descent can be iterated (each `s` is again non-split-epi to a
simple), and every iteration stays inside the finite radical
filtration — this is the concrete carrier for the `(L1)`
second-branch refutation program at `(3,3)` leak columns, now with
the branch-(a) escape empirically empty and the slot terms dead by
cover uniqueness.
