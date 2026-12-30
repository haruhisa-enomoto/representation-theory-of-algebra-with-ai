# Arbitrarily large excess requiring the whole vertex set

Date: 2026-09-12T18:14:32+09:00
Agent: Codex (GPT-6)

## Result

Status: `proved/agent`, combining the explicit argument below with checked
literature inputs. No new independent audit or owner check is claimed.

Let k be algebraically closed of characteristic two and m>=2. Let A_m be
the opposite of Dugas's displayed nonstandard representative of type (D_(3m),1/3,1), with
vertices 0,...,m-1, arrows a_i:i->i+1 cyclically, and a loop b at 0.
Use products in traversal order in this note. Its relations are

```
a_0 a_1 ... a_(m-1) = b^2,
a_i a_(i+1) ... a_(i+m) = 0 for each i modulo m,
a_(m-1) b a_0 = a_(m-1) a_0.
```

**Theorem.** A_m is representation-finite and self-injective, and

```
chi(mod A_m)=3m-2,       sigma(A_m)=2(m-1).
```

Every proper vertex quotient is a string algebra, up to an explicit change
of arrow generators, and therefore has excess zero. In the support notation
of the [companion note](2026-09-12-181432-positive-excess-support-and-stability.md),

```
mu_(A_m)(T) = 2(m-1) if T={0,...,m-1}, and 0 otherwise.
P_(A_m)(z) = 2(m-1) z_0 ... z_(m-1).
```

Thus the rank and the positive excess of a vertex-minimal non-special-biserial
algebra can both be arbitrarily large. The minimum number of vertex deletions
needed to reach special biseriality is one throughout this family.

## Proof

Dugas identifies the opposite, in his function-order convention, as a
nonstandard representation-finite self-injective algebra of type (D_(3m),1/3,1). The Dynkin tree in its stable AR
quiver is therefore D_(3m). BHK's self-injective magnitude formula, with rank
m, tree size 3m, and Coxeter number 6m-2, gives

```
chi(mod A_m) = m (2(6m-3)/(3m)-1) = 3m-2.
```

This calculation establishes the numerical formula for all m, improving the
previous computation-only record for m=2,...,7.

It remains to examine vertex quotients. Deleting vertex 0 removes b and
breaks the cycle into a directed path; the surviving cyclic relations are
zero already because they pass through 0. The quotient is a path algebra of
type A_(m-1), so is a string algebra.

Now delete a vertex j!=0. The cycle relation becomes b^2=0. Every length-(m+1)
cyclic word contains j, so vanishes already. The quiver is a directed path
with the loop b at 0. If both arrows u=a_(m-1) into 0 and v=a_0 out of 0
survive, its only remaining relation besides b^2 is

```
uv=ubv.
```

Set u'=u(1-b). Since b^2=0, the inverse change is u=u'(1+b). This is a
change of generators of the algebra with relation b^2=0, and it turns the
other relation into u'v=0. The resulting bound quiver is monomial and special
biserial: the only branching is at 0; b^2=0 and u'v=0 leave at most one
nonzero successor and predecessor for each arrow. If u or v was deleted,
only b^2=0 remains, and the same conditions hold immediately. Hence every
single-vertex quotient is a string algebra. Every proper vertex quotient
is a further vertex quotient of one of these, and that preserves the string
conditions. BHK's magnitude formula for special biserial algebras now gives
sigma=0 for each proper quotient. Möbius inversion proves the final formulas.

## Source and convention checks

- Alex Dugas, *Periodic resolutions and self-injective algebras of finite
  type*, J. Pure Appl. Algebra 214 (2010), 990–1000. Read the versioned source
  arXiv:0808.1311v2, `references/items/arxiv/0808.1311v2/source/arxiv-source.tex`:
  preliminaries line 94 (split basic algebras and right modules); Section 6,
  lines 395–397 (type, characteristic, and exact presentation). Dugas writes
  composites in function order; the displayed relations above reverse the
  product notation, matching QPA's traversal convention. With the respective
  idempotent conventions this is the opposite algebra. Duality preserves the
  stable Dynkin type, representation finiteness, self-injectivity, and
  magnitude (the Hom matrix is transposed). String algebras and vertex
  quotients likewise pass to opposites, so the stated conclusions apply to
  Dugas's original representative as well. The source was fetched
  by `uv run python tools/fetch_arxiv.py 0808.1311v2 --source-only` and catalogued.
- Børve–Horiatakis–Kalck, *Magnitude of module categories*, arXiv:2607.07555v1,
  `references/items/arxiv/2607.07555v1/source/magnitude.tex`, lines 1124–1142,
  `thm:Self-injective`. Its scope explicitly includes nonstandard algebras:
  the assumptions are connected, non-semisimple, representation-finite, and
  self-injective. The input only uses the stable tree type. The special
  biserial magnitude formula is their `thm:SpecialBiserial`.

These exact inputs suffice; no standard-form transfer through vertex quotients
is used. The proof of the proper-quotient assertion is the arrow change above.

## Computation and a presentation caution

The [support computation](../../../results/magnitude-module-categories/support-excess.md)
checks the complete quotient support functions over GF(2) for m=2,3,4:
only the full support has positive excess, respectively 2,4,6. This is a check
of the displayed family, not the proof for arbitrary m or arbitrary fields.

The same run includes controls formed by replacing uv=ubv with uv=0 in the
original cyclic presentation. For m>=3 those controls are **not** the standard
self-injective partners; the older September 1 note already records this
caution. The experimental labels were corrected accordingly. Their equal
support functions in this finite run do not establish a standard/nonstandard
comparison. The theorem above makes no claim about those controls.

## Canonical implications

Replace Claim 94's finite-only main assertion by the all-m numerical formula
and the proper-vertex-quotient theorem for this exact representative family.
The earlier terminal-rejection census remains in its cited historical note;
its detailed formulas are not asserted for arbitrary m here. F1, the paper,
and the formalization are unchanged.
