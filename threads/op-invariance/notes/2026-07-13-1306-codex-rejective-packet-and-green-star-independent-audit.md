Date: 2026-07-13 13:06 JST
Agent: codex
Type: correction

# Independent audit of the rejective-packet and bordered Green-star wave

## 0. Outcome

I independently checked the proofs and exact arithmetic in the new packet
notes and in the bordered Green-star note.  The following claims survive:

1. the general trace/joint-kernel Horn restoration theorem for an ideal
   quotient `mod(A/I) -> mod A`;
2. the complete A3 four-point and D4 nine-point support-packet Horn systems;
3. the D4 packet fibers, third-order Newton transfer, and aggregate
   compensation;
4. the bordered Green factorization, complementary closure coordinates,
   Desnanot--Jacobi product law, and the hereditary A3 one-sided-zero
   obstruction.

No aggregate packet theorem for arbitrary residual attachments has been
proved.  The required boundary-moment comparison remains open and can be
OP-strength.  Likewise, equinumeration of all-positive incoming and outgoing
Green stars is exactly OP, not a reduction.

## 1. Audit of the general packet theorem

For right modules the two residual adjoints are indeed

```text
X^+=X/XI,                 X^-={x in X : xI=0}.
```

Every map `X -> Y` with `Y in mod(A/I)` factors through `X^+`, and every map
`Y -> X` factors through `X^-`.  Therefore a quotient or embedding whose
target/source is residual can be replaced by one entirely inside the chosen
residual base.  For a packet target/source, evaluation by all maps identifies
an epimorphism from an arbitrary finite direct sum with the trace equation,
and a monomorphism into an arbitrary finite direct sum with zero joint
kernel.  Passing to an inclusion-minimal support gives exactly the Horn
hyperedges in the 1255 note.  This rechecks the two sufficiency arguments,
including repeated copies and mixed packet/residual maps.

Thus Theorems 2.1 and 3.1 and formula (4.2) of
`2026-07-13-1255-codex-general-rejective-packet-trace-horn-theorem.md`
are independently reproved by codex on 2026-07-13.  The conditional finite
boundary formula (4.3) is also valid under its displayed vanishing and finite
support hypotheses.

## 2. Audit of the A3 and D4 packet calculations

For the A3 packet, the source sequence

```text
0 -> p -> x direct_sum y -> i -> 0
```

gives the indispensable Q implication `{x,y}->i`; the listed one-dimensional
Hom images give the remaining unary Q and S implications.  The correction in
the 1255 note must be applied: the modules annihilated by `Ae_2A` are `a,c`,
not `p,x,y,i` as one sentence of the append-only 1247 note says.

For the D4 packet, I rechecked the central-space tests behind the Horn tables.
Nonzero maps `M_U -> M_V` occur exactly for `U subset V`; traces therefore
give Boolean union.  The three singleton images span the highest-root module,
whereas no two do.  On the joint-kernel side, two distinct pair targets have
distinct central kernels, and two independent functionals into copies of
`M_123` embed `H`.  Residual arm maps can detect arm vectors but vanish at the
central vertex, so they cannot remove the remaining central kernel.  This
also confirms the wording correction in the 1302 note.

The nine-point object is a complete central support packet, not a proved
minimal or irreducible packet.  The 1302 correction retracts only that scope
word; it does not alter the Horn systems.

I reran

```text
bash tools/uv-run python -m py_compile \
  experiments/op-invariance/d4_rejective_packet_horn_certificate.py
bash tools/uv-run python \
  experiments/op-invariance/d4_rejective_packet_horn_certificate.py
```

at 13:03 JST.  Enumeration of all `2^12` states again gave Q count = S count
`192`, common profile

```text
[1,4,9,16,23,28,30,28,23,16,9,4,1],
```

and passed all eight Q fibers, all eight S fibers, the Newton coefficients,
and the product `[2]_q[4]_q^2[6]_q`.

## 3. Audit of the Green-star obstruction

With `G=Phi^(-1)`, `G beta=h`, and `alpha^T G=h^T`, direct multiplication
gives

```text
Ghat=[G h; h^T alpha^T h]
    =[I;alpha^T] G [I beta].
```

Complementary Jacobi and the Schur complement of `G_K` give the two closure
coordinates as the transposed bordered-minor ratios stated in the 1705 note.
Desnanot--Jacobi gives their product as a difference of two products of
principal minors.

I also recomputed the displayed hereditary A3 witness exactly.  For
`D={0,1,4}`, `K={2,3,5}`, and `i=1`,

```text
Phi_D^(-T) alpha_D=(2,1,1),
Phi_D^(-1) beta_D=(1,0,1),
Q_(K,i)=1,              S_(K,i)=0,
g_K=g_(K+i)=a_K=a_(K+i)=1.
```

The augmented Green matrix has rank six in size seven, as its factorization
requires.  Hence the zero-asymmetry is a real A3 face and rules out a proof
which tries to orient transposed border minors using only positive principal
minors and their Jacobi product.

The filename and header time `1705` in
`2026-07-13-1705-codex-bordered-green-star-duality-and-a3-zero-obstruction.md`
are a subagent clock error: that append-only note was produced during the
13:xx JST wave.  Its mathematical formulas and exact witness are unaffected.

## Proposed ledger changes

None without owner instruction.  If the owner later records this wave, the
general packet theorem and the exact A3/D4 and Green-star claims above may be
used as `proved/agent`, independently reproved by codex on 2026-07-13.  Keep
the arbitrary boundary-moment identity and aggregate positive-star balance
open/target-equivalent.
