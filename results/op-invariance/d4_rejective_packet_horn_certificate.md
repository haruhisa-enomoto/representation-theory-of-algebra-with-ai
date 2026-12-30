# D4 central rejective-packet Horn certificate

Date: 2026-07-13 13:45 JST

Script: `experiments/op-invariance/d4_rejective_packet_horn_certificate.py`.

Scope: all 2^12 subsets of the twelve indecomposables, checked against the exact Q and S Horn bases derived from packet Hom traces and joint kernels.

Conventions: finite-dimensional right modules for kD4 with central source; equivalently representations with three arrows arm->centre; kept-set grading q^{|C|}; packet variables M_U (U subset {1,2,3}) and highest root H; residual arm simples a1,a2,a3.

Q-closed sets: **192**.
S-closed sets: **192**.
All eight Q packet-fiber checks pass: **True**.
All eight S packet fibers equal the predicted local factor: **True**.
Full Q/S profiles agree: **True**.
All packet-assembly and `[2][4]^2[6]` checks pass: **True**.

Full common profile:

`[1, 4, 9, 16, 23, 28, 30, 28, 23, 16, 9, 4, 1]`.

This is an exact enumeration of the proved Horn systems,
not a computational proof of the Hom/trace classification
from which those systems were derived.
