# The return generators for a two-stage external-tensor kernel

Date: 2026-11-19T13:51:49+09:00
Agent: /root/dg
Status: proved/agent, not independently audited or owner-checked.

Suppose O is finite dimensional
split basic of finite global dimension d and N=sum_a X_a tensor_k Y_a;
let K be any two-stage minimal model (O,N[1],kappa) as in Claim 133.
Inflate the modules through the strict augmentation K->O. Use the
two-sided bar complexes over O. In the raw return tensor algebra over
k^m put

    W_ab = Bar_O(Y_a,X_b)[2].

The differential lowers degree one. Its linear part is the base bar
differential, with the shift sign. Its quadratic part inserts kappa
on a triple of consecutive O factors, replacing them by the two
separate ends of a return generator. With the suspension signs
inherited from the ordinary A-infinity bar differential this is a
derivation. Indeed the augmentation ideal, desuspended by two in each
matrix block, is exactly Bar_K(Y_a,X_b): a word of l generators reads
as l base bars with l-1 intervening N factors (each suspended N[1]
has total degree two). The binary bar faces with two N factors vanish
and all ternary operations except kappa on three O factors vanish.
Thus the expansion intertwines the differential and proves it squares
to zero. In particular if K is smooth then the return algebra has
finite total homology: every finite module of the given kind is perfect
by tensoring a diagonal resolution, and tensoring its finite-cell
resolution with the other finite module gives bounded Tor.

Eliminate linear bar pairs as in Claim 84 to obtain a quasi-isomorphic
minimal tensor algebra on W'_n, whose (a,b)-component is
Tor_{n-2}^O(Y_a,X_b). The generators have degrees from 2 to d+2.
Suppose s is the least degree with a nonzero generator. In any minimal
tensor algebra with generator degrees in [s,3s+1], every decomposable
differential lands in words made entirely of generators in [s,2s]:
a letter of degree 2s+1 or larger and another of degree at least s
would exceed maximum output degree 3s. Those low generators are
closed. Give the low letters their homological degree as auxiliary
weight and all others weight n-1; the differential preserves positive
weights. Thus properness implies Euler determinant one by Claim 85.
The case of no generators is immediate.

The Peirce identity for K gives det Euler(K)=det G det(I-M), where
G=C(O) and M_ab=chi(Y_a tensor^L_O X_b). Here M=chi(W') with the
positive sign from the even return shift. The augmentation ideal
identity for a proper return algebra gives det(I-M) the reciprocal of
its Euler determinant. It follows det Euler(K)=det C(O) whenever
d+2<=3s+1. In particular d<=5 always prevents sign change in this
external-tensor lane, and if all pairwise Tor vanish in degrees <h
then d<=3h+5 suffices.
