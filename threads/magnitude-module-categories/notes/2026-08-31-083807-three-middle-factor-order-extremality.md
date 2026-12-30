# Three-middle factor-order extremality

Date: 2026-08-31T08:38:07+09:00

Agent: Codex (GPT-5.6)

## Scope and status

This note proves the cover-free local factor-order theorem suggested by the
failure of connected anchor matching.  At an all-monic three-middle
almost-split sequence, each lower irreducible monomorphism is the extremum
opposite its canonical one-middle anchor among all irreducible
monomorphisms with the same cokernel.  The dual statement holds at an
all-epic three-middle sequence.

The theorem is `proved/agent`.  It strengthens Claim 31 at monochromatic
three-meshes, but it does not identify consecutive factor-order terms with
two-middle mesh smoothings and therefore does not prove Claim 60's
anchor-incidence assertion or Claim 71's boundary-leaf inequality by itself.

## 1. Monic statement

Let

```text
xi: 0 -> A --(a_1,a_2,a_3)^T-> B_1 direct_sum B_2 direct_sum B_3
           --(b_1,b_2,b_3)-> X -> 0                         (1)
```

be an almost-split sequence whose six component maps are monomorphisms.
Fix `j`, put `C=coker(b_j)`, and let `q:X->C` be the quotient.  Claim 60
shows that `C` is nonsimple and that the almost-split sequence ending at
`C` has one indecomposable middle summand.  Its quotient is the canonical
anchor `q_0:E->C`.  Since `q_0` is right almost split, every quotient map
arising from an irreducible monomorphism with cokernel `C` factors through
`q_0`.

We prove that no inequivalent such quotient factors through `q`.  Together
with Claim 31's total factor order, this says exactly that `q` is the
extremum opposite `q_0`.

Suppose to the contrary that

```text
0 -> B' --f-> X' --q'-> C -> 0,              q'=q s,        (2)
```

where `f` is an irreducible monomorphism between indecomposables and `(2)`
is inequivalent to the sequence defined by `b_j`.  Since `q s f=0`, there
is a unique map `c:B'->B_j` such that

```text
s f=b_j c.                                                (3)
```

The square in `(3)` is both a pullback and a pushout.  The pullback assertion
follows from `ker(qs)=ker(q')=im(f)`, and the pushout assertion follows from
the surjectivity of `q'=qs`, which gives
`im(s)+im(b_j)=X`.

Let `i` and `k` be the two indices different from `j`.  Claim 56, used once
with each of them as the remaining index, shows that

```text
h_i=q b_i:B_i->C,                 h_k=q b_k:B_k->C          (4)
```

are proper monomorphisms.  Apply the irreducible-monomorphism criterion
(Auslander--Reiten--Smalø, Proposition V.5.6) to `(2)`.  For each `r=i,k`,
either `h_r` factors through `q'` or `q'` factors through `h_r`.  The second
alternative is impossible because `q'` is epic while `h_r` is a proper
monomorphism.  Hence there are maps `t_i:B_i->X'` and `t_k:B_k->X'` with

```text
q't_i=h_i,                         q't_k=h_k.               (5)
```

There are consequently maps `d_i:B_i->B_j` and `d_k:B_k->B_j` satisfying

```text
s t_i-b_i=b_j d_i,                 s t_k-b_k=b_j d_k.       (6)
```

The mesh relation in `(1)` and `(5)` give a unique map `a':A->B'` such that

```text
f a'=-(t_i a_i+t_k a_k),
c a'=a_j-d_i a_i-d_k a_k=:a_j^*.                           (7)
```

The map `a_j^*` is irreducible.  Indeed, replace the `B_j` coordinate of
the minimal left almost-split map in `(1)` by
`a_j-d_i a_i-d_k a_k`.  This is effected by a triangular automorphism of
`B_1 direct_sum B_2 direct_sum B_3`, so the resulting component is again
irreducible.

Equation `(7)` factors the irreducible map `a_j^*=c a'` through the
indecomposable `B'`.  The map `c` cannot be a split epimorphism: it would
then be an isomorphism, and the short five lemma applied to `(2)--(3)` would
make `s` an isomorphism, contrary to inequivalence.  Irreducibility therefore
forces `a'` to be a split monomorphism, hence an isomorphism.  It follows that
`c` is irreducible.  It is not a split monomorphism, since that would again
make it an isomorphism and make `(2)` equivalent to the sequence defined by
`b_j`.

The bicartesian square now gives an exact sequence

```text
0 -> B' --(c,-f)^T-> B_j direct_sum X'
     --(b_j,s)-> X -> 0.                                  (8)
```

This sequence is nonsplit.  If `(c,-f)^T` had a retraction `(r_1,r_2)`, then

```text
r_1 c-r_2 f=1_(B').                                       (9)
```

The endomorphism ring of the indecomposable `B'` is local, so one of the two
summands in `(9)` would be a unit.  This would make either `c` or `f` a split
monomorphism, contrary to the preceding paragraph and to the properness of
`f`.

Finally, `(b_j,s)` is right almost split.  Equations `(6)` give

```text
b_i=(b_j,s)(-d_i,t_i)^T,             b_k=(b_j,s)(-d_k,t_k)^T,
```

and `b_j` factors through `(b_j,s)` tautologically.  Thus the minimal right
almost-split map `(b_1,b_2,b_3)` in `(1)` factors through `(b_j,s)`.  Since
`(8)` is nonsplit, every non-retraction into `X` factors through `(b_j,s)`.

Minimalizing this right almost-split map produces the minimal right
almost-split map ending at `X`, but its domain is a direct summand of
`B_j direct_sum X'` and hence has at most two indecomposable summands,
counted with multiplicity.  This contradicts the three middle summands in
`(1)`.  Therefore no inequivalent `q'` with `q'=qs` exists, as required.

## 2. Dual statement and uniqueness

Dualizing the argument gives the following assertion.  At an all-epic
three-middle almost-split sequence, fix an upper irreducible epimorphism and
its kernel `K`.  Its kernel inclusion is the extremum opposite the canonical
one-middle anchor in the total factor order of all irreducible epimorphisms
with kernel `K`.

In particular, a fixed cokernel occurs on at most one lower monic arm among
all type `33` meshes.  If two such occurrences existed, total comparability
would put one strictly beyond the other, contradicting the theorem applied
to the nearer occurrence.  Dually, a fixed kernel occurs on at most one
upper epic arm among all type `00` meshes.  This uniqueness also applies to
different arms of the same monochromatic mesh.

## 3. Campaign consequence and remaining gap

The theorem explains why the broad anchor matching survives examples such as
`incidence_6_42` even when the critical occurrence and its anchor lie in
different two-mesh components: the total factor order still controls the
critical occurrence globally.  It supplies a genuinely private canonical
charge for every monochromatic critical port.

What remains is a counting theorem that uses this privacy together with the
finite arrow-orbit endpoints and crossing mixed hooks.  Total factor-order
extremality does not imply that every adjacent order pair is realized by a
two-middle mesh square, so it cannot silently restore the refuted connected
anchor-incidence shortcut.  The next target is to orient the broad
demand--anchor matching by factor order and prove its Hall condition, or to
extract from the same extremality argument a direct injection proving
`u+b>=f+t+1` for Claim 71's block unions.

## Canonical implications

- Add monochromatic factor-order extremality and fixed-charge critical-port
  uniqueness to the reusable claim catalog.
- Keep Claim 60's two-mesh anchor incidence open; the new theorem controls the
  total order rather than its mesh-realized cover subgraph.
- Use the theorem as the primary local input for Claim 71's broad
  anchor--boundary matching, with connected anchor matching retained as a
  refuted strengthening.
