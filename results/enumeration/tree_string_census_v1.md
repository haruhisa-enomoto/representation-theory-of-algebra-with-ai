# Tree string algebra census v1

- Command: `uv run python experiments/enumeration/tree_string_census.py`
- Conventions: GF(2); tree string algebras; relations are arrow-index pairs (a,b) meaning composite a-then-b = 0; R_X by #ind.
- |L_Q| = |L_S| checked (OP count identity) in every case;
  rad^2-zero cases verified palindromic (r2z theorem).

| case | #ind | |L_Q| | |L_I| | R_Q palindromic |
|---|---|---|---|---|
| star3_2in1out_r2z | 8 | 72 | 200 | True |
| star3_2in1out_gentle | 9 | 96 | 352 | True |
| star4_2in2out_r2z | 11 | 288 | 1264 | True |
| star4_2in2out_gentle_crossing | 13 | 504 | 3312 | False |
| caterpillar_gentle | 16 | 1920 | 19776 | True |
| e6_shape_gentle | 19 | 3600 | 86176 | True |

Full polynomials in the JSON.
