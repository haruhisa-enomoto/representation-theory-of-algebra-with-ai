Date: 2026-07-14T15:35:33+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: boundary-moment current; factor-tau ladder death geometry

# Projective-Q closure of the affine double wall and the exact nonprojective residual

## 1. Outcome

The principal `7/6` current left by the terminal double-wall Cech
decomposition has an exact projective/nonprojective split at

```text
Q=tau(Y).
```

Let

```text
P0={A,Q,U,X,Z}                                       (1.1)
```

be the quotient-side five-support obtained from the terminal W0 overlap

```text
R0={B,Z,U,Y,Q}                                       (1.2)
```

by the clean induced-contact anti-involution

```text
phi_B=(A B)(X Y)(Z Q), phi_B(U)=U.                   (1.3)
```

Then:

1. If `Q` is projective, `P0` and `R0` have isomorphic complete feasible
   families under Q/S reversal.  Both have local curvature one.  The two
   source projectives `A,Q` match the two terminal injectives `B,Z`, so the
   complete double-wall current, including its root-pair principal union,
   closes locally.
2. If `Q` is nonprojective, the induced Q-good family on `P0` is exactly

   ```text
   empty < A < AU < AUZ.                              (1.4)
   ```

   Hence `kappa_Q(P0)=1/6`, while `kappa_S(R0)=1`.
   The exact unmatched double-wall current has augmentation

   ```text
   1-1/6=5/6.                                        (1.5)
   ```

   It is precisely the two fixed-root coavailability charges `+2/3,+2/3`
   minus their common principal-overlap charge `+1/2`.

Thus the affine double-wall obstruction is confined to the
**nonprojective-Q root-birth sector**.  It is no longer an undifferentiated
terminal overlap.

This note is controlled by the transport correction
`2026-07-14-153142-codex-affine-wall-root-birth-transport-scope-correction.md`:
the statements below are endpoint feasible-family comparisons.  They do
not assert that good bases survive through an intermediate injective wall.

## 2. The internal Q-side support

Restrict the seven-vertex contact to (1.1).  Its induced arrows are exactly

```text
A->U,
U->Z,
Z->X,
X->U,
Q->U,                                                (2.1)
```

and its displayed internal translates are

```text
tau(X)=U,       tau(Z)=X.                             (2.2)
```

The other relevant translates leave `P0`:

```text
tau(U)=Y outside P0,
tau(Q) outside P0 if Q is nonprojective.              (2.3)
```

The second assertion follows from injectivity of `tau`: the internal values
`A,U,X,Y,Q` are already occupied respectively by `B,X,Z,U,Y` where
applicable, and `tau(Q)=Z` would force the forbidden arrow
`tau(Q)->Q` after the clean contact table.  It is enough below that no
internal path from `A` enters `Q`; this already follows from (2.1).

The four vertices `U,X,Z,Q` are nonprojective whenever `Q` is assumed
nonprojective; `A` is always projective.  Goodness is tested in the
restricted factor category, so no exterior kept root can repair an
internally unrooted subset.

## 3. Projective `Q`: full two-root closure

Assume `Q` is projective.  Then the projective roots of `P0` are exactly
`A,Q`, and (1.3) maps them to the injective roots `B,Z` of the terminal
S-support `R0`.

The induced-arrow anti-involution and displayed translate identities were
proved in
`2026-07-14-152734-codex-affine-return-cap-and-double-wall-cech-current.md`,
with ambient-wall scope corrected at 15:31.  In the present case the only
additional wall datum needed for `P0<->R0` is now also matched:

```text
A,Q projective  <->  B,Z injective.                  (3.1)
```

The Iyama factor-ladder criterion therefore gives the exact family

```text
empty;
A,Q;
AQ,AU,QU;
AQU,AUZ,QUZ;
AQUZ.                                                 (3.2)
```

Under `phi_B`, (3.2) maps term by term to

```text
empty;
B,Z;
BZ,BU,ZU;
BUZ,BUQ,ZUQ;
BUZQ,                                                 (3.3)
```

the established terminal family on `R0`.  The inaccessible coordinates
`X` and `Y` correspond.  Every available degree and every
`N_(e,r)` cell is preserved, not merely the total:

```text
kappa_Q(P0)=kappa_S(R0)=1.                            (3.4)
```

The return label is also accounted for.  The source arrow `Z->X` is sent
by the anti-involution to `Y->Q`.  Its simultaneous wall-cap label is
matched because `Z` is injective and `Q` is projective.  Thus the
projective-Q double wall is a genuinely decorated endpoint closure, not a
scalar coincidence.

For W2, compose the same endpoint role map with the established two-
replicate arrow zipper.  The terminal roles are

```text
(A,Q,U,X,Z) -> (s_b,s_z,z,x,u).                       (3.5)
```

The terminal factor-ladder family is again (3.3) after substitution, while
`A,Q` are the two source projectives and `s_b,s_z` the two terminal
injectives.  Equation (3.5) compares endpoints; it does not claim a
nonempty good family on the rootless intermediate role set.  Therefore the
projective-Q closure holds in both W0 and W2.

## 4. Nonprojective `Q`: exact source chain

Assume `Q` is nonprojective.  Then `A` is the unique projective in `P0`.
Every nonempty good subset must be internally rooted from `A`.

The arrow list (2.1) gives the following exhaustion.

- `A` and `AU` are good.
- `AUZ` is good: the path is `A->U->Z`, while `tau(Z)=X` is absent, so the
  factor ladder reaches `A`.
- No rooted good set contains `Q`, because no arrow path from `A` reaches
  `Q` and `Q` is not projective.
- A rooted subset containing `X` must contain `A,U,Z`.  It then contains

  ```text
  U->Z->X,       tau(X)=U,                            (4.1)
  ```

  so its distinguished factor ladder dies at the hook `(U,Z,X)`.

These cases prove (1.4).  Its availability data inside the five-support are

```text
a(A)=1,       a(AU)=1,       a(AUZ)=0.                (4.2)
```

Only `AU` contributes to the localized curvature formula, as an
`N_(2,1)` base.  Consequently

```text
kappa_Q(P0)=1/6.                                     (4.3)
```

This is the original quotient seat `AU->AUZ`, now placed in the canonical
five-support which is opposite to the terminal double-wall overlap.

## 5. The exact `5/6` root-birth current

At the terminal double wall, write `s_B,s_Z` for the two isolated terminal
seat cells, each of weight `1/6`.  Let `I_B,I_Z` be the two complete
principal charts and `I_BZ=I_B cap I_Z`.  The exact terminal weights are

```text
kappa(I_B)=kappa(I_Z)=5/6,
kappa(I_BZ)=1/2.                                     (5.1)
```

The lower root Cech current `Lambda_BZ` has weight `-1/6` and gives the
already proved entrance identity

```text
q_0=s_B+s_Z+Lambda_BZ,                               (5.2)
```

where `q_0` is the source seat (4.3), in curvature augmentation.

The full terminal current is

```text
R0=(I_B union I_Z)+Lambda_BZ,
I_B union I_Z=I_B+I_Z-I_BZ.                          (5.3)
```

Subtract (5.2) from (5.3).  In the nonprojective-Q case the exact residual
is

```text
Omega_npQ
 =(I_B-s_B)+(I_Z-s_Z)-I_BZ,                          (5.4)

kappa(Omega_npQ)
 =(5/6-1/6)+(5/6-1/6)-1/2
 =2/3+2/3-1/2
 =5/6.                                                (5.5)
```

Each `I_i-s_i` is exactly the `(r,u)=(2,1)` coavailable-square boundary
charge in the principal Stokes table.  The subtraction `I_BZ` is the
literal shared good three-base `BUZ` (and its zero-weight top), so it is the
mandatory root-pair overlap correction.  Formula (5.4) allocates every
principal cell through the two charts and their intersection; it neither
chooses one split token nor counts `BUZ` twice.

Thus the previous principal `7/6` gate has sharpened to one labelled
residual of weight `5/6`, supported only when `Q` is nonprojective.  Its
required partner is a nonprojective-Q direct-root/two-step-root current,
not another affine terminal seat.

## 6. Exact remaining gate

```text
CLOSED:
  full double-wall endpoint current when Q is projective;
  exact source family and kappa=1/6 when Q is nonprojective;
  exact nonprojective-Q residual
      (two +2/3 coavailability charges) - (one +1/2 overlap) = 5/6;
  W0/W2 endpoint role substitution at this scope.

OPEN:
  sigma pairing of Omega_npQ with the projective roots or two-step stems
  feeding the nonprojective vertex Q;
  hook-destroying/reverse/fixed contacts on those root stems;
  global occurrence-to-support assembly;
  universal corank five.
```

The remaining affine question is therefore no longer “what does the
double wall contribute?”  It is the precise root-seat question: where does
the nonprojective `Q` acquire its projective access, and how does that root
current absorb (5.4)?  This matches, rather than duplicates, the global
root-pair/lower-root gate.

## Proposed ledger changes

- Split the affine double-wall row by the projectivity of `Q=tau(Y)`.
- Record the projective-Q complete endpoint anti-isomorphism and local
  closure as `proved/agent`.
- Record the nonprojective-Q source family (1.4), source curvature `1/6`,
  and exact residual (5.4)--(5.5) as `proved/agent`.
- Replace the undifferentiated principal-`7/6` gate by sigma pairing of the
  labelled nonprojective-Q residual `Omega_npQ` of weight `5/6` with the
  direct-root/two-step-root current at `Q`.
