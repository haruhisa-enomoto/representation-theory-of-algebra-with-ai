# K_{2,3} lock product-locality test (Conjecture W)

- Date: 2026-07-13  Agent: claude  Thread: wide-sperner
- Script: `experiments/wide-sperner/k23_product_locality_test.py`
- Command: `bash tools/uv-run python experiments/wide-sperner/k23_product_locality_test.py`
- Data: `data/wide-sperner/k23_product_locality_v1.json`
- Algebra data solely from the owner's FD-applet; conventions as in
  the census (`results/wide-sperner/k23_thin_window_lock_census_v1.md`).

## Statement tested

For every non-degenerate K_{2,3} lock in wide(A): (i) rk(X v Y) =
j+2 (tight); (ii) [meet of the six lowers, X v Y] is isomorphic to
M_3 x M_3; hence (iii) the z-element re-matching escape exists.

## Verdict

- hit cases recomputed: 512 (510 zoo + 2 hereditary controls)
- locks analyzed: 33730
- tight (dT = 2): 33729
- interval [W0,T] iso to M_3 x M_3: 2364
- VIOLATIONS: 31366

- dT distribution: {2: 33729, 3: 1}
- interval-size distribution: {25: 2364, 29: 432, 30: 10056, 33: 517, 34: 854, 35: 1260, 36: 6432, 37: 174, 38: 1622, 40: 2408, 41: 35, 42: 1988, 43: 202, 44: 744, 45: 32, 46: 293, 47: 193, 48: 968, 49: 2, 50: 208, 51: 121, 52: 584, 53: 111, 54: 101, 55: 130, 56: 144, 57: 4, 58: 108, 59: 65, 60: 94, 61: 28, 62: 260, 63: 4, 64: 301, 65: 19, 66: 130, 67: 32, 68: 28, 69: 11, 70: 42, 71: 5, 72: 30, 73: 2, 74: 48, 75: 13, 76: 63, 77: 10, 79: 3, 80: 174, 82: 48, 83: 4, 84: 34, 85: 4, 86: 1, 88: 74, 89: 1, 90: 12, 91: 18, 93: 2, 94: 9, 96: 15, 99: 2, 103: 1, 106: 3, 108: 14, 112: 16, 115: 1, 120: 2, 136: 12, 138: 2, 140: 4, 152: 1, 368: 1}
- z-escape-element distribution: {6: 2364, 8: 432, 9: 10056, 10: 517, 11: 854, 12: 1434, 13: 8054, 14: 35, 15: 2716, 16: 234, 17: 2717, 18: 195, 19: 696, 20: 122, 21: 1081, 22: 244, 23: 230, 24: 14, 25: 210, 26: 83, 27: 379, 28: 19, 29: 330, 30: 43, 31: 68, 32: 6, 33: 56, 34: 23, 35: 68, 36: 3, 37: 166, 38: 4, 39: 89, 40: 4, 41: 2, 42: 1, 43: 78, 44: 20, 45: 13, 47: 11, 48: 2, 50: 1, 51: 1, 53: 16, 57: 16, 58: 1, 59: 2, 71: 14, 73: 4, 79: 1, 143: 1}

## Violation samples

```json
[
 {
  "label": "zoo idx 37694",
  "lock": {
   "rank_j": 2,
   "dT": 2,
   "interval_size": 30,
   "is_m3m3": false,
   "z_escape_elements": 9,
   "X_wide": [
    "!a*!c",
    "c*a*!c*d*f",
    "d*f"
   ],
   "Y_wide": [
    "!c*d",
    "!c*d*!g",
    "!d*c*!a*!c*d*!g",
    "!d*c*a*!c*d",
    "!d*c*a*!c*d*!g",
    "5",
    "g*!d*c*a*!c*d*!g"
   ],
   "A_wides": [
    [
     "!a*!c",
     "!d*c*!a*!c*d*!g"
    ],
    [
     "5",
     "c*a*!c*d*f"
    ],
    [
     "!c*d",
     "!d*c*a*!c*d",
     "d*f"
    ]
   ]
  },
  "algebra_body": {
   "v": 5,
   "arrows": [
    [
     0,
     0
    ],
    [
     0,
     1
    ],
    [
     1,
     0
    ],
    [
     1,
     2
    ],
    [
     2,
     1
    ],
    [
     2,
     3
    ],
    [
     4,
     2
    ]
   ],
   "mono_relations": [
    [
     "a",
     "a"
    ],
    [
     "b",
     "c"
    ],
    [
     "b",
     "d"
    ],
    [
     "c",
     "b"
    ],
    [
     "d",
     "e"
    ],
    [
     "e",
     "d"
    ],
    [
     "g",
     "f"
    ]
   ]
  }
 },
 {
  "label": "zoo idx 37694",
  "lock": {
   "rank_j": 2,
   "dT": 2,
   "interval_size": 30,
   "is_m3m3": false,
   "z_escape_elements": 9,
   "X_wide": [
    "!a*!c",
    "c*a*!c*d*f",
    "d*f"
   ],
   "Y_wide": [
    "!c*d",
    "!c*d*!g",
    "!d*c*!a*!c*d*!g",
    "!d*c*a*!c*d",
    "!d*c*a*!c*d*!g",
    "5",
    "g*!d*c*a*!c*d*!g"
   ],
   "A_wides": [
    [
     "!a*!c",
     "!d*c*!a*!c*d*!g"
    ],
    [
     "5",
     "c*a*!c*d*f"
    ],
    [
     "!c*d*!g",
     "d*f",
     "g*!d*c*a*!c*d*!g"
    ]
   ]
  },
  "algebra_body": {
   "v": 5,
   "arrows": [
    [
     0,
     0
    ],
    [
     0,
     1
    ],
    [
     1,
     0
    ],
    [
     1,
     2
    ],
    [
     2,
     1
    ],
    [
     2,
     3
    ],
    [
     4,
     2
    ]
   ],
   "mono_relations": [
    [
     "a",
     "a"
    ],
    [
     "b",
     "c"
    ],
    [
     "b",
     "d"
    ],
    [
     "c",
     "b"
    ],
    [
     "d",
     "e"
    ],
    [
     "e",
     "d"
    ],
    [
     "g",
     "f"
    ]
   ]
  }
 },
 {
  "label": "zoo idx 37694",
  "lock": {
   "rank_j": 2,
   "dT": 2,
   "interval_size": 30,
   "is_m3m3": false,
   "z_escape_elements": 9,
   "X_wide": [
    "!a*!c",
    "c*a*!c*d*f",
    "d*f"
   ],
   "Y_wide": [
    "!c*d",
    "!c*d*!g",
    "!d*c*!a*!c*d*!g",
    "!d*c*a*!c*d",
    "!d*c*a*!c*d*!g",
    "5",
    "g*!d*c*a*!c*d*!g"
   ],
   "A_wides": [
    [
     "!a*!c",
     "!d*c*!a*!c*d*!g"
    ],
    [
     "5",
     "d*f"
    ],
    [
     "!c*d",
     "!d*c*a*!c*d",
     "c*a*!c*d*f"
    ]
   ]
  },
  "algebra_body": {
   "v": 5,
   "arrows": [
    [
     0,
     0
    ],
    [
     0,
     1
    ],
    [
     1,
     0
    ],
    [
     1,
     2
    ],
    [
     2,
     1
    ],
    [
     2,
     3
    ],
    [
     4,
     2
    ]
   ],
   "mono_relations": [
    [
     "a",
     "a"
    ],
    [
     "b",
     "c"
    ],
    [
     "b",
     "d"
    ],
    [
     "c",
     "b"
    ],
    [
     "d",
     "e"
    ],
    [
     "e",
     "d"
    ],
    [
     "g",
     "f"
    ]
   ]
  }
 },
 {
  "label": "zoo idx 37694",
  "lock": {
   "rank_j": 2,
   "dT": 2,
   "interval_size": 30,
   "is_m3m3": false,
   "z_escape_elements": 9,
   "X_wide": [
    "!a*!c",
    "c*a*!c*d*f",
    "d*f"
   ],
   "Y_wide": [
    "!c*d",
    "!c*d*!g",
    "!d*c*!a*!c*d*!g",
    "!d*c*a*!c*d",
    "!d*c*a*!c*d*!g",
    "5",
    "g*!d*c*a*!c*d*!g"
   ],
   "A_wides": [
    [
     "!a*!c",
     "!d*c*!a*!c*d*!g"
    ],
    [
     "5",
     "d*f"
    ],
    [
     "!c*d*!g",
     "c*a*!c*d*f",
     "g*!d*c*a*!c*d*!g"
    ]
   ]
  },
  "algebra_body": {
   "v": 5,
   "arrows": [
    [
     0,
     0
    ],
    [
     0,
     1
    ],
    [
     1,
     0
    ],
    [
     1,
     2
    ],
    [
     2,
     1
    ],
    [
     2,
     3
    ],
    [
     4,
     2
    ]
   ],
   "mono_relations": [
    [
     "a",
     "a"
    ],
    [
     "b",
     "c"
    ],
    [
     "b",
     "d"
    ],
    [
     "c",
     "b"
    ],
    [
     "d",
     "e"
    ],
    [
     "e",
     "d"
    ],
    [
     "g",
     "f"
    ]
   ]
  }
 },
 {
  "label": "zoo idx 37694",
  "lock": {
   "rank_j": 2,
   "dT": 2,
   "interval_size": 30,
   "is_m3m3": false,
   "z_escape_elements": 9,
   "X_wide": [
    "!a*!c",
    "c*a*!c*d*f",
    "d*f"
   ],
   "Y_wide": [
    "!c*d",
    "!c*d*!g",
    "!d*c*!a*!c*d*!g",
    "!d*c*a*!c*d",
    "!d*c*a*!c*d*!g",
    "5",
    "g*!d*c*a*!c*d*!g"
   ],
   "A_wides": [
    [
     "!a*!c",
     "!d*c*!a*!c*d*!g"
    ],
    [
     "!c*d",
     "!d*c*a*!c*d",
     "c*a*!c*d*f"
    ],
    [
     "!c*d*!g",
     "d*f",
     "g*!d*c*a*!c*d*!g"
    ]
   ]
  },
  "algebra_body": {
   "v": 5,
   "arrows": [
    [
     0,
     0
    ],
    [
     0,
     1
    ],
    [
     1,
     0
    ],
    [
     1,
     2
    ],
    [
     2,
     1
    ],
    [
     2,
     3
    ],
    [
     4,
     2
    ]
   ],
   "mono_relations": [
    [
     "a",
     "a"
    ],
    [
     "b",
     "c"
    ],
    [
     "b",
     "d"
    ],
    [
     "c",
     "b"
    ],
    [
     "d",
     "e"
    ],
    [
     "e",
     "d"
    ],
    [
     "g",
     "f"
    ]
   ]
  }
 }
]
```

## Scope

Bounded corpus test (every census hit case, all locks, no caps);
not a proof of Conjecture W.
