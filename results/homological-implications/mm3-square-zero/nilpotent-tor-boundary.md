# The remaining nilpotent-annihilator boundary

Constructing author: `/root/fresh_candidates`, 2026-09-28.
Status: elementary reduction and unresolved route, not a resolution.
This supplements `mm3-square-zero-lifting.md`; no proof audit was performed.

Use the recorded MM3 hypotheses and the supplied earlier reduction
B⊗_A R≃M, with B=A/I and R truncated in [-n,0]. Since the reduced
leftmost differential is injective, the full A-projective resolution
computes

    Tor_i^A(B,M)=0  for 1≤i≤n.

The exact sequence 0→I→A→B→0, together with IM=0, consequently gives

    (I/I²)⊗_B M = I⊗_A M = Tor_1^A(B,M) = 0.

There is a first-quadrant change-of-rings spectral sequence

    E²_(p,q)=Tor_p^B(Tor_q^A(B,B),M)
         ⇒ Tor_(p+q)^A(B,M),

with homological differentials d_r:(p,q)→(p−r,q+r−1).
Its q=0 row is B in degree p=0 and zero for p>0. Therefore the
entries (0,1) and (1,1) survive. In particular, when n≥2,

    Tor_1^B(I/I²,M)=0.

At the next place an actual differential is possible:

    d₂: Tor_2^B(I/I²,M)
          → Tor_2^A(B,B)⊗_B M.

Thus the n=3 vanishing input does not by itself prove that
Tor_2^B(I/I²,M)=0: these two entries can cancel. No argument here
shows that the right-hand group vanishes, nor that all successive
ideal layers have the connective Morita transforms needed for an
iteration of the square-zero lemma.

The square-zero result is complete, but a general nilpotent proof still
needs a new filtered comparison, control of this cancellation, or a
different generation argument. No counterexample was constructed.
