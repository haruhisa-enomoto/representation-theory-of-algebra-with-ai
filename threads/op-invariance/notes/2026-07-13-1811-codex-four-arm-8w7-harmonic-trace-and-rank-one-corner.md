Date: 2026-07-13 18:11 JST
Agent: codex
Type: proof

# Four-arm scalar: confluent (8W_7), harmonic trace, and an exact rank-one ORT corner

## 0. Outcome and scope

For the four-arm double fork and the notation of
`2026-07-13-1743-codex-four-arm-double-fork-very-well-poised-conjecture.md`,
write (S=a+b+c+d) and

\[
 F_x(k)=\frac{[x+1]![x+4]!}{[x+1-k]![x+4+k]!},\qquad
 d_k(q)=\frac{[2k+3]}{[3]}{k+2\brack2}_q.                 \tag{0.1}
\]

This note proves four statements about the proposed normalized scalar:

1. its displayed summand is exactly the termwise (f\to\infty) limit of
   a terminating very-well-poised ({}_8W_7);
2. (d_k(q)) is the shifted principal (q)-character of degree-(k)
   harmonics in five variables, and the entire central weight is a
   (B_2) quantum dimension times an antipodal/Casimir heat weight;
3. at (q=1), the proposed scalar is exactly a trace of four normalized
   Funk--Hecke operators on (S^4);
4. on the actual ORT side, the all-equioriented corner (K_{00}) has an
   explicit rank-one factorization in the established independent
   beta-coordinates.  This reduces the four-cycle contraction to a
   cap--(K_{11})--cap pairing.

These statements still do **not** identify the ORT contraction with the
harmonic trace.  Formula (0.2) below remains conjectural as a formula for
the ORT profile:

\[
 \frac{R_Q(A_{a,b,c,d};q)}{P(a,b,c,d)}
 \stackrel{?}{=}
 \sum_{k\ge0}(-1)^kq^{(5k^2+11k)/2}d_k(q)
                    \prod_{x\in\{a,b,c,d\}}F_x(k).       \tag{0.2}
\]

In particular, none of the trace language below is a claim of a literal
eigenspace decomposition of a finite ORT corner.

## 1. Exact confluent very-well-poised form

Use ((z;q)_k=\prod_{i=0}^{k-1}(1-zq^i)).  Two elementary identities are

\[
 d_k(q)=\frac{1-q^{2k+3}}{1-q^3}\frac{(q^3;q)_k}{(q;q)_k},              \tag{1.1}
\]

and

\[
 F_x(k)=(-1)^kq^{k(x+1)-\binom{k}{2}}
              \frac{(q^{-x-1};q)_k}{(q^{x+5};q)_k}.                    \tag{1.2}
\]

For (1.2), pull (-q^{-x-1+i}) out of every factor of
((q^{-x-1};q)_k).  Multiplying (1.2) over four arms and combining the
monomial with (q^{(5k^2+11k)/2}) gives

\[
\begin{split}
 &(-1)^kq^{\binom{k}{2}}(q^{S+12})^k
 \frac{1-q^{2k+3}}{1-q^3}\\
 &\qquad\times
 \frac{(q^3,q^{-a-1},q^{-b-1},q^{-c-1},q^{-d-1};q)_k}
 {(q,q^{a+5},q^{b+5},q^{c+5},q^{d+5};q)_k}.             \tag{1.3}
\end{split}
\]

Rosengren's standard definition is

\[
{}_8W_7(A;b_1,\ldots,b_5;q,z)
=\sum_{k\ge0}\frac{1-Aq^{2k}}{1-A}
 \frac{(A,b_1,\ldots,b_5;q)_k}
 {(q,Aq/b_1,\ldots,Aq/b_5;q)_k}z^k.                    \tag{1.4}
\]

Set (A=q^3), take the first four (b)'s to be
(q^{-a-1},q^{-b-1},q^{-c-1},q^{-d-1}), and put
(z=q^{S+12}/f).  Termwise,

\[
 \frac{(f;q)_k}{(q^4/f;q)_k}\left(\frac{q^{S+12}}f\right)^k
 \longrightarrow (-1)^kq^{\binom{k}{2}}q^{(S+12)k}.    \tag{1.5}
\]

Consequently the right side of (0.2) is precisely

\[
 \boxed{\displaystyle
 \lim_{f\to\infty}{}_8W_7\!\left(
 q^3;q^{-a-1},q^{-b-1},q^{-c-1},q^{-d-1},f;
 q,\frac{q^{S+12}}f\right).}                            \tag{1.6}
\]

The limit is harmless termwise because an arm parameter (q^{-x-1})
kills all terms with (k>x+1).  This is a confluent degeneration of a
very-well-poised series.  It is not generically Jackson's terminating
balanced summation: the additional specialization (z=q) is absent.
Rosengren's TeX gives the definitions and termination convention in
`references/items/arxiv/math-0312310v1/source/elsj.tex`, lines 289--324.

## 2. The coefficient is the five-variable harmonic character

There is an exact polynomial identity

\[
 \boxed{\displaystyle
 d_k(q)={k+4\brack4}_q-q^4{k+2\brack4}_q
       =\frac{[k+1][k+2][2k+3]}{[2][3]}.}                \tag{2.1}
\]

After factoring ([k+1][k+2]/([2][3][4])), the first equality reduces to

\[
 [k+4][k+3]-q^4[k][k-1]=[4][2k+3],                     \tag{2.2}
\]

which follows directly from ([n]=(1-q^n)/(1-q)).  The first Gaussian in
(2.1) is the principal character of (operatorname{Sym}^k) on five
weights (1,q,q^2,q^3,q^4).  The invariant quadratic trace has weight
(q^4), so quotienting by its multiples gives exactly the difference in
(2.1).  At (q=1),

\[
 d_k(1)={k+4\choose4}-{k+2\choose4}
       =\frac{(k+1)(k+2)(2k+3)}6
       =\dim\mathcal H_k(S^4).                           \tag{2.3}
\]

There is also a useful quantum-group normalization.  Let (t=q^{1/2})
and let (langle n\rangle_t=(t^n-t^{-n})/(t-t^{-1})).  Since
([n]_q=q^{(n-1)/2}\langle n\rangle_t), the (B_2=C_2) Weyl character
formula gives

\[
 d_k(q)=q^{2k}\operatorname{qdim}_t V_{k\omega_1}.       \tag{2.4}
\]

For the standard (B_2) inner product,
((k\omega_1,k\omega_1+2\rho)=k(k+3)).  Hence the full central factor
in (0.2) becomes

\[
 \boxed{\displaystyle
 (-1)^kq^{(5k^2+11k)/2}d_k(q)
 =(-1)^kq^{\frac52k(k+3)}
      \operatorname{qdim}_t V_{k\omega_1}.}             \tag{2.5}
\]

Thus (0.2), as a scalar expression, is a categorical trace with three
central operations: antipodal parity ((-1)^k), quantum trace giving
(operatorname{qdim}_t), and the Casimir heat multiplier

\[
 H_q|_{V_{k\omega_1}}=q^{\frac52k(k+3)}.                 \tag{2.6}
\]

For (0<q<1), this is (e^{-\tau\Delta_{S^4}}) at
(	au=-\tfrac52\log q>0).  Under the common ribbon convention in which
the ribbon element acts by
(t^{-(\lambda,\lambda+2\rho)}), (2.6) is the fifth inverse ribbon power;
under the inverse convention it is the fifth ribbon power.

This last sentence is an exact repackaging, not a literature derivation of
the exponent five.  In particular, Coulembier's quantum Euclidean-space
paper uses a PBW deformation, explicitly retaining classical homogeneous
dimensions, and does not insert a categorical quantum trace or a fifth
ribbon power.  Those two ingredients must be supplied separately.

## 3. A proved classical (S^4) trace formula for the candidate scalar

Let (d\mu) be normalized rotation-invariant measure on (S^4).  For an
integer (N\ge0), define

\[
 (B_Nf)(u)=c_N\int_{S^4}(1+\langle u,v\rangle)^Nf(v)\,d\mu(v),
 \qquad B_N1=1.                                         \tag{3.1}
\]

### Lemma

On the degree-(k) spherical harmonics,

\[
 B_N|_{\mathcal H_k(S^4)}=
 \begin{cases}
 \dfrac{N!(N+3)!}{(N-k)!(N+k+3)!}\,\mathrm{id},&k\le N,\\[6pt]
 0,&k>N.
 \end{cases}                                            \tag{3.2}
\]

### Proof

Funk--Hecke reduces the eigenvalue, before the normalization (B_N1=1),
to

\[
 \frac1{C_k^{3/2}(1)}
 \int_{-1}^{1}(1+s)^NC_k^{3/2}(s)(1-s^2)\,ds.           \tag{3.3}
\]

Use (C_k^{3/2}(s)=\frac{k+2}{2}P_k^{(1,1)}(s)) and the
Jacobi Rodrigues formula.  Integrating by parts (k) times gives, for
(k\le N),

\[
\begin{split}
 I_{N,k}
 &:=\int_{-1}^{1}(1+s)^NC_k^{3/2}(s)(1-s^2)\,ds\\
 &=2^{N+2}(k+1)(k+2)
   \frac{N!(N+1)!}{(N-k)!(N+k+3)!}.                     \tag{3.4}
\end{split}
\]

The same integration by parts gives zero for (k>N).  Finally
(C_k^{3/2}(1)=(k+1)(k+2)/2), and division by the (k=0) value yields
(3.2).  This proves the lemma.

Taking (N=x+1), the scalar in (3.2) is exactly (F_x(k)|_{q=1}).  Let
(Jf(u)=f(-u)), so (J|_{\mathcal H_k}=(-1)^k).  Because all (B_N)
are simultaneously scalar on harmonics and vanish above degree (N),
the trace is finite and

\[
 \boxed{\displaystyle
 \operatorname{Tr}\!left(JB_{a+1}B_{b+1}B_{c+1}B_{d+1}\right)
 =\sum_{k\ge0}(-1)^kd_k(1)\prod_xF_x(k)|_{q=1}.}         \tag{3.5}
\]

Thus the specialization at (q=1) of the **candidate normalized scalar**
has a rigorous (S^4) transform realization.  Equation (3.5) does not say
that the ORT square is this trace.

## 4. Quantum-sphere literature audit: what it gives and what it does not

Two local full-text sources support the harmonic architecture.

* Coulembier, *The Fourier Transform on Quantum Euclidean Space*,
  arXiv:1105.0585v2, states the PBW dimension property at TeX lines
  330--336, defines quantum harmonics at 393--415, and gives the
  multiplicity-free (U_q(\mathfrak{so}_m)\times U_q(\mathfrak{sl}_2))
  Fischer/Howe decomposition at 439--456.  Its quantum Funk--Hecke theorem
  and explicit monomial eigenvalues are at lines 1110--1151, and its
  reproducing kernels at 1176--1235.
* Sugitani, *Harmonic analysis on quantum spheres associated with
  representations of (U_q(so_N)) and q-Jacobi polynomials*, Compositio
  Math. 99 (1995), 249--281, has been OCRed to
  `references/derived/text/noumi-yamada-mimachi-quantum-spheres.ocr.txt`.
  The OCR text gives harmonic decomposition and irreducibility at lines
  753--820, the multiplicity-free quantum-sphere decomposition at
  899--931, Rogers continuous q-ultraspherical zonal functions at
  1182--1244, and the invariant functional at 1245 onward.

These are genuine proof models for a (q)-Funk--Hecke realization of the
arm factors.  Neither source identifies the ORT boundary kernels, and
neither source supplies the categorical quantum trace plus the fifth
ribbon power in (2.5).  Therefore they do not prove (0.2).

## 5. An exact ORT-side lemma: the all-(R) corner is rank one

This is a direct structural step on the missing bridge.  Consider an
equioriented path with vertices (1,\ldots,n).  Split it into the initial
path (L=(1,\ldots,m)) and terminal path
(C=(m-1,m,\ldots,n)), with a two-vertex overlap.  Let (K_{00}(R,C;q))
be the graded ORT overlap kernel: sum (q^{|T-(R\cup C)|}) over full
quotient-closed states (T) restricting to boundary states (R,C).

In the established equioriented beta-coordinates, a full state is encoded
by independent integers

\[
 \beta_i\in\{i-1,i,\ldots,n\},\qquad
 M[i,j]\in T\Longleftrightarrow j\le\beta_i.             \tag{5.1}
\]

For an initial boundary state (R), write (eta_i^R) for its beta
coordinates and put

\[
 h(R)=\#\{,i\le m-2:\beta_i^R=m,\}.                   \tag{5.2}
\]

### Lemma

If (R) and (C) have different restrictions to the common two-vertex
path, then (K_{00}(R,C;q)=0).  If they agree, then

\[
 \boxed{\displaystyle
 K_{00}(R,C;q)=[n-m+1]_q^{,h(R)}.}                      \tag{5.3}
\]

In particular, for each fixed common state, (K_{00}) has rank one over
(\mathbf Q(q)).

### Proof

The terminal boundary fixes all full coordinates (eta_i) for
(i\ge m-1).  For (i\le m-2), restriction to (L) sends
(eta_i) to (min(\beta_i,m)).  Therefore:

* if (eta_i^R<m), the full coordinate is forced to equal
  (eta_i^R);
* if (eta_i^R=m), the full coordinate can independently be any of
  (m,m+1,\ldots,n).

For the latter choice (eta_i=m+r), exactly (r) intervals beginning
at (i) cross beyond (L) and belong to neither boundary state.  Its
graded contribution is therefore

\[
 \sum_{r=0}^{n-m}q^r=[n-m+1]_q.                         \tag{5.4}
\]

Independence of the beta-coordinates multiplies (5.4) over the (h(R))
saturated rows.  Equality on the common path is precisely the compatibility
condition for the two coordinates (i=m-1,m).  This proves (5.3).

For the four-arm corner joining the (a)-row to the (d)-column,
(n-m+1=d+2), so (5.3) reads

\[
 K_{00}(R,C;q)=[d+2]_q^{h(R)}.                           \tag{5.5}
\]

## 6. The reduced bridge problem after the rank-one collapse

Fix a common (A_2) state (gamma), and let
(w_\gamma(X)=q^{|X-\gamma|}).  Denote the other three corner kernels by
(K_{01},K_{10},K_{11}), with (K_{11}) the adjacent source--sink
corner.  Define the two cap vectors

\[
 A_\gamma(C_1)=\sum_{R_0}w_\gamma(R_0)
                  [d+2]_q^{h(R_0)}K_{01}(R_0,C_1),       \tag{6.1}
\]

\[
 B_\gamma(R_1)=\sum_{C_0}w_\gamma(C_0)K_{10}(R_1,C_0). \tag{6.2}
\]

Substitution of (5.3) in the exact four-cycle contraction gives

\[
 R_Q(A;q)=\sum_\gamma q^{|\gamma|}
 \sum_{R_1,C_1}w_\gamma(R_1)w_\gamma(C_1)
 A_\gamma(C_1)K_{11}(R_1,C_1)B_\gamma(R_1).             \tag{6.3}
\]

Thus the remaining ORT-to-harmonic theorem is no longer a simultaneous
diagonalization of four arbitrary corners.  It is a finite weighted
cap--mixed-kernel--cap identity.  A successful q-Hahn/q-ultraspherical
transform must prove that the sum of the six pairings (6.3), after division
by (P(a,b,c,d)), equals the twisted quantum trace described by (2.5).

There is also a hard dimensional warning against a more naive statement.
At equal arm length (2), one actual (K_{01}) corner has rank (10),
while
(sum_{k=0}^3d_k(1)=1+5+14+30=50).  Hence the (S^4) harmonic
multiplicities cannot be literal multiplicities in a finite corner
eigendecomposition.  The bridge, if true, must be an aggregate beta
integral, a virtual/categorical trace, or a nonfaithful transform of the
scalar pairing (6.3).

The most precise next lemma is therefore:

> Evaluate the six cap pairings (6.3), or transform them by an explicit
> q-Hahn/q-ultraspherical kernel, so that their aggregate has one-arm
> multipliers (F_x(k)) and central trace weight (2.5).

Without that lemma, (1.6), (2.5), and (3.5) describe the conjectured scalar
beautifully but do not prove four-arm OP.

## Proposed ledger changes

- None without owner instruction.
- The exact identities (1.6), (2.1), (2.5), (3.5), and the ORT rank-one
  corner lemma (5.3) are proved here.  The ORT-to-harmonic identification
  (6.3) (Rightarrow) (0.2) remains open.
- Any future citation to Coulembier or Sugitani must preserve the scope
  caveat: they provide quantum harmonic/Funk--Hecke machinery, not the ORT
  dictionary, categorical q-trace, or fifth ribbon power.
