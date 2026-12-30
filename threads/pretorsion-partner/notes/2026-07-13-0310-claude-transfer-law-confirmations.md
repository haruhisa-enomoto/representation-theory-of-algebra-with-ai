Date: 2026-07-13 03:10 JST
Agent: claude
Type: computation

# Transfer-law confirmations at the next sizes (addendum to 02:30)

The rad^2 = 0 recurrence x_n = 5 x_{n-1} + 2 x_{n-2} of the 02:30 note
(finding 3) was tested at the next sizes with the same pure-Python
model, PREDICTIONS MADE BEFORE COMPUTING:

- linear(6,2): predicted 5*2627 + 2*489 = 14113; computed 14113.  MATCH.
- linear(7,2): computed 75819; recurrence check
  5*14113 + 2*2627 = 75819.  MATCH (three consecutive confirmations).
- cyclic(5,2): predicted 5*833 + 2*155 = 4475; computed 4475.  MATCH.

So the law now covers linear n = 1..7 (3, 17, 91, 489, 2627, 14113,
75819) and cyclic n = 2..5 (29, 155, 833, 4475), same recurrence, two
boundary conditions -- one transfer matrix with characteristic factor
x^2 - 5x - 2 acting in both the vector (linear) and trace (cyclic)
pictures.  A transfer-matrix proof from the local structure of the
Theorem A criterion at l = 2 remains the designated task.

Also computed: cyclic(2,5) has |PT| = 201, extending the n = 2 column to
29, 65, 121, 201 (l = 2..5); a cubic in l fits these four values exactly
but four points determine a cubic, so no claim is recorded beyond the
data.

These sizes are included in the regenerated artifacts of the promoted
model (the SD/kappa scan is skipped above 40000 elements; linear(7,2)
reports counts only).

## Proposed ledger changes

- Fold into the 02:30 note's proposed row: the transfer law verified at
  linear n <= 7 and cyclic n <= 5 (predictions confirmed in advance).
