Date: 2026-07-11 15:25 JST
Agent: codex
Type: proof

# Q8 audit: hereditary residual--Cambrian theorem

## Verdict

**Pass** over an algebraically closed field for simply-laced Dynkin quivers,
with finite-dimensional right-module and right-weak-order conventions.  The
two BGP residual recursions, their match with Reading's Cambrian recursion,
the induction, and the ORT torsion-pair step independently reconstruct.  The
finite Weyl computations remain calibration only.

For the sink-first compatible Coxeter element `c` and the ORT quotient-closed
subcategory `C_w`, the audited identities are

```text
partial(C_w) = F_{pi_down^c(w)},
nabla(partial(C_w)) = C_{pi_up^c(w)}.
```

Here `F_v` is the torsion-free class indexed by the `c`-sortable element `v`,
and `pi_down`, `pi_up` are respectively the bottom and top of the
`c`-Cambrian congruence class in **right** weak order.

## The categorical reflection setup

Let `i` be a sink in the right-module convention, `S=S_i` its simple
projective, and `Q'` the quiver obtained by reflection at `i`.  Let `S'` be
the new simple and

```text
R:E -> E',                 L:E' -> E
```

the inverse BGP equivalences between the additive categories with no `S` or
`S'` summand.  They are exact on these subcategories.

For quotient-closed `C^-` not containing `S`, set

```text
C^+ = add(C^-,S),
C'  = add(S',R(C^-)),
D'  = partial_{Q'}(C').
```

The reflected category `C'` is quotient-closed by the ORT reflection lemma.
The two residual formulas are

```text
(R-) partial_Q(C^-) = add(S,L(D')),
(R+) partial_Q(C^+) = K_i(D'),
```

where

```text
K_i(D') = add{Y/Tr_S(Y) : Y in L(D')}.
```

## Independent proof of `(R-)`

A nonzero map to the simple projective `S` splits.  Hence a module has no
`S` summand exactly when it has no map to `S`, and `E` is quotient-closed.
Every module decomposes as `S^m direct-sum X_0` with `X_0 in E`.

Since `C^-` omits `S`, maps from `C^-` to `S` vanish.  The trace and residual
of `X_0` remain in `E`, and exact full faithfulness gives

```text
R(Tr_{C^-}(X_0)) = Tr_{R(C^-)}(R X_0),
R(X_0/Tr_{C^-}(X_0))
  = R X_0/Tr_{R(C^-)}(R X_0).
```

There are no maps from `S'` into an object of `E'`, while the residual of an
`S'` summand for `C'` is zero.  Thus `D'` is exactly the reflected `S`-free
part of `partial(C^-)`; the omitted residual is `S` itself, whose `C^-` trace
is zero.  This proves `(R-)`.

## Independent proof of `(R+)`

Put `T=Tr_{C^-}(X)`.  Projectivity of `S` makes
`Hom(S,X) -> Hom(S,X/T)` surjective, so

```text
(T+Tr_S(X))/T = Tr_S(X/T),
X/Tr_{C^+}(X) = (X/T)/Tr_S(X/T).
```

Apply `(R-)` to the possible modules `X/T`.  The `S` summand is killed, and
the remaining residuals are exactly `K_i(D')`.  At a sink, quotienting by
the `S`-trace deletes the vector space at `i`; after reflection this is the
restriction of the `Q'` representation to `Q-i`.  This proves `(R+)`.

## Exact match with Cambrian recursion

Write `s=s_i` and

```text
c=s c_bar,                    c'=c_bar s=scs.
```

ORT's missing-module word gives the parallel quotient-category recursion:

- if `length(sw)<length(w)`, then `C_w` omits `S` and reflects to `C_{sw}`
  for `Q'`;
- if `length(sw)>length(w)`, then `C_w` contains `S`; after removing that
  summand, the reflected category is indexed by the same `w` for `Q'`.

In the descent branch, Reading's recursion is

```text
pi_down^c(w) = s pi_down^{c'}(sw).
```

For a reduced product `sv`,

```text
Inv(sv) = {alpha_s} union s Inv(v).
```

BGP reflection sends the indecomposable with root `beta` to the one with
root `s beta`; adding `S` contributes `alpha_s`.  Hence Reading's descent
branch is exactly `(R-)` on the torsion-free classes.

For the ascent branch put

```text
v' = pi_down^{c'}(w),          J=Simp(W)-{s},
u  = (v')_J.
```

Parabolic restriction of a `c'`-sortable element is `c_bar`-sortable, so
`u` is `c_bar`-sortable below `w_J`.  Conversely,
`pi_down^{c_bar}(w_J)`, viewed in `W`, is `c'`-sortable and below `w`; by
maximality it lies below `v'`, and because it belongs to `W_J`, below
`(v')_J`.  Therefore

```text
(v')_J = pi_down^{c_bar}(w_J) = pi_down^c(w).
```

Now `i` is a source in `Q'`.  Restriction to `Q-i` is a submodule, so for
the submodule-closed torsion-free class `F_{v'}`,

```text
K_i(F_{v'}) = F_{v'} intersect mod k(Q-i) = F_{(v')_J}.
```

This is exactly `(R+)` matched with Reading's ascent formula.  It also
checks that the proof uses the right-weak parabolic projection; replacing it
by left weak order would be wrong.

## Well-founded induction

At a descent the recursion replaces `w` by `sw` and lowers Coxeter length.
At an ascent it cyclically rotates the initial letter of `c` to the end and
leaves `w` unchanged.  Every nonidentity `w` has a left descent, so within at
most `rank(W)` cyclic rotations a descent is encountered.  Induction on
`length(w)`, secondarily on rotations until the next descent, is therefore
well founded.  For `w=e`, `C_e=mod kQ` and
`partial(C_e)=0=F_e`.

The categorical and Cambrian recursions have the same two branches and base,
which proves the first identity.

## The upward projection and consequences

Let `v=pi_down^c(w)`.  ORT Section 11 identifies the torsion pair

```text
(C_{hat v},F_v),
```

where `hat v` is the unique longest element with sortable projection `v`.
Reading identifies `hat v=pi_up^c(w)`.  For a torsion-free class, `nabla`
is its left Hom-perpendicular torsion class, proving the second identity.

The stated consequences follow formally:

1. every `partial(C_w)` is extension-closed and torsion-free;
2. its fibers are exactly the Cambrian congruence classes, since `v -> F_v`
   is injective;
3. `nabla partial` is idempotent and is `pi_up` in ORT coordinates;
4. fixed quotient-closed classes are exactly torsion classes;
5. `partial nabla partial=partial` follows from
   `pi_down pi_up=pi_down`, and the other absorption identity is dual.

The deflation statement is also consistent with the conventions:
`pi_up(w)>=w` in right weak order enlarges the missing-root set, hence
`C_{pi_up(w)} <= C_w`.

## Exact literature audit

### Oppermann--Reiten--Thomas

Steffen Oppermann, Idun Reiten, and Hugh Thomas, *Quotient closed
subcategories of quiver representations*, Compositio Mathematica 151 (2015),
no. 3, 568--602, DOI 10.1112/S0010437X14007623.  Local source:
`references/items/papers/oppermann-reiten-thomas-quotient-closed-subcategories-of-quiver-representations/source/arxiv_2014-01-10.tex`.

Exact matches:

- lines 250--267: algebraically closed field, finite-dimensional right
  modules, and quotient-closed convention;
- lines 453--500: compatible Coxeter word and the missing-module ORT
  correspondence;
- lines 1752--1800: the BGP equivalence and quotient-closed reflected
  category;
- lines 2759--2769: compatible `c`, sortable elements, and their
  torsion-free classes;
- lines 2827--2842: explicit **right** weak order and sortable projection;
- lines 2844--2870: the unique longest element of a sortable fiber;
- lines 2911--2932 and 3090--3099: the associated torsion-free class and
  torsion-pair identification;
- lines 2934--2964: inversion roots and containment conventions.

### Reading

Nathan Reading, *Sortable elements and Cambrian lattices*, Algebra
Universalis 56 (2007), no. 3--4, 411--437.  Local source:
`references/items/papers/reading-sortable-elements-and-cambrian-lattices/source/sort_camb.tex`.

Exact matches:

- lines 111--142: sortable elements are congruence bottoms and the
  congruence is Cambrian;
- lines 242--278: right weak order, parabolic projection, and initial-letter
  conventions;
- lines 282--312: sortable reflection and parabolic restriction;
- lines 433--468: the two recursive branches for `pi_down` and its maximal
  characterization;
- lines 521--525 and 578--623: `pi_up`, common fibers, and interval classes.

Both are identified published sources, and their hypotheses and conventions
match the theorem's algebraically closed simply-laced Dynkin scope.

## Computational calibration

The stored checks cover every type-A orientation through `A_5` (12,588 Weyl
elements), the reflection recursion on 10,866 paired quotient classes and
21,732 branches, and all 192 elements of `D_4`, with no failures.  These runs
support convention control only; none is used in the proof verdict.

## Proposed ledger changes

- Record Q8 as **pass** in `result-audit` and advance to Q9.
- Add independent Q8 verification and exact ORT/Reading source provenance to
  `residual-cambrian` row 2.
- Preserve the algebraically closed field, right-module, sink-first, and
  right-weak-order scope explicitly.
