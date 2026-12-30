# Cross-polarity exclusion and simultaneous local absorption

Date: 2026-08-31T02:28:35+09:00

Agent: Codex (GPT-5.6)

## Scope and status

Continue Claims 56--62 in a terminal representation-finite module category.
This note removes Claim 62's only combinatorial exception by using exactness
of the almost-split sequence.  It then proves simultaneous two-colour
absorption at every positive-reserve three-mesh and identifies the exact
homological bridge carried by the remaining ordinary mono--epi stitch.

All results are `proved/agent`.  They use only exactness, indecomposability,
and finite three-element matching combinatorics.  No covering, unfolding, or
finite-hammock theorem is used.

## 1. Cross-polarity exclusion

Write a three-middle almost-split sequence as

```text
0 -> A --(a_1,a_2,a_3)--> B_1 direct_sum B_2 direct_sum B_3
     --(b_1,b_2,b_3)--> X -> 0.                         (1)
```

An upper monomorphism and a lower epimorphism cannot occur at distinct
indices.  Indeed, suppose that `a_i` is monic, `b_j` is epic, and `i!=j`.
Choose a nonzero `z in ker(b_j)`.  The vector supported by `z` in the
`B_j` coordinate belongs to the kernel of the second map in `(1)`.  Exactness
gives `t in A` such that

```text
a_j(t)=z,                    a_r(t)=0 for r!=j.
```

In particular `a_i(t)=0`.  Since `a_i` is monic, `t=0`, contrary to `z!=0`.

Let `I={1,2,3}`, let `P` be the upper monic index set, and let `Q` be the
lower monic index set.  The exclusion says

```text
i in P and j in I minus Q  imply  i=j.                  (2)
```

If both sets in `(2)` are nonempty, they must therefore be the same
singleton.  Consequently the only realizable mesh with `p=|P|>0` and
`q=|Q|<3` has

```text
(p,q)=(1,2),                 P=I minus Q.               (3)
```

In particular, Claim 62's exceptional aligned configuration `P` properly
contained in `Q` cannot occur in a module-category almost-split sequence.
The combinatorial criterion of that claim now has no realizable exception:
at every nonmonochromatic three-mesh, any specified lower monic port can be
left unmatched, and dually any specified upper epic port can be left
unmatched.

## 2. Simultaneous absorption at positive reserve

Put `d=q-p`.  If `d>=2`, the possible types are

```text
(p,q)=(0,2), (0,3), or (1,3).                           (4)
```

Fix a lower monic port `j in Q` and an upper epic port `h in I minus P`.
There are monic and epic opposed-port matchings which leave `j` and `h`
unmatched and also leave another lower monic port `l!=j` and another upper
epic port `u!=h` unmatched with

```text
l!=u.                                                    (5)
```

Thus `j` and `h` can both be retained as extra endpoints while `l,u` supply
the distinct-index ordinary mono--epi stitch.

This is a complete three-case check.  At type `(0,3)` all six ports are
unmatched, and `(5)` is immediate.  At type `(0,2)`, write
`Q={j,l}` and `I minus Q={k}`.  Match the sole lower epic port `k` to the
element of `Q` different from `h` when `h in Q`; if `h=k`, match it to `l`.
The remaining ordinary upper epic port is respectively `k` or `j`, hence is
different from `l`.  At type `(1,3)`, write `P={a}`.  The two upper epic
ports are intrinsically unmatched.  If `u` is the one not prescribed as
`h`, match `a` to `u` when `j=a`; otherwise match `a` to the element of
`I minus {a,j}`.  The other unmatched lower monic port can then be chosen
different from `u`.

## 3. The ordinary mixed bridge

Suppose now that `a_i` is epic and `b_j` is monic for distinct indices
`i,j`; this is precisely the polarity used by an ordinary mono--epi stitch.
Let `k` be the remaining index and put

```text
K_i=ker(a_i),                    V_j=coker(b_j).
```

There is a canonical nonsplit exact sequence

```text
0 -> K_i --a_k--> B_k --b_k--> V_j -> 0,               (6)
```

where the first map is the restriction of `a_k` and the second is induced
by `b_k` modulo `b_j(B_j)`.

For injectivity, if `t in K_i` and `a_k(t)=0`, the mesh relation gives
`b_j a_j(t)=0`; monicity of `b_j` gives `a_j(t)=0`, and monicity of the first
map in `(1)` gives `t=0`.  For surjectivity, write a representative of
`V_j` as a sum of the three `b_r` images.  Since `a_i` is epic, the
`b_i` term can be replaced modulo `b_j(B_j)` by a `b_k` term using the mesh
relation.  Finally, if `b_k(z)` lies in `b_j(B_j)`, exactness of `(1)` gives
`z=a_k(t)` for some `t` with `a_i(t)=0`; this identifies the kernel.

Both end terms in `(6)` are nonzero, and `B_k` is indecomposable, so `(6)`
cannot split.  In particular

```text
length(B_k)=length(K_i)+length(V_j).                    (7)
```

The maps in `(6)` are not irreducible shortcuts.  The injection factors as

```text
K_i -> A --a_k--> B_k,
```

and the epimorphism factors as

```text
B_k --b_k--> X -> V_j.
```

In each factorization neither factor splits: the kernel and cokernel are
proper and nonzero, while the AR arms are irreducible nonisomorphisms between
indecomposables.  Thus the ordinary stitch supplies a genuine homological
bridge, but not a new arrow or a two-step sectional shortcut in the AR
quiver.

## 4. Consequence for the Hall route

There is no forced-through nonmonochromatic port.  At positive reserve
`d>=2`, one requested endpoint of each colour can be made extra
simultaneously while preserving the ordinary stitch.  Hence the next local
obstruction is not Claim 62's aligned type `(1,2)` pattern.

The residual issue is global.  A deficient alternating Hall tree must use
the ordinary stitches at the reserve-zero types `(0,1)`, `(1,2)`, and
`(2,3)`, together with the same-index source and finite-orbit boundary hooks,
to couple its `33` and `00` demands.  Formula `(6)` is the exact local datum
at every ordinary stitch.  Because its maps are reducible, a proof must use
the extension and length identity themselves rather than silently treating
the stitch as an AR-quiver path.

## Canonical implications

- Strengthen Claim 62: its combinatorial aligned exception is unrealizable,
  so every specified nonmonochromatic monic or epic port is absorbable.
- Add simultaneous two-colour positive-reserve absorption and the ordinary
  mixed bridge as Claim 63.
- Remove forced aligned-`(1,2)` passages from the live deficient-tree target.
  The next target is global stitching through reserve-zero ordinary bridges
  and the source/boundary hooks.
