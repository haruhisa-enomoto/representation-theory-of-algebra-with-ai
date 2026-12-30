# Rank-three dimension-19 terminal-tail closure

Date: 2026-07-24T19:00:03+09:00
Agent: codex, with independent proofs and arithmetic audits by
`rank2_g4_theory` and `rank3_terminal_tail_audit`
Status: proved/agent (terminal-tail reduction);
verified-computationally (exact 141-profile census)

## Conclusion

Let `A` be a finite-dimensional split basic algebra over an arbitrary field
with exactly three simple modules, `det C(A)=-1`, and `dim_k A<=19`. Then

```text
gldim(A)>3.
```

Claim 96 proves the result through dimension 18 and reduces the strongly
connected dimension-19 case to 141 exact radical-layer profile orbits. The
argument below excludes all 141 without presentation enumeration or a new
minimal-relation lower bound.

## Conventions and inherited Betti box

Use the repository conventions

```text
C(j,v)=[P_v:S_j],
R(v,j)=dim Ext^1(S_v,S_j),
H_d(j,v)=[J^dP_v/J^(d+1)P_v:S_j].
```

Fix a simple `S_s` and suppose `pd S_s<=3`. Write its minimal resolution as

```text
0 -> Q_3 -> Q_2 -> Q_1 -> Q_0 -> S_s -> 0
```

and let `b_v` be the multiplicity of `P_v` in `Q_2`. Put

```text
sigma_v=(I-R-C^(-T))(s,v).
```

The Euler identity used in Claim 96 says that the multiplicity of `P_v` in
`Q_3` is `b_v+sigma_v`. Its nonnegativity gives

```text
ell_v=max(0,-sigma_v) <= b_v.
```

Claim 96 also gives the upper bound

```text
b_v <= u_v
 = min([Omega^2(S_s):S_v], graded minimal-relation capacity(s,v)).
```

Every one of the 141 stored profiles passes the old screen on both module
sides, so every interval `[ell_v,u_v]` is nonempty.

## Terminal-tail lemma

The terminal differential `Q_3 -> Q_2` is injective by exactness. Minimality
places its image in `JQ_2`, and its restriction to the radical is therefore
an injection

```text
JQ_3 -> J^2Q_2.                                  (1)
```

For each simple `S_j`, (1) gives

```text
sum_v (b_v+sigma_v)[JP_v:S_j]
 <= sum_v b_v[J^2P_v:S_j].                       (2)
```

The radical layers give

```text
[JP_v:S_j]=C(j,v)-delta_jv,
[J^2P_v:S_j]=C(j,v)-delta_jv-R(v,j).
```

Thus (2) is equivalent to

```text
T_sj(b)
 := sum_v b_v R(v,j)
    + sum_v sigma_v(C(j,v)-delta_jv)
 <= 0.                                           (3)
```

Because every `R(v,j)` is nonnegative, `T_sj(b)` is coordinatewise
nondecreasing in `b`. Hence its minimum on the complete Claim-96 Betti box is
attained at `b=ell`. It follows that:

- if `T_sj(ell)>0` for some `j`, no possible second Betti row can satisfy
  the terminal-tail injection;
- if every `T_sj(ell)<=0`, then `ell` itself satisfies all inequalities (3).

The single lower-bound evaluation is therefore an exact feasibility test for
the depth-one terminal-tail inequalities within the old Betti box. This
monotonicity is rank-generic.

## Exact application to the 141 profiles

The 141 source profiles lie over 44 `(C,R)` pair orbits and three Cartan
orbits. Their total-arrow distribution is

```text
7:8, 8:38, 9:54, 10:33, 11:8.
```

Directly on `A`, the simple-zero row fails in 130 profiles and passes in 11;
the other two simple rows pass in all profiles. The 11 direct-side survivors
have source indices

```text
24, 25, 44, 45, 105, 106, 107, 108, 136, 137, 138.
```

For `A^op`, transpose `C`, `R`, and every `H_d`. In all 141 profiles the
simple-zero resolution violates the `S_1` coordinate of (3). In the slack
convention

```text
[J^2Q_2:S_1]-[JQ_3:S_1],
```

the extremal value is `-1` in 65 profiles and `-2` in 76 profiles. It is
constant on each `(C,R)` pair orbit: 22 pairs give each value. Thus the
opposite-side test alone excludes all 141 profiles. Sequentially, the direct
side removes 130 and the opposite side removes the remaining 11.

The maintained implementation records 6,523 possible second Betti rows over
all direct profile/simple boxes and 6,594 on the opposite side. The
monotonicity lemma makes their enumeration unnecessary. As a redundant
audit, an independent implementation enumerated all rows and found 425
passing direct rows and 316 passing opposite rows; exactly 130 direct boxes
and 141 opposite boxes are empty. In particular, all 846 rows in the
opposite simple-zero boxes fail.

Finite left global dimension of a finite-dimensional algebra equals finite
right global dimension. Hence a hypothetical `gldim(A)<=3` also gives
`gldim(A^op)<=3`, and the opposite-side contradiction is valid.

## Reproducibility

- Source frontier:
  `rank-three-gldim3-frontier-d14-d19.json`
- New certificate:
  `rank-three-dimension19-gldim3-terminal-tail.json`
- Program:
  [`rank-three-dimension19-gldim3-terminal-tail.py`](../../../experiments/cartan-determinant-counterexample/rank-three-dimension19-gldim3-terminal-tail.py)
- Reusable implementation:
  [`profiles.py`](../../../lib/cartan_search/profiles.py)

Exact command:

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-three-dimension19-gldim3-terminal-tail.py \
  --output data/cartan-determinant-counterexample/rank-three-dimension19-gldim3-terminal-tail.json
```

The maintained run used Python `3.12.11`, deterministic integer arithmetic,
and no QPA computation. Focused unit tests verify the radical-composition
orientation, extremal slacks, failure support, and two-sided short circuit.
Two independent audits reconstructed every old Betti bound from raw
`C,R,H_d` data and reproduced the complete result.

## Canonical implications

- Add Claim 104.
- Extend the exactly-three-simple arbitrary-field `gldim>3` boundary through
  dimension 19.
- Supersede the 133 post-Claim-103 binary profiles as a live `G=3` frontier.
- Reuse the rank-generic extremal terminal-tail screen before launching new
  presentation censuses.
