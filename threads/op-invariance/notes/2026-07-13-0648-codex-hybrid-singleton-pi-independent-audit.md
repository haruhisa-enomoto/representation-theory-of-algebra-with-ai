Date: 2026-07-13 06:48 JST
Agent: codex
Type: proof

# Independent audit of the hybrid singleton/PI-supported TQ theorem

## Outcome

I independently reconstructed Theorem HSP-TQ in

```text
2026-07-13-0634-codex-hybrid-singleton-pi-branching-tq-op.md.
```

The pure marked-translation-quiver theorem passes as stated.  In particular,
the proof survives arbitrary multiplicities on PI-supported meshes,
overlapping PI supports, periodic tau-components, oriented arrow cycles, and
unused injective-to-projective boundary arrows.  No acyclicity is needed.
The deleted-set polynomial `H_C(t)` and its boundary product account for all
vertices, including the singleton endpoints which are forced absent.

There is one useful scope sharpening, not a defect.  The algebra corollary is
safe over the stated algebraically closed field, but its hypothesis forces all
almost-split middle summands to be projective-injective.  It therefore reduces
to PI-AR, whose proof is field-free.  The same conclusion holds for a
representation-finite Artin algebra under the corresponding object-level
middle-term hypothesis.

## 1. Independent local ladder collapse

Let

```text
P=V-dom(tau),        I=V-im(tau),        C=P cap I.
```

For a nonprojective `x`, let `M_x` be its predecessor multiset and `N_x` its
support.  The hybrid hypothesis says that `M_x` is either one copy of one
vertex `mu(x)`, or `N_x` is contained in `C`.

Fix a deleted set `D`.  If `x in D-P` has a PI-supported mesh, its first
restricted middle is nonzero exactly when `D cap N_x` is nonempty.  In that
case every surviving term lies in the old projective wall `D cap C`; otherwise
the zero-middle rule deletes the factor-translation term and the ladder dies.
Positive multiplicities do not affect this dichotomy.

Now suppose `M_x={mu(x)}`.  If `mu(x)` is absent, the ladder dies at once; if
it lies in `D cap P`, the first layer hits the wall.  In the remaining case
`mu(x) in D-P`, translation incidence gives

```text
tau(x) -> mu(x) -> x.
```

The vertex `tau(x)` lies in `im(tau)` and hence outside `I`, so it is outside
`C`.  Its occurrence in the mesh ending at `mu(x)` forces that mesh, by the
hybrid hypothesis, to be the single copy `{tau(x)}`.  The second layer is
therefore zero whether or not `tau(x)` belongs to `D`: in the selected case it
is `tau(x)-tau(x)`, and in the unselected case both terms vanish.  Thus

```text
D is Q-good iff for every x in D-P:

  singleton x:       mu(x) lies in D cap P;
  PI-supported x:    D cap N_x is nonempty.                    (1.1)
```

Reversing arrows replaces the variable `x` by `tau(x)` and reads the same
predecessor multiset, by exact translation incidence.  The same argument gives
the S criterion.  This also proves termination in the presence of cycles: a
nonwall start either hits a wall in its first layer or dies by its second.

## 2. Audit of the exact polynomial and forced vertices

Let `S` be the singleton endpoints and `B` the remaining nonprojective
endpoints.  Put

```text
d_r = #{x in S: mu(x)=r},
b(T)=#{x in B: N_x cap T is nonempty},       T subset C.
```

The vertex partition is

```text
V = C disjoint_union (P-C) disjoint_union S disjoint_union B.  (2.1)
```

After fixing `T=D cap C`, a singleton endpoint rooted in `T` is free, a
PI-supported endpoint whose support meets `T` is free, and every other endpoint
of those types is forced absent.  Singleton endpoints with nonprojective root
are also forced absent by `(1.1)`.  Therefore the complete central factor is

```text
H_C(t)=sum_(T subset C)
         t^|T| (1+t)^(sum_(c in T)d_c+b(T)).                   (2.2)
```

For `p in P-C`, the root and its singleton leaves contribute
`1+t(1+t)^d_p`.  Hence, with `t` grading deleted size,

```text
F_Q(t)=H_C(t) product_(p in P-C)(1+t(1+t)^d_p).                (2.3)
```

No extra factor should be inserted for a forced-absent endpoint: in the kept
profile it is supplied automatically by

```text
LP_Gamma(q)=q^|V| F_Q(q^(-1)).                                (2.4)
```

On the S side, `x <-> tau(x)` pairs every PI-supported clause and every
singleton leaf.  For `c in C` the root is literally the same vertex, so
`e_c=d_c`; consequently the S central factor is the identical `H_C(t)`.  The
only remaining issue is the degree multiset off `C`.

## 3. The nonacyclic sigma-string boundary pairing

Work with arrow copies.  For a copy `a:u->v` with nonprojective target, choose
the incidence pairing

```text
sigma(a)=(tau(v)->u).                                         (3.1)
```

Its inverse exists exactly when `u` is noninjective.  Thus `sigma` is a
partial bijection of a finite set: every component is a finite string or a
cycle.  Any component containing an arrow with projective target has a
terminal element, and so is a string with an initial element; it cannot have a
tail feeding a cycle.  This is the precise replacement for the acyclicity
argument in the earlier single-middle theorem.

Every nonterminal mesh arrow in the sigma-component of a unit singleton mesh
again belongs to a unit singleton mesh.  Moving either way exposes a
predecessor outside `C`, which rules out the PI-supported alternative.  (The
terminal arrow itself has projective target and belongs to no mesh.)

If `p in P-C=P-I`, write `p=tau(y)`.  A singleton arrow `p->x` corresponds to
the predecessor `x` in the mesh ending at `y`.  Since `x` is nonprojective and
therefore outside `C`, that mesh must itself be unit singleton.  Hence
`d_p` is zero or one.  Dually every `e_i`, for `i in I-C`, is zero or one.

A positive `d_p` determines a sigma string ending at the projective wall `p`.
Its initial source is an injective root `i` with `e_i=1`.  This `i` cannot lie
in `C`: if it were also projective, the initial arrow would be followed
immediately by the terminal arrow at `i`, forcing `i=p`, contrary to
`p notin I`.  Reversing strings pairs every positive `e_i` back with a unique
positive `d_p`.  Finally `tau:V-P -> V-I` is a bijection, so
`|P-C|=|I-C|` and the zero degrees pair as well.  Therefore

```text
multiset{d_p:p in P-C}=multiset{e_i:i in I-C}.                 (3.2)
```

Equations `(2.2)`--`(3.2)` prove `F_Q(t)=F_S(t)` and HSP-TQ.

## 4. A hostile cyclic, overlapping, multiplicity example

The following ten-vertex example checks all delicate features at once:

```text
tau(4)=2, tau(5)=3, tau(6)=7, tau(8)=9;

2->3->4->5->2;
2(0->6), 3(1->6), 2(7->0), 3(7->1), 6->7;
0->8, 9->0, 8->9.
```

Here `C={0,1}`.  The meshes at `4,5,8` are respectively the unit singletons
`{3},{4},{0}`, while the mesh at `6` is the PI-supported multiset
`2{0}+3{1}`.  The central root `0` is shared by the singleton and branching
parts; the chain through `4,5` gives a positive off-`C` boundary degree, and
`5->2`, `6->7`, `8->9` close three oriented cycles through unused boundaries.
The endpoint `5`, whose root `4` is nonprojective, is forced absent.

Directly from `(2.2)`,

```text
H_C(t)=1+t(1+t)^2+t(1+t)+t^2(1+t)^2
      =1+2t+4t^2+3t^3+t^4.
```

The off-central degrees on both sides are `{0,0,0,1}`, so

```text
F_Q(t)=F_S(t)=H_C(t)(1+t)^3(1+t+t^2)
       =1+6t+19t^2+40t^3+59t^4+62t^5
          +46t^6+23t^7+7t^8+t^9.
```

The full positive-part ladder engine returns the corresponding kept profile

```text
[0,1,7,23,46,62,59,40,19,6,1]
```

on both sides.  This is diagnostic, not proof input.  A separate scratch
exhaustion found no counterexample among all 39,897 binary hybrid
presentations through four vertices (39,663 cyclic; 15,536 branching; 192
with overlapping branching supports), or among 3,330 multiplicity-at-most-two
hybrid presentations through three vertices (1,779 with repeated PI
multiplicity; 18 with overlapping branching supports).  The scratch command
was

```bash
bash tools/uv-run python \
  .research-scratch/op-invariance/hybrid-theorem-independent-audit-20260713/audit_hybrid.py
```

## 5. Actual algebras collapse to PI-AR

Let `A` be representation-finite and suppose every almost-split middle is
either indecomposable or has all indecomposable summands projective-injective.
For an indecomposable middle

```text
0 -> tau X -> Y -> X -> 0,
```

full-set Q coverage forces `Y` to be projective.  Indeed, if `Y` were
nonprojective, the middle of the almost-split sequence ending at `Y` contains
`tau X`.  This summand is noninjective, so that middle cannot use the
PI-supported alternative; it must be indecomposable and hence equal to
`tau X`.  The second Q ladder layer is then `tau X-tau X=0`, before any
projective wall, contradicting the fact that the empty subcategory is
quotient-closed.  The reverse argument forces `Y` to be injective.

Thus every indecomposable middle is projective-injective, while the other
middles are PI-supported by hypothesis.  The algebra class is exactly PI-AR,
not a larger hybrid class.  This argument uses actual Krull--Schmidt support,
not equality of AR valuation coordinates; together with the field-free
factor-ladder/PI-AR proof it removes the unnecessary algebraically closed
restriction from the corollary.

## Audit verdict

HSP-TQ is independently reproved.  Its explicit polynomial and no-acyclicity
claim are correct.  The algebra corollary is correct but is a recovery of the
field-free PI-AR class, as the original note already correctly warns.

## Proposed ledger changes

None without owner instruction.
