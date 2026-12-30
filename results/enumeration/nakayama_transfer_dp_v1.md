# Nakayama transfer DP v1

- Command: `uv run python experiments/enumeration/nakayama_transfer_dp.py`
- Conventions: GF(2)-free combinatorics; capped sum formula per capped T1 (conditional on pretorsion-partner row 1); states = age-sets; linear = boundary form, cyclic = trace (conjecture C2).
- Checks: DP vs every stored brute census (linear PT/tors, cyclic
  PT/tors traces, hereditary boundary).

| l | states | PT minimal recurrence | tors minimal recurrence | all brute checks |
|---|---|---|---|---|
| 2 | 4 | order 2: [5, 2] | order 2: [2, 1] | pass |
| 3 | 8 | order 4: [7, 8, 16, 4] | order 3: [2, 1, 2] | pass |
| 4 | 16 | order 8: [9, 20, 78, 276, 204, -8, -88, -16] | order 4: [2, 1, 2, 5] | pass |
| 5 | 32 | order 16: [11, 40, 228, 1680, 8580, 14080, 10960, -13280, -27808, -26848, -50416, -28864, -2368, -128, -1792, -256] | order 5: [2, 1, 2, 5, 14] | pass |

PT char polys (nonzero factors carry the recurrence; validity for n > deg by Cayley-Hamilton):

- l=2: `x**2*(x**2 - 5*x - 2)`; torsion `x**2*(x**2 - 2*x - 1)`
- l=3: `x**4*(x**4 - 7*x**3 - 8*x**2 - 16*x - 4)`; torsion `x**5*(x**3 - 2*x**2 - x - 2)`
- l=4: `x**8*(x**8 - 9*x**7 - 20*x**6 - 78*x**5 - 276*x**4 - 204*x**3 + 8*x**2 + 88*x + 16)`; torsion `x**12*(x**4 - 2*x**3 - x**2 - 2*x - 5)`
- l=5: `x**16*(x**16 - 11*x**15 - 40*x**14 - 228*x**13 - 1680*x**12 - 8580*x**11 - 14080*x**10 - 10960*x**9 + 13280*x**8 + 27808*x**7 + 26848*x**6 + 50416*x**5 + 28864*x**4 + 2368*x**3 + 128*x**2 + 1792*x + 256)`; torsion `x**27*(x**5 - 2*x**4 - x**3 - 2*x**2 - 5*x - 14)`

First 12 terms:

- l=2 PT: [3, 17, 91, 489, 2627, 14113, 75819, 407321, 2188243, 11755857, 63155771, 339290569]
- l=2 tors: [2, 5, 12, 29, 70, 169, 408, 985, 2378, 5741, 13860, 33461]
- l=2 cyclic PT traces n=1..6: [5, 29, 155, 833, 4475, 24041]
- l=2 cyclic tors traces n=1..6: [2, 6, 14, 34, 82, 198]
- l=3 PT: [3, 17, 155, 1273, 10435, 85777, 704907, 5792617, 47601747, 391174785, 3214538971, 26415969497]
- l=3 tors: [2, 5, 14, 37, 98, 261, 694, 1845, 4906, 13045, 34686, 92229]
- l=3 cyclic PT traces n=1..6: [7, 65, 559, 4561, 37467, 307961]
- l=3 cyclic tors traces n=1..6: [2, 6, 20, 50, 132, 354]
- l=4 PT: [3, 17, 155, 2073, 24051, 275377, 3167259, 36492201, 420312579, 4840583393, 55747856875, 642040376537]
- l=4 tors: [2, 5, 14, 42, 118, 331, 934, 2645, 7476, 21120, 59676, 168649]
- l=4 cyclic PT traces n=1..6: [9, 121, 1503, 17753, 202779, 2332489]
- l=4 cyclic tors traces n=1..6: [2, 6, 20, 70, 182, 504]
- l=5 PT: [3, 17, 155, 2073, 38227, 593537, 8985339, 136386329, 2079297091, 31732084977, 484067138123, 7383068392969]
- l=5 tors: [2, 5, 14, 42, 132, 387, 1130, 3317, 9786, 28932, 85352, 251613]
- l=5 cyclic PT traces n=1..6: [11, 201, 3335, 53953, 834091, 12610041]
- l=5 cyclic tors traces n=1..6: [2, 6, 20, 70, 252, 672]
