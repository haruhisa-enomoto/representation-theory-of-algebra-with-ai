# Expanded rational ARC witness

Field: Q.
Vertices: L0, L1, L2, L3, U0, U1, U2, U3.
Dimension vector: 26, 30, 40, 13, 0, 0, 0, 1.
Total dimension: 110.

## Bases and matrix convention

At vertex v of dimension d, the ordered basis is e(v,1), ..., e(v,d).
A zero-dimensional vertex has the empty basis. These are left-module
matrices in the traversal-order convention of
[the algebra presentation](arc-expanded-bound-quiver.md).

For a quiver arrow a:s->t, A(a) maps Z_t to Z_s on column vectors.
A listed entry `r c q` means that the coefficient of e(s,r) in
a.e(t,c) is q. Indices start at one. All unlisted entries are zero.
Thus A(a*b)=A(a)A(b). Idempotents act by the corresponding vertex
projections. Every arrow, including each zero matrix, is listed.

## All arrow matrices

```text
l0: L0 -> L0; shape 26 x 26
2 1 1/2
3 1 1/2
5 2 -4
5 3 -4
6 2 12
6 3 12
7 2 -4
7 3 -4
8 2 -1/6
8 3 -1/6
9 4 -1/4
10 4 -1/4
11 5 1/2
11 7 -1/2
12 5 1/2
12 7 -1/2
13 9 2
13 10 2
14 9 -6
14 10 -6
15 9 2
15 10 2
16 9 1/12
16 10 1/12
17 11 1/2
17 12 1/2
18 13 -1/4
18 15 1/4
19 13 -1/4
19 15 1/4
20 18 -1/4
20 19 -1/4
22 21 1
24 22 1
25 23 -1/2
26 25 -1/2
end
l1: L0 -> L0; shape 26 x 26
4 1 1
9 2 1
10 3 1
13 5 1
14 6 1
15 7 1
16 8 1
18 11 1
19 12 1
20 17 1
23 21 1
25 22 1
26 24 1
end
l2: L0 -> L1; shape 26 x 30
2 1 1/2
3 1 -1/2
5 2 4
5 4 4
6 2 -12
6 3 1/2
6 4 -12
7 2 4
7 4 4
8 2 1/6
8 4 1/6
8 5 2
9 6 -1/4
10 6 1/4
11 7 1/2
11 9 -1/2
12 7 -1/2
12 9 1/2
13 11 -2
13 13 -2
14 11 6
14 12 -1/4
14 13 6
15 11 -2
15 13 -2
16 11 -1/12
16 13 -1/12
16 14 -1
17 15 -1/2
17 16 1/2
17 18 -1/2
18 19 -1/4
18 21 1/4
19 19 1/4
19 21 -1/4
20 24 1/4
20 25 -1/4
20 27 1/4
24 29 -1
26 30 -1/4
end
l3: L0 -> L2; shape 26 x 40
1 1 1/2
2 2 3/2
3 4 1/2
5 7 -12
5 8 1/2
6 7 36
7 5 1/2
7 7 -12
8 6 1/2
8 7 -1/2
8 9 -1
9 10 -3/2
10 11 3/2
11 12 3/4
11 16 1/2
12 13 -1/2
13 20 12
13 21 -12
14 18 3/2
14 20 -36
14 21 36
15 18 -1
15 20 12
15 21 -12
16 19 -1
16 20 1/2
16 21 3/2
17 22 3/4
17 23 3/4
18 25 1/2
19 26 1
19 27 3/2
19 28 -3/2
20 29 1/2
20 30 3/2
20 31 -3/4
21 33 1
22 34 1
22 35 3
24 36 3
25 37 -3
26 38 -3
26 39 -3/2
end
l4: L1 -> L0; shape 30 x 26
2 1 1/2
4 1 1/2
7 2 4
7 3 -4
8 2 -12
8 3 12
9 2 4
9 3 -4
10 2 1/6
10 3 -1/6
11 4 -1/4
13 4 -1/4
15 5 1/2
15 7 -1/2
16 5 -1/2
16 8 12
17 6 -1
17 8 -72
18 7 -1/2
18 8 12
19 9 -2
19 10 2
20 9 6
20 10 -6
21 9 -2
21 10 2
22 9 -1/12
22 10 1/12
23 11 -1/2
23 12 1/2
24 13 -1/4
24 15 1/4
25 13 1/4
25 16 -6
26 14 1/2
26 16 36
27 15 1/4
27 16 -6
28 18 1/4
28 19 -1/4
29 21 1
30 23 1
end
l5: L1 -> L1; shape 30 x 30
2 1 1/2
4 1 -1/2
7 2 -4
7 4 4
8 2 12
8 3 1/2
8 4 -12
9 2 -4
9 4 4
10 2 -1/6
10 4 1/6
10 5 2
11 6 -1/4
13 6 1/4
15 7 1/2
15 9 -1/2
16 7 1/2
16 10 -12
17 8 1
17 10 72
18 9 1/2
18 10 -12
19 11 2
19 13 -2
20 11 -6
20 12 -1/4
20 13 6
21 11 2
21 13 -2
22 11 1/12
22 13 -1/12
22 14 -1
23 15 1/2
23 16 1/2
23 18 -1/2
24 19 -1/4
24 21 1/4
25 19 -1/4
25 22 6
26 20 -1/2
26 22 -36
27 21 -1/4
27 22 6
28 24 -1/4
28 25 -1/4
28 27 1/4
end
l6: L1 -> L1; shape 30 x 30
6 1 1
11 2 1
12 3 1
13 4 1
14 5 1
19 7 1
20 8 1
21 9 1
22 10 1
24 15 1
25 16 1
26 17 1
27 18 1
28 23 1
30 29 -2
end
l7: L1 -> L2; shape 30 x 40
1 1 1/2
2 2 3/2
4 4 -1/2
5 3 1/2
7 7 -12
7 8 -1/2
8 7 36
9 5 1/2
9 7 -12
10 6 1/2
10 7 -1/2
10 9 1
11 10 -3/2
13 11 3/2
14 11 -1
15 12 3/4
15 16 -1/2
16 14 -3/2
16 15 -12
17 15 72
18 13 1/2
18 14 3/2
18 15 -12
19 20 12
19 21 12
20 18 3/2
20 20 -36
20 21 -36
21 18 -1
21 20 12
21 21 12
22 19 -1
22 20 1/2
22 21 -3/2
23 22 3/4
23 23 -3/4
24 25 1/2
25 27 3
25 28 3/2
26 26 3
27 26 -1
27 27 -3/2
28 29 1/2
28 30 3/2
28 31 3/4
29 34 -1
29 35 3
30 37 6
end
l8: L2 -> L0; shape 40 x 26
2 1 1
3 1 1
6 3 1
7 3 1
9 2 1
10 4 1
11 4 1
12 5 1
12 6 -1/3
12 7 -2
13 5 -3
13 6 -1
14 5 1
14 7 -1
15 8 -3
17 9 1
19 10 1
20 10 1
21 9 1
22 12 1
23 11 2
24 13 1
25 14 1
25 15 3
26 14 -1
26 16 72
27 15 -1
27 16 -24
28 13 1
28 16 24
29 19 -3
30 19 1
31 18 2
32 20 2
35 21 1
36 22 1
37 23 1
38 25 1
40 26 1
end
l9: L2 -> L1; shape 40 x 30
2 1 1
3 1 -1
5 3 1
6 4 1
6 5 12
7 4 -1
9 2 -1
10 6 1
11 6 -1
12 7 1
12 8 -1/3
12 9 -2
13 7 3
13 8 1
14 7 -1
14 9 1
15 10 3
17 11 1
18 12 1
19 13 1
19 14 6
20 13 -1
21 11 -1
22 16 1
22 17 -1/3
22 18 -3
23 15 -2
24 19 1
25 20 1
25 21 3
26 20 1
26 22 -72
27 21 1
27 22 24
28 19 -1
28 22 -24
29 25 3
29 26 1
29 27 3
30 25 -1
30 27 1
31 24 -2
32 28 -2
36 29 -1
39 30 1
end
l10: L2 -> L2; shape 40 x 40
4 1 1
7 2 1
9 3 1
13 5 1
15 6 1
16 8 1
20 10 -1/2
21 11 -1/2
22 12 1
23 14 2
24 17 4
26 18 -1/2
26 19 24
27 19 -8
28 19 8
29 25 -1/2
31 27 -1
31 28 -1
32 30 -1
34 33 1
36 35 2
38 37 -1/2
39 37 -1
40 38 -1/2
40 39 1/4
end
l11: L2 -> L3; shape 40 x 13
6 1 1
9 1 -1/2
12 2 1
16 2 3/2
19 3 6
20 3 3
21 3 -3
22 4 3
23 4 3
24 5 -24
29 6 3
30 6 -2
31 6 2
32 7 1/2
32 8 1/2
33 9 1
34 10 3/2
35 10 1/2
36 11 6
38 12 -3
39 12 -6
40 13 -3
end
l12: L3 -> L2; shape 13 x 40
1 2 -3
1 3 -3
1 4 1/2
2 8 1/2
3 10 1/2
3 11 1/2
4 12 1/2
4 13 1/6
4 14 1
5 17 1/2
5 21 1/2
6 25 1/2
6 26 -1/2
6 27 -3/2
7 40 1
8 40 -1
10 33 1
11 35 1
12 37 1
13 38 1
end
u0: U0 -> U0; shape 0 x 0
end
u1: U0 -> U0; shape 0 x 0
end
u2: U0 -> U1; shape 0 x 0
end
u3: U0 -> U2; shape 0 x 0
end
u4: U1 -> U0; shape 0 x 0
end
u5: U1 -> U1; shape 0 x 0
end
u6: U1 -> U1; shape 0 x 0
end
u7: U1 -> U2; shape 0 x 0
end
u8: U2 -> U0; shape 0 x 0
end
u9: U2 -> U1; shape 0 x 0
end
u10: U2 -> U2; shape 0 x 0
end
u11: U2 -> U3; shape 0 x 1
end
u12: U3 -> U2; shape 1 x 0
end
b0: L0 -> U0; shape 26 x 0
end
b1: L0 -> U0; shape 26 x 0
end
b2: L0 -> U2; shape 26 x 0
end
b3: L1 -> U1; shape 30 x 0
end
b4: L1 -> U1; shape 30 x 0
end
b5: L1 -> U3; shape 30 x 1
3 1 1
end
b6: L2 -> U0; shape 40 x 0
end
b7: L2 -> U2; shape 40 x 0
end
b8: L2 -> U2; shape 40 x 0
end
b9: L2 -> U2; shape 40 x 0
end
b10: L2 -> U3; shape 40 x 1
1 1 1
end
b11: L2 -> U3; shape 40 x 1
8 1 1
end
b12: L3 -> U1; shape 13 x 0
end
b13: L3 -> U2; shape 13 x 0
end
b14: L3 -> U2; shape 13 x 0
end
b15: L3 -> U3; shape 13 x 1
7 1 1
end
b16: L3 -> U3; shape 13 x 1
8 1 1
end
```

There are 439 nonzero entries in total. This is the complete action
list, not an instruction to extract unspecified matrices.

See [the construction and verification record](arc-explicit-witness.md)
for identification with the cone witness, reproducibility, and the
distinction between finite matrix checks and inherited all-degree
Ext vanishing.
