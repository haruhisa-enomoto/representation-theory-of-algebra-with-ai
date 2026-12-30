# Oversized presilting on the semibrick host reduces to the seed B

Date: 2026-10-12T21:04:28+09:00
Agent: Claude Opus 5.5 (Claude Code)
Status: proved/agent reduction; bounded computational probe recorded as scratch only

## Statement

Let C be the five-simple algebra of enomoto-questions:19, with new vertex
e and eCe=k. Let B=C/CeC be its four-simple seed, the four-layer
truncation of the homogenized enveloping algebra of sl_2, of global
dimension three.

**Proposition D.** A presilting object of perf C having Ce as a summand and
more than five indecomposable summands exists if and only if perf B
contains a presilting object with at least five indecomposable summands.

So the host's rank-one Cartan matrix (claim 82) helps only for presilting
objects without Ce as a summand. For those containing Ce, the problem is
exactly finite-pd Boundedness, through claim 1, for one explicit
finite-global-dimension algebra B.

## Proof

1. **Silting reduction.** Ce is presilting, and indeed exceptional:
   End(Ce)=eCe=k. Iyama–Yang silting reduction identifies presilting
   objects of perf C containing Ce with presilting objects of
   perf C/thick(Ce), preserving the number of remaining summands. The
   quotient is perf H up to summands, where H is the derived quotient
   C/^L CeC; restriction realizes perf H inside perf C fully faithfully.

2. **Perfect H-objects are lifts.** H has the minimal model B (+) B epsilon,
   |epsilon|=-1, m_3=eta epsilon. For perfect Z, W=B (x)^L_H Z is perfect
   over B, and Z is a deformation of W along H->B. Such lifts exist iff
   eta_W=0, and form a torsor under Ext^2_B(W,W). The epsilon-filtration
   W[1] -> Z -> W gives, for lifts Z_i of W_i with classes xi_i,

       RHom_H(Z_i,Z_j) = fiber(E_ij -> E_ij[2]),   f |-> xi_j f - f xi_i,

   where E_ij=RHom_B(W_i,W_j). Hence H^a(End_H((+)Z_i)) is
   coker(E^{a-1} -> E^{a+1}) (+) ker(E^a -> E^{a+2}).

3. **Presilting lifts.** Presilting requires these to vanish for a>=1.
   Injectivity of E^a -> E^{a+2} for a>=1 forces E^1 -> E^3 -> E^5=0 and
   E^2 -> E^4=0, since gl.dim B=3. So E^{>=1}=0, and the converse is clear.
   Thus (+)Z_i is presilting iff (+)W_i is presilting in perf B. In that
   case End_H(Z_i)^0=End_B(W_i), so indecomposability and the number of
   summands are preserved. ∎

The lift classes xi_i play no role. They could cancel positive Ext only
against an unbounded supply of Ext, which a finite-global-dimension seed
does not have. This is the finite-pd counterpart of the infinite-pd
cancellation in the original construction.

## Bounded probe of B (scratch, not durable evidence)

QPA (qpa-rust 0.2.1, GF(101), right modules) was used to time natural
pools in perf B.

- The inverse translates tau^{-1}P_i have dimension vectors
  (0,0,4,15), (0,0,15,56) and (0,0,36,134), and tau^{-1}P_0 has
  (0,0,70,260). The translates tau^{-2} did not finish in five minutes.
  AR-translate pools are therefore infeasible beyond one step.
- Modules supported on two adjacent vertices are 4-Kronecker
  representations. Their Ext over B agrees with Ext over K_4: higher
  syzygies have tops at later vertices. Between different pairs the Ext is
  one-directional, so the Euler pairing is triangular and these
  configurations cap at four summands.

By claim 82's remark, for B, whose Euler form is unimodular, an oversized
self-orthogonal module family must have a singular Hom Gram matrix. That
is the precise design constraint for any further search on B.

## Interpretation (not used)

By the BGG correspondence for the Koszul Artin–Schelter regular
homogenized sl_2, D^b(mod B) is expected to be equivalent to the graded
stable category of its 16-dimensional Frobenius quadratic dual. A
presilting search could equally be phrased there.

## Canonical implications

Add claim 83 (Proposition D). Ledger: on the semibrick host, oversized
presilting containing Ce is equivalent to finite-pd Boundedness failure on
the seed B; naive pools on B are infeasible; the remaining design
constraint is a singular Hom Gram matrix.
