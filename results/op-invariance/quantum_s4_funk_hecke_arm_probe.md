# Quantum-S4 Funk--Hecke arm probe

Date: 2026-07-13

Command: `bash tools/uv-run python experiments/op-invariance/quantum_s4_funk_hecke_arm_probe.py`

Using Coulembier's quantum Funk--Hecke multiplier in dimension five, the
kernel

```text
K_M=sum_l Gaussian(M,l)_q q^(l(l-1)/2) z_M^l <X|Y>^(l), z_M=(q^2-q+1)q^(-M-2)
```

has normalized degree-`k` multiplier

```text
lambda_(M,k)/lambda_(M,0)=Gaussian(M,k)_q/Gaussian(M+k+3,k)_q.
```

With `M=x+1`, this is the four-arm factor `F_x(k)`.  The classical limit
of the kernel is `(1+<X,Y>)^M`.

Verified scope: exact rational arithmetic for q in {1/2,2/3,3/2,2}, 0<=M<=9, and every 0<=k<=M.

This checks the arm-level harmonic dictionary only.  It does not identify
the normalized ORT four-cycle with the corresponding twisted quantum-sphere
trace.
