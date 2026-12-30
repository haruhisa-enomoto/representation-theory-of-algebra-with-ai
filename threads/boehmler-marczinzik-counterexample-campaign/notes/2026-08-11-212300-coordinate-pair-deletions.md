# Coordinate-pair deletions destroy dual-Ext vanishing

Date: 2026-08-11T21:23:00+09:00
Agent: codex

## Purpose

The socle-line quotients made the dual syzygy much larger.  The next exact
stratum instead reduced the embedding dimension while retaining a native
quadratic path-algebra presentation: for each `i=1,...,9`, set the displayed
coordinate pair `(x_i,y_i)` equal to zero in the `GF(2)` Section 2 algebra.

## Scope and method

For every `i`, the verifier substituted zero for `x_i,y_i` in all 144 source
relations, built the quotient on the remaining 16 loops, and added all
commutator relations.  QPA then computed the regular and dual right modules,
radical layers, socle, and the Hom dimensions in the same exact identity used
by the preprint:

```text
dim Ext_R^1(DR,R)
 = dim Hom_R(Omega(DR),R)
   - dim Hom_R(P_0,R)
   + dim Hom_R(DR,R),
```

where `P_0 -> DR` is a minimal projective cover.  The first two cases were
also computed initially through QPA's direct `Ext^1` quotient and returned the
same dimension `1008`; the final machine record uses the uniform Hom formula
for all nine cases.

The coefficient field is `GF(2)`, modules are right modules, Python is
3.12.11, and the engine is `qpa` 0.1.0.  The source TeX SHA-256 is
`f392d335883016ee8ea07323a5ad867167f03fca82b3fc4454c313baf8e4ee3f`.

## Exact census

Here `(h_Omega,h_P,h_D)` denotes the three Hom dimensions in the displayed
alternating formula.

| Deleted pair | `dim R` | Radical layers | `dim Soc(R)` | `(h_Omega,h_P,h_D)` | `dim Ext^1(DR,R)` |
|---|---:|---|---:|---|---:|
| `(x_1,y_1)` | 26 | `(1,16,9)` | 9 | `(1161,234,81)` | 1008 |
| `(x_2,y_2)` | 26 | `(1,16,9)` | 9 | `(1161,234,81)` | 1008 |
| `(x_3,y_3)` | 30 | `(1,16,13)` | 13 | `(2509,390,169)` | 2288 |
| `(x_4,y_4)` | 28 | `(1,16,11)` | 11 | `(1771,308,121)` | 1584 |
| `(x_5,y_5)` | 25 | `(1,16,8)` | 8 | `(904,200,64)` | 768 |
| `(x_6,y_6)` | 26 | `(1,16,9)` | 9 | `(1161,234,81)` | 1008 |
| `(x_7,y_7)` | 25 | `(1,16,8)` | 8 | `(904,200,64)` | 768 |
| `(x_8,y_8)` | 27 | `(1,16,10)` | 10 | `(1450,270,100)` | 1280 |
| `(x_9,y_9)` | 26 | `(1,16,9)` | 9 | `(1161,234,81)` | 1008 |

Every algebra is local and non-self-injective.  None retains the required
dual-Ext vanishing.  In fact, all nine collapse to radical-cube-zero algebras
with type between eight and thirteen, and their first dual Ext is very large.

The numerical pattern in this particular census is

```text
dim Ext_R^1(DR,R) = 16*s*(s-2),
```

where `s=dim Soc(R)`.  The census verifies this equality for the five types
`s=8,9,10,11,13`; no general theorem for arbitrary radical-cube-zero algebras
is asserted here.

## Consequence for the hunt

The simultaneous coordinate-pair quotient is not a viable compression of
the paper's dual-Ext mechanism.  The finer next stratum deletes only one of
the 18 degree-one coordinates at a time.  Those quotients retain more of the
degree-three multiplication and could behave differently; they are not ruled
out by this nine-case computation.

## Reproduction

```text
uv run python experiments/boehmler-marczinzik-counterexample-campaign/probe_cluster_candidates.py section2-pair-deletions --prime 2 --output data/boehmler-marczinzik-counterexample-campaign/section2-pair-deletions.json
```

The command checkpoints each completed pair in the ignored JSON output and
resumes missing cases when repeated.

## Canonical implications

- None of the nine coordinate-pair deletions preserves
  `Ext_R^1(DR,R)=0`.
- Dimension reduction by killing a whole displayed pair collapses the Loewy
  length and sharply increases type, so any useful coordinate compression
  must be less destructive.
