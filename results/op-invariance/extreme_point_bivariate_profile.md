# Bivariate cover-degree and violation-distribution discriminators

Script: `experiments/op-invariance/extreme_point_bivariate_profile.py`
Command: `uv run python experiments/op-invariance/extreme_point_bivariate_profile.py`
Date: 2026-07-16T06:31:47+09:00
Conventions: right modules over GF(2); zero-based QPA indecomposable indices; quotient closure = ind Fac(add C) tested on direct sums via trace; submodule closure dual via joint kernels; kept-set grading by |C|; down(C)=#{x in C : C-x closed}, up(C)=#{x not in C : C+x closed}; Omega = noninjective indecomposables; V_Q(R), V_S(R) as in the module docstring; scope is exactly the listed fixed algebras over GF(2)

Part A compares the (size, lower-cover degree) and (size, upper-cover degree) bivariate profiles of the two closure lattices; down-profile equality is a necessary condition for a graded intertwiner between the two closure operators.  Part B compares the faithful-boundary violation distributions; their v=0 rows are the two faithful boundary enumerators.

| case | n | #LQ | #LS | OP | down | up | Omega | boundary | violation |
|---|---:|---:|---:|---|---|---|---:|---|---|
| A2_linear | 3 | 6 | 6 | True | True | True | 1 | True | True |
| A3_linear | 6 | 24 | 24 | True | True | True | 3 | True | True |
| A3_zigzag | 6 | 24 | 24 | True | False | False | 3 | True | True |
| A4_linear | 10 | 120 | 120 | True | True | True | 6 | True | True |
| nak_A4_rad2 | 7 | 54 | 54 | True | True | True | 3 | True | True |
| kx2_selfinj | 2 | 3 | 3 | True | True | True | 1 | True | True |
| C3_nakayama_rad2 | 6 | 27 | 27 | True | True | True | 3 | True | True |
| C3_nakayama_rad3 | 9 | 64 | 64 | True | True | True | 6 | True | True |
| lollipop_r3 | 7 | 20 | 20 | True | False | False | 5 | True | True |
| loop_two_exits | 11 | 96 | 96 | True | False | False | 8 | True | False |
| bowtie | 11 | 126 | 126 | True | True | True | 8 | True | True |
| string_cycle_beta_delta | 11 | 96 | 96 | True | False | False | 8 | True | False |
| Auslander_kx3 | 21 | 738 | 738 | True | True | True | 18 | None | None |
| res7_k2 | 6 | 16 | 16 | True | True | True | 4 | True | True |
| D4_hereditary | 12 | 192 | 192 | True | False | False | 8 | True | False |
| comm_square | 11 | 168 | 168 | True | True | True | 7 | True | True |
| star_tail | 14 | 576 | 576 | True | False | False | 9 | True | False |
| crossing | 13 | 504 | 504 | True | True | True | 8 | True | True |
| D5_hereditary | 20 | 1920 | 1920 | True | False | False | 15 | None | None |

## A3_zigzag: cover-profile differences

- down_Q - down_S = `+1*u^3*v^1 -1*u^3*v^2 -1*u^4*v^1 +3*u^4*v^2 -2*u^4*v^3 -1*u^5*v^2 +2*u^5*v^3 -1*u^5*v^4`
- up_Q - up_S = `-1*u^1*v^2 +2*u^1*v^3 -1*u^1*v^4 -1*u^2*v^1 +4*u^2*v^2 -4*u^2*v^3 +1*u^2*v^4 +2*u^3*v^1 -3*u^3*v^2 +1*u^3*v^3`

## lollipop_r3: cover-profile differences

- down_Q - down_S = `+1*u^3*v^1 -1*u^3*v^2 +1*u^4*v^2 -1*u^4*v^3 +1*u^5*v^2 -1*u^5*v^3 -1*u^6*v^1 +2*u^6*v^2 -1*u^6*v^3`
- up_Q - up_S = `-1*u^1*v^1 +2*u^1*v^2 -1*u^1*v^3 +1*u^2*v^1 -1*u^2*v^2 +1*u^3*v^1 -1*u^3*v^2 +1*u^4*v^1 -1*u^4*v^2`

## loop_two_exits: cover-profile differences

- down_Q - down_S = `-3*u^3*v^1 +3*u^3*v^2 +2*u^4*v^1 -9*u^4*v^2 +7*u^4*v^3 +1*u^5*v^1 -6*u^5*v^3 +5*u^5*v^4 -1*u^6*v^2 +1*u^6*v^5 +3*u^7*v^2 -6*u^7*v^3 +3*u^7*v^4 -1*u^8*v^1 +1*u^8*v^3 +1*u^9*v^1 -3*u^9*v^2 +2*u^9*v^4 +2*u^10*v^2 -3*u^10*v^3 +1*u^10*v^5`
- up_Q - up_S = `+2*u^1*v^2 -3*u^1*v^3 +1*u^1*v^5 +1*u^2*v^1 -3*u^2*v^2 +2*u^2*v^4 -6*u^3*v^2 +4*u^3*v^3 +3*u^3*v^4 -1*u^3*v^7 -3*u^4*v^2 +3*u^4*v^3 -3*u^5*v^1 +3*u^5*v^2 +3*u^6*v^2 -6*u^6*v^3 +3*u^6*v^4 +3*u^7*v^1 -9*u^7*v^2 +7*u^7*v^3 -1*u^7*v^4 -6*u^8*v^1 +9*u^8*v^2 -3*u^8*v^3`

## loop_two_exits: violation-distribution difference

- D_Q - D_S = `-1*u^1*v^4 +1*u^1*v^5 -4*u^2*v^3 +2*u^2*v^4 +2*u^2*v^5 -5*u^3*v^2 -2*u^3*v^3 +7*u^3*v^4 -2*u^4*v^1 -6*u^4*v^2 +8*u^4*v^3 -3*u^5*v^1 +3*u^5*v^2`

## string_cycle_beta_delta: cover-profile differences

- down_Q - down_S = `+1*u^3*v^1 -1*u^3*v^2 +2*u^4*v^2 -2*u^4*v^3 -1*u^5*v^1 +3*u^5*v^2 -1*u^5*v^3 -1*u^5*v^4 -1*u^6*v^1 +2*u^6*v^2 +1*u^6*v^3 -2*u^6*v^4 +1*u^7*v^1 -6*u^7*v^2 +9*u^7*v^3 -4*u^7*v^4 +1*u^8*v^2 -3*u^8*v^3 +3*u^8*v^4 -1*u^8*v^5 +1*u^9*v^2 -1*u^9*v^3 -1*u^10*v^2 +2*u^10*v^3 -1*u^10*v^4`
- up_Q - up_S = `-1*u^1*v^2 +2*u^1*v^3 -1*u^1*v^4 +1*u^2*v^3 -1*u^2*v^4 +2*u^3*v^2 -3*u^3*v^3 +2*u^3*v^4 -1*u^3*v^5 +2*u^4*v^3 -2*u^4*v^4 +1*u^5*v^1 -2*u^5*v^3 +2*u^5*v^4 -1*u^5*v^5 -1*u^7*v^1 +3*u^7*v^2 -3*u^7*v^3 +1*u^7*v^4 +2*u^8*v^1 -3*u^8*v^2 +1*u^8*v^3`

## string_cycle_beta_delta: violation-distribution difference

- D_Q - D_S = `+1*u^1*v^3 -1*u^1*v^4 +2*u^2*v^2 -1*u^2*v^3 -1*u^2*v^5 +1*u^3*v^1 +1*u^3*v^2 +1*u^3*v^3 -3*u^3*v^4 +1*u^4*v^1 +2*u^4*v^2 -3*u^4*v^3 +1*u^5*v^1 -1*u^5*v^2`

## D4_hereditary: cover-profile differences

- down_Q - down_S = `-3*u^3*v^1 +3*u^3*v^2 +2*u^4*v^1 -12*u^4*v^2 +10*u^4*v^3 +1*u^5*v^1 +2*u^5*v^2 -15*u^5*v^3 +12*u^5*v^4 -6*u^6*v^4 +6*u^6*v^5 +3*u^7*v^2 -7*u^7*v^3 +3*u^7*v^4 +1*u^7*v^6 -1*u^8*v^1 +4*u^8*v^3 -6*u^8*v^4 +3*u^8*v^5 +1*u^9*v^1 -4*u^9*v^2 +3*u^9*v^4 +3*u^10*v^2 -6*u^10*v^3 +3*u^10*v^5 +2*u^11*v^3 -3*u^11*v^4 +1*u^11*v^6`
- up_Q - up_S = `+2*u^1*v^3 -3*u^1*v^4 +1*u^1*v^6 +3*u^2*v^2 -6*u^2*v^3 +3*u^2*v^5 +1*u^3*v^1 -3*u^3*v^2 -6*u^3*v^3 +6*u^3*v^4 +3*u^3*v^5 -1*u^3*v^8 -6*u^4*v^2 +1*u^4*v^3 +6*u^4*v^4 -1*u^4*v^7 -6*u^5*v^2 +6*u^5*v^3 -3*u^6*v^1 +3*u^6*v^2 +3*u^6*v^3 -6*u^6*v^4 +3*u^6*v^5 +6*u^7*v^2 -15*u^7*v^3 +10*u^7*v^4 -1*u^7*v^5 +3*u^8*v^1 -15*u^8*v^2 +16*u^8*v^3 -4*u^8*v^4 -6*u^9*v^1 +9*u^9*v^2 -3*u^9*v^3`

## D4_hereditary: violation-distribution difference

- D_Q - D_S = `-1*u^1*v^3 +1*u^1*v^4 -3*u^2*v^2 +3*u^2*v^4 -2*u^3*v^1 -6*u^3*v^2 +6*u^3*v^3 +2*u^3*v^4 -5*u^4*v^1 +5*u^4*v^3 -3*u^5*v^1 +3*u^5*v^2`

## star_tail: cover-profile differences

- down_Q - down_S = `-3*u^3*v^1 +3*u^3*v^2 +2*u^4*v^1 -15*u^4*v^2 +13*u^4*v^3 +1*u^5*v^1 +1*u^5*v^2 -24*u^5*v^3 +22*u^5*v^4 +3*u^6*v^2 -10*u^6*v^3 -11*u^6*v^4 +18*u^6*v^5 +4*u^7*v^2 -5*u^7*v^3 -12*u^7*v^4 +6*u^7*v^5 +7*u^7*v^6 -1*u^8*v^1 +7*u^8*v^3 -13*u^8*v^4 +6*u^8*v^6 +1*u^8*v^7 +1*u^9*v^1 -5*u^9*v^2 +3*u^9*v^3 -3*u^9*v^5 +3*u^9*v^6 +1*u^9*v^7 +3*u^10*v^2 -10*u^10*v^3 +4*u^10*v^4 +3*u^10*v^6 +1*u^11*v^2 +1*u^11*v^3 -9*u^11*v^4 +3*u^11*v^5 +4*u^11*v^6 +3*u^12*v^3 -4*u^12*v^4 -3*u^12*v^5 +3*u^12*v^6 +1*u^12*v^7 +2*u^13*v^4 -3*u^13*v^5 +1*u^13*v^7`
- up_Q - up_S = `+2*u^1*v^4 -3*u^1*v^5 +1*u^1*v^7 +3*u^2*v^3 -4*u^2*v^4 -3*u^2*v^5 +3*u^2*v^6 +1*u^2*v^7 +1*u^3*v^2 +2*u^3*v^3 -15*u^3*v^4 +6*u^3*v^5 +7*u^3*v^6 -1*u^3*v^9 +4*u^4*v^2 -15*u^4*v^3 -5*u^4*v^4 +15*u^4*v^5 +3*u^4*v^6 -1*u^4*v^8 -1*u^4*v^9 +1*u^5*v^1 -3*u^5*v^2 -18*u^5*v^3 +13*u^5*v^4 +9*u^5*v^5 -2*u^5*v^8 -9*u^6*v^2 -2*u^6*v^3 +15*u^6*v^4 -6*u^6*v^5 +3*u^6*v^6 -1*u^6*v^7 -9*u^7*v^2 +15*u^7*v^3 -12*u^7*v^4 +4*u^7*v^5 +2*u^7*v^6 -3*u^8*v^1 +6*u^8*v^2 -6*u^8*v^3 -5*u^8*v^4 +9*u^8*v^5 -1*u^8*v^6 +3*u^9*v^2 -21*u^9*v^3 +23*u^9*v^4 -5*u^9*v^5 +3*u^10*v^1 -21*u^10*v^2 +25*u^10*v^3 -7*u^10*v^4 -6*u^11*v^1 +9*u^11*v^2 -3*u^11*v^3`

## star_tail: violation-distribution difference

- D_Q - D_S = `-1*u^1*v^4 +1*u^1*v^5 -4*u^2*v^3 +1*u^2*v^4 +3*u^2*v^5 -5*u^3*v^2 -6*u^3*v^3 +9*u^3*v^4 +2*u^3*v^5 -2*u^4*v^1 -11*u^4*v^2 +6*u^4*v^3 +7*u^4*v^4 -5*u^5*v^1 -3*u^5*v^2 +8*u^5*v^3 -3*u^6*v^1 +3*u^6*v^2`

## D5_hereditary: cover-profile differences

- down_Q - down_S = `-3*u^3*v^1 +3*u^3*v^2 -13*u^4*v^2 +13*u^4*v^3 -7*u^5*v^2 -15*u^5*v^3 +22*u^5*v^4 +2*u^6*v^1 -9*u^6*v^2 -16*u^6*v^3 +5*u^6*v^4 +18*u^6*v^5 +1*u^7*v^1 +2*u^7*v^2 -31*u^7*v^3 +1*u^7*v^4 +20*u^7*v^5 +7*u^7*v^6 -1*u^8*v^1 +6*u^8*v^2 -22*u^8*v^3 -21*u^8*v^4 +25*u^8*v^5 +12*u^8*v^6 +1*u^8*v^7 -7*u^9*v^3 -34*u^9*v^4 +21*u^9*v^5 +18*u^9*v^6 +2*u^9*v^7 +1*u^10*v^2 -5*u^10*v^3 -34*u^10*v^4 +10*u^10*v^5 +25*u^10*v^6 +3*u^10*v^7 -1*u^11*v^2 +7*u^11*v^3 -35*u^11*v^4 -8*u^11*v^5 +32*u^11*v^6 +5*u^11*v^7 -4*u^12*v^3 +3*u^12*v^4 -36*u^12*v^5 +26*u^12*v^6 +11*u^12*v^7 -1*u^13*v^2 -3*u^13*v^3 -4*u^13*v^4 -4*u^13*v^5 -3*u^13*v^6 +14*u^13*v^7 +1*u^13*v^8 -1*u^14*v^2 -2*u^14*v^3 -11*u^14*v^4 +7*u^14*v^5 +5*u^14*v^7 +2*u^14*v^8 +1*u^15*v^1 -1*u^15*v^2 -4*u^15*v^3 -4*u^15*v^4 -6*u^15*v^5 +12*u^15*v^6 +1*u^15*v^7 +1*u^15*v^8 +3*u^16*v^2 -4*u^16*v^3 -7*u^16*v^4 -1*u^16*v^5 +5*u^16*v^6 +4*u^16*v^7 +1*u^17*v^2 +2*u^17*v^3 -7*u^17*v^4 -3*u^17*v^5 +4*u^17*v^6 +3*u^17*v^7 +3*u^18*v^3 -3*u^18*v^4 -4*u^18*v^5 +2*u^18*v^6 +2*u^18*v^7 +2*u^19*v^4 -3*u^19*v^5 +1*u^19*v^7`
- up_Q - up_S = `+2*u^1*v^4 -3*u^1*v^5 +1*u^1*v^7 +3*u^2*v^3 -3*u^2*v^4 -4*u^2*v^5 +2*u^2*v^6 +2*u^2*v^7 +1*u^3*v^2 +3*u^3*v^3 -14*u^3*v^4 +2*u^3*v^5 +6*u^3*v^6 +3*u^3*v^7 -1*u^3*v^9 +4*u^4*v^2 -10*u^4*v^3 -15*u^4*v^4 +8*u^4*v^5 +16*u^4*v^6 -2*u^4*v^8 -1*u^4*v^9 +1*u^5*v^1 -20*u^5*v^3 -5*u^5*v^4 +14*u^5*v^5 +13*u^5*v^6 -4*u^5*v^7 +1*u^5*v^8 +1*u^5*v^9 -1*u^5*v^12 -4*u^6*v^2 -16*u^6*v^3 -8*u^6*v^4 +26*u^6*v^5 -5*u^6*v^6 +4*u^6*v^7 +5*u^6*v^8 -2*u^6*v^11 -7*u^7*v^2 -16*u^7*v^3 +10*u^7*v^4 -4*u^7*v^5 +3*u^7*v^6 +15*u^7*v^7 +3*u^7*v^8 -4*u^7*v^10 -6*u^8*v^2 -13*u^8*v^3 -3*u^8*v^4 -9*u^8*v^5 +26*u^8*v^6 +11*u^8*v^7 +1*u^8*v^8 -7*u^8*v^9 +1*u^9*v^1 -12*u^9*v^2 -6*u^9*v^3 -22*u^9*v^4 +22*u^9*v^5 +19*u^9*v^6 +6*u^9*v^7 -7*u^9*v^8 -1*u^9*v^9 -2*u^10*v^1 -4*u^10*v^2 -26*u^10*v^3 +2*u^10*v^4 +25*u^10*v^5 +9*u^10*v^6 -3*u^10*v^8 -1*u^10*v^9 +1*u^11*v^1 -13*u^11*v^2 -23*u^11*v^3 +18*u^11*v^4 +21*u^11*v^5 -2*u^11*v^7 -2*u^11*v^8 +1*u^12*v^1 -22*u^12*v^2 +25*u^12*v^4 -9*u^12*v^5 +6*u^12*v^6 -1*u^12*v^7 -4*u^13*v^1 -5*u^13*v^2 +4*u^13*v^3 -11*u^13*v^4 +15*u^13*v^5 +2*u^13*v^6 -1*u^13*v^7 -1*u^14*v^1 -4*u^14*v^2 -14*u^14*v^3 +11*u^14*v^4 +13*u^14*v^5 -5*u^14*v^6 -10*u^15*v^2 -7*u^15*v^3 +25*u^15*v^4 -8*u^15*v^5 -1*u^16*v^1 -15*u^16*v^2 +23*u^16*v^3 -7*u^16*v^4 -6*u^17*v^1 +9*u^17*v^2 -3*u^17*v^3`

