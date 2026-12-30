# Tube Delta={2,m-1}: alive law, transfer automaton, duality certificate

Part A (alive law vs ladder): 346244 configs (m=6..9, all S, all T), mismatches: 0.
Part B (trace formula): 1008 S-words (m=4..9, x=2), fails: 0; automaton has 38 states.
Part C (transpose-duality certificate mod p=10007):
- strong four-letter SCC self-pairing: {'M': [False, True, True, True, True, True, True], 'B': [True, True, True, True, True, True, True], 'C': [True, True, True, True, True, True, True, True]}
- big-SCC two-letter factors at x0=3: dims [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 8], all paired: True
- big-SCC two-letter factors at x0=17: dims [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 8], all paired: True

Part D (general-d zigzag window law, layerwise): 1625 (d,L,z) triples (d=2..6, L<=25, all z, layerwise), mismatches: 0.

VERDICT: law exact: True; trace formula exact: True; certificate complete: True (big SCC via two-letter generic-x factors; all other components strongly self-paired); zigzag law exact: True.
