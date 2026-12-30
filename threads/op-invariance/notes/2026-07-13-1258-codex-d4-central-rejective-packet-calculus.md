Date: 2026-07-13 12:58 JST
Agent: codex
Type: proof

# The nine-point central rejective packet of the hereditary D4 star

## 0. Outcome

The `2 x 2` rectangle calculus from
`2026-07-13-1247-codex-first-four-point-rejective-packet-calculus.md`
extends to the first rank-two star packet.  Let `A` be the path algebra of the
`D4` quiver with its central vertex a source and use finite-dimensional
**right** modules.  Thus its representations have three arrows

```text
1 -> 0 <- 2,       3 -> 0.                              (0.1)
```

Delete the central idempotent.  The residual category is the semisimple
category on the three arm simples `a_1,a_2,a_3`; the two-sided rejectable
packet has nine points:

```text
M_U       (U subset {1,2,3}),
H.                                                           (0.2)
```

Here `M_U` has a one-dimensional central space, a one-dimensional arm space
precisely for `i in U`, and identity arrow maps.  The highest-root module `H`
has a two-dimensional central space, one-dimensional arm spaces, and its three
arrows map onto three distinct lines.

The exact Q Horn basis is:

```text
(boundary)       M_U -> a_i                    (i in U),
                 H -> a_1,a_2,a_3;

(Boolean meshes) M_U AND M_V -> M_(U union V);

(rank-two mesh)  M_{1} AND M_{2} AND M_{3} -> H;

(upper exits)    H -> M_{12},M_{13},M_{23}.              (0.3Q)
```

The Boolean-union rule includes only nontrivial unions; it then makes
`H -> M_{123}` redundant.  The empty-set point `M_empty` is Q-free.

The exact S Horn basis is:

```text
(Boolean order)  M_V -> M_U                    (U subset V),

(lower entries)  H -> M_empty,M_{1},M_{2},M_{3},

(rank-two joins) M_{123} -> H,
                 M_{12} AND M_{13} -> H,
                 M_{12} AND M_{23} -> H,
                 M_{13} AND M_{23} -> H.                 (0.3S)
```

The clause `M_{123} -> H` is genuinely direct-sum-sensitive: `H` embeds into
a finite direct sum of copies of `M_{123}`, although it cannot embed into one
copy because its central dimension is two.

These Horn systems give, without ORT,

```text
R_Q(A;q)=R_S(A;q)
 =1+4q+9q^2+16q^3+23q^4+28q^5+30q^6
    +28q^7+23q^8+16q^9+9q^10+4q^11+q^12.                (0.4)
```

Both sides have `192` closed subcategories.  The calculation is valid over
every field for which this split `D4` realization is used; in particular it
is valid over an algebraically closed field of arbitrary characteristic.

As with the four-point packet, hereditary OP is already known.  The new
content is the complete irreducible packet transfer: it exhibits the first
ternary source-mesh clause, the highest-root direct-sum embedding clause, and
their exact aggregate compensation.

## 1. Complete quotient trace calculation

Fix three distinct lines in `k^2`, for example

```text
L_1=k(1,0),       L_2=k(0,1),       L_3=k(1,1),          (1.1)
```

and use them as the arm images of `H`.  They remain distinct in
characteristic two.

### 1.1 Maps between the one-centre modules

A nonzero morphism

```text
M_U -> M_V                                           (1.2)
```

exists exactly when `U subset V`; it is then a scalar multiple of the natural
inclusion.  Consequently, for any family `F` of packet subsets, the trace of
`{M_U:U in F}` in `M_W` is all of `M_W` exactly when

```text
U subset W for every contributing source, and
union_(U in F) U = W.                                   (1.3)
```

In particular, for any `U,V` there is an exact Boolean-diamond sequence

```text
0 -> M_(U intersection V)
  -> M_U direct_sum M_V
  ->> M_(U union V) -> 0.                               (1.4)
```

These are the mesh-predecessor conjunctions in `(0.3Q)`.  Repeated binary
unions generate every larger joint epimorphism among the `M_U`.

The residual arm simple `a_i` is a factor of `M_U` exactly when `i in U`.
There are no nonzero maps from an arm simple into a central-packet module.
This proves both the boundary rules for the `M_U` and the absence of any
base-to-packet trace correction.

### 1.2 Maps involving the highest root

A map `M_U -> H` with nonzero central component can exist only when
`|U|<=1`: if two arms are present, that component would have to lie in two
distinct lines.  The three singleton-arm modules have images `L_1,L_2,L_3`
at the centre and cover their respective arm spaces.  Therefore

```text
M_{1} direct_sum M_{2} direct_sum M_{3} ->> H,           (1.5)
```

and no proper sub-support generates `H`.  Its kernel is `M_empty`, so `(1.5)`
is the rank-two source mesh

```text
0 -> M_empty -> M_1 direct_sum M_2 direct_sum M_3
  -> H -> 0.                                             (1.6)
```

This proves the ternary Horn clause.

A map `H -> M_U` is controlled by a linear functional on `k^2`.  If
`|U|=2`, choose a functional whose kernel is the omitted arm line; this gives
an epimorphism.  If `U={1,2,3}`, all functionals together give an evaluation
epimorphism from a finite direct sum of copies of `H`.  If `|U|<=1`, the
functional would have to kill at least two distinct lines and is zero.
Hence the packet factors generated by `H` are precisely the `M_U` with
`|U|>=2`.  It is enough to retain the three pair rules in `(0.3Q)`, because
Boolean union then forces `M_{123}`.

Finally, `H` has every arm simple as a factor.  We have now listed every
possible source type with nonzero trace in each target, so `(0.3Q)` is not
merely sufficient: it is the complete quotient-restoration system under
Theorem 2.1 of
`2026-07-13-1255-codex-general-rejective-packet-trace-horn-theorem.md`.
All uses of a source type allow arbitrary finite multiplicity.

## 2. Complete joint-kernel calculation

The natural inclusions `M_U -> M_V` for `U subset V` prove the downward
Boolean rules in `(0.3S)`.  Conversely, maps from `M_U` to residual arm
simples cannot kill the central subspace, so residual bases never complete an
embedding of an unselected packet module.  Thus the S packet fiber is
independent of the residual base.

Each singleton `M_i` embeds into `H` along the line `L_i`, and `M_empty`
embeds into every packet module.  No pair module embeds into `H`, because its
two arm images would have to lie on the same central line.  This gives the
lower-entry rules from `H`.

It remains to decide when `H` embeds into direct sums of one-centre modules.
A map

```text
H -> M_U                                               (2.1)
```

has a nonzero central functional only when `|U|>=2`:

- for a pair `U`, the functional has kernel the omitted line;
- for `U={1,2,3}`, all linear functionals occur.

Two distinct pair modules give two functionals with distinct kernels, so the
joint evaluation is injective at the centre and on every arm.  This proves
the three binary pair clauses in `(0.3S)`.  All functionals into copies of
`M_{123}` have zero joint kernel, giving

```text
H -> (M_{123})^r                                       (2.2)
```

for some finite `r` (one may take a basis of the dual central space).  This
proves `M_{123} -> H` in the closure notation.

One pair type alone leaves its omitted line in the central joint kernel, and
residual arm maps do not change that central kernel.  No singleton packet
target admits a nonzero map from `H`.  Thus there are no further minimal
container supports.  This proves completeness of `(0.3S)` for embeddings
into arbitrary finite direct sums.

## 3. Q packet fibers over the eight residual bases

Let `f_r(q)` denote the Q packet polynomial when exactly `r` of the three arm
simples belong to the residual base.  Symmetry makes it depend only on `r`.
The boundary rules immediately give

```text
f_0=1+q,
f_1=(1+q)^2,
f_2=1+4q+5q^2+3q^3+q^4.                                (3.1)
```

The last polynomial is the four-point Boolean-diamond fiber: besides the free
`M_empty`, the two permitted singletons jointly force their pair.

For the full residual base, first omit the free `M_empty`.  A state consists
of a union-closed family `F` of the seven nonempty subsets of `{1,2,3}` and a
bit recording `H`, subject to

```text
all three singletons in F => H in the state,
H in the state => all three pairs in F.                  (3.2)
```

If `H` is absent, classify by the number of selected singletons.

```text
zero singletons:
  1+4q+3q^2+3q^3+q^4;

one singleton (sum over its three choices):
  3q+9q^2+9q^3+9q^4+3q^5;

two singletons (sum over the omitted singleton):
  3q^3+3q^4+6q^5+3q^6.                                 (3.3)
```

For example, with no singletons and no triple, at most one pair may be
chosen; if the triple is chosen, the pairs are arbitrary.  With two
singletons their pair is forced, and either no other large set is selected or
the triple is selected with the other two pairs arbitrary.  These observations
give the three displayed polynomials directly.

If `H` is present, all three pairs and the triple are forced, while the three
singletons are arbitrary.  This contributes

```text
q^5(1+q)^3.                                              (3.4)
```

Adding `(3.3)--(3.4)` and restoring the free `M_empty` gives

```text
f_3(q)=(1+q)(1+7q+12q^2+15q^3+13q^4
                    +10q^5+6q^6+3q^7+q^8)

      =1+8q+19q^2+27q^3+28q^4+23q^5
         +16q^6+9q^7+4q^8+q^9.                         (3.5)
```

Therefore

```text
R_Q(A;q)=f_0+3q f_1+3q^2 f_2+q^3 f_3,                  (3.6)
```

which expands to `(0.4)`.

## 4. S packet fiber and the compensation identity

Let `g(q)` be the S packet polynomial.  If `H` is absent, downward closure,
`M_{123} -> H`, and the pair conjunctions allow at most one pair.  Hence

```text
g_0(q)=1+q(1+q)^3+3q^4(1+q)
      =1+q+3q^2+3q^3+4q^4+3q^5.                        (4.1)
```

The first `1` is the empty family; `q(1+q)^3` chooses `M_empty` and any
singletons; the last term chooses one pair, its forced lower interval, and
optionally the remaining singleton.

If `H` is selected, `M_empty` and all three singletons are forced.  The pairs
are arbitrary unless `M_{123}` is selected, in which case all three are
forced.  Thus

```text
g_1(q)=q^5((1+q)^3+q^4).                                (4.2)
```

Consequently

```text
g(q)=1+q+3q^2+3q^3+4q^4+4q^5
        +3q^6+3q^7+q^8+q^9.                            (4.3)
```

This is the local `D4` factor called `G_D4` elsewhere in the OP thread,
derived here solely from packet submodule traces.  Since all three residual
arm simples are S-free,

```text
R_S(A;q)=(1+q)^3 g(q).                                  (4.4)
```

A direct polynomial expansion gives the finite packet compensation

```text
f_0+3qf_1+3q^2f_2+q^3f_3=(1+q)^3g(q),                  (4.5)
```

and both are `(0.4)`.  No hereditary Coxeter formula or pre-existing OP
identity occurs in this derivation.

## 5. Iyama/rectangle interpretation and circularity

The binary Q clauses are exact diamond-mesh predecessor conjunctions
`(1.4)`.  The new ternary clause is the rank-two source mesh `(1.6)`.  The S
pair clauses are their joint-kernel counterparts, while `M_{123} -> H`
records a repeated-copy embedding invisible to single-object submodule tests.

This is precisely the kind of extra structure not supplied by bare
rejectability: Iyama's packet and ladder determine where the source-map
topplings live, but the trace and joint-kernel calculation determines which
subsets of their middle terms actually generate or cogenerate a terminal.

The proof is noncircular because every Horn clause is checked by explicit
linear maps and `(4.5)` is an elementary finite polynomial identity.  For a
general residual attachment, replacing the semisimple arm bases by arbitrary
closed-set systems would require the corresponding boundary-membership
moments from Theorem 4.3 of the 1255 note.  Equality of those arbitrary marked
transfers is not claimed here.

## Proposed ledger changes

None without owner instruction.  If later recorded, the D4 packet Horn
systems `(0.3Q)--(0.3S)`, the fiber formulas `(3.1),(3.5),(4.3)`, and the
compensation identity `(4.5)` are `proved/agent`.  This gives an independent
packet proof of graded OP for the hereditary central-source D4 star, already
covered as an algebra class by the hereditary theorem.
