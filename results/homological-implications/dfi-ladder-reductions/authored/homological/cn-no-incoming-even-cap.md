# The no-incoming even CN tail has an ordinary cap on its core

Constructing author: `/root/homological_candidates`, 2026-09-27.
This is a new boundary construction. It does not recheck another author's
proof. The add(T) treatment of other initial tail sources is assigned to
`/root/fresh_candidates` and is a separate input.

## Setting

Use the strip and CN arm labels of `cn-incoming-d2.md`. Let h be the
rightmost occupied ordinary column and put d=L-h. Assume

    d is even, d>=2;
    b_h is selected, a_h is unselected;
    every column h+1,...,L is unselected;
    C1 is selected and D1,C2,D2 are unselected.

This is the even W-only case of the incoming criterion, so D2 has no
incoming proper kernel edge. Put E=a_(h+1). The core consists of all
vertices at columns<=h, together with its original opposite boundary.
Translate h to0 for the pulse calculation below.

The claim is equality of proper kernel graphs on the core together with
E, between the original CN graph and the following ordinary cap:

    keep the original core and its selected pattern;
    leave a1=E,b1 unselected;
    select both vertices of column2.

The extra cap vertex b1 has no incoming kernel edges and has sole kernel
E. Thus it can be added or removed without creating a cycle or changing
heights of the other vertices. Selected output multiplicities need not
agree between the cap and the CN tail; only proper kernels are asserted
equal.

## 1. A core entry pulse

Because b0 is selected, the only entry from the core into the tail is an
impulse from a0 to b1. Put a unit b1 at time1. Along the empty tail it
moves right, alternating rows, and reaches X=a_d at time d. The next
levels are

    time d+1: D1+D2;
    time d+2: Y=b_d;
    time d+2+s: b_(d-s),  1<=s<=d-1.

To verify the transition at Y, the two D outputs contribute2 and the
translation of X subtracts1. At the next step the C1 and C2 contributions
from Y cancel the translations of D1 and D2, leaving only the leftward
b-row ray. Each subsequent backward contribution along that ray cancels
its preceding translation, so it remains a single ray.

The ray reaches selected b0 at time2d+2 and contributes a sole unselected
negative at E=a1 at time2d+3. There is no retained return to a0 and no
other unselected negative. In particular E is never positive in this
entry response.

In the ordinary cap, the same entry is b1 at time1, then an absorption at
selected a2 at time2, followed by the sole negative E at time3. Therefore
both boundaries have zero core feedback and give one E kernel term per
entry pulse, differing only in its delay.

Arbitrary nonnegative entry sequences are allowed. Their retained tail
responses superpose: the only unselected negative of a single response is
at E, which is never a positive coordinate of any response. Cancellations
at the selected C1 coordinate affect neither retained coordinates nor
unselected kernel outputs. Thus the recurrence is additive for these
entry responses, including multiplicities.

It follows that every source in the core has the same core retained
ladder in both models and the same proper kernel there, together with
one E term for each entry event.

## 2. The E-source startup cancellation

Now start with E=a1 at time0. At time1 it contributes the same impulse at
core a0 in both models. In the cap its other contribution, at b2, is
absorbed. In the CN tail, b2 remains and starts a right-going ray.

The first core a0 impulse sends a b1 contribution at time2. In the cap
this is canceled by the translation of the initial E. In the CN tail,
the left contribution from b2 supplies one additional b1, so the
retained tail has two right-going leading rays:

- the ray starting at b2 at time1, reaching Y at time d-1;
- the ray starting at b1 at time2, reaching X at time d+1.

All their interior backward contributions cancel preceding translations.
The first ray contributes C2 at time d (and selected C1 output); its next
X contribution cancels the translation of its preceding Y. At time d+2,
the second ray's D2 output is canceled by the translation of that C2,
leaving only D1. At time d+3 its Y output is canceled by the translation
of the second ray's X. The remaining negative at time d+4 is at the
selected vertex C1.

Thus these startup rays leave no unselected kernel and no extra core
feedback. The core sees exactly the same initial impulse as the ordinary
cap E-source. Any later core entry pulses are governed by Section1 in
both models. Superposition with the startup packet is legitimate for
proper outputs: the packet has no unselected negative and its only
positive E is the initial source at time0; later entry responses have
negative E only after their start. Possible sign interactions at C1 are
selected and do not affect the assertion.

Therefore the E-source has exactly the same unselected kernel in the CN
model as in the cap. This completes the claimed proper-graph equality on
core union {E}, with arbitrary opposite-boundary dynamics retained.

## 3. Acyclicity and the dimension interface

The ordinary cap's additional vertex b1 has kernel E: both its immediate
predecessors are selected, and its translation is E. No core or E-source
has b1 in its kernel by the two calculations above. Consequently, if the
original graph is acyclic, the cap graph is acyclic too.

After the separately supplied opposite-boundary reduction puts the cap
in the ordinary-strip setting, the completed strip height theorem gives
height<=3 for core vertices and height<=2 for E (which is a cap kernel
image). The graph-to-DFI interface therefore gives

    pd Hom_R(M,V)<=3 for every core vertex V;
    pd Hom_R(M,E)<=2.

The exact D2 leftward ray, supplied by its constructing author, meets
selected b_h first, so K(D2)={E}. Hence pd Hom_R(M,D2)<=3; it is not
asserted at most2. Other initial tail and fork sources are covered by
the separately assigned add(T) argument, with T=M plus a_h and E.

No statement about the odd W-only branch is proved in this note. No
finite computation is a premise of the pulse construction above.
