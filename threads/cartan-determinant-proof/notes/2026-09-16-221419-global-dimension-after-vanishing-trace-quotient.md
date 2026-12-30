# Global dimension after a vanishing trace quotient

Date: 2026-09-16T22:14:19+09:00
Agent: /root
Status: proved/agent

## Statement

Retain the hypotheses and notation of
[the trace-quotient criterion](2026-09-16-220232-exact-global-dimension-test-for-trace-quotients.md).
Assume gl.dim A=4, L=Hom_A(H,A) is nonzero, and

    H tensor_A L=0.

Put R=A/Tr_H(A), d=pd_A H, and e=pd_(A^op) L. Thus 1<=d<=2
and 0<=e<=2, where the notation for the left projective dimension
is explicit. The following alternatives hold.

- Always gl.dim R<=6.
- If d=e=2, then gl.dim R=6.
- If d+e<=2, then gl.dim R<=4.
- If d+e=3, then gl.dim R<=5. It is at most four exactly when
  the natural connecting maps

      Ext_A^4(X,Y)
        -> D Tor_e^A(X,L) tensor_k Ext_A^d(H,Y)          (1)

  are surjective for all simple right R-modules X,Y. Otherwise it
  is exactly five.

Here D is k-linear duality. The map (1) is defined by the adjunction
triangle in the proof, so the condition retains an actual map rather
than only a numerical inequality.

For d=e=2 there is a natural top-degree identification

    Ext_R^6(X,Y)
       ~= D Tor_2^A(X,L) tensor_k Ext_A^2(H,Y)           (2)

for all right R-modules X,Y.

In the negative-determinant terminal setup, for the trace bricks in
Claims 60, 61, and 63, the only possibly nonzero target in (1) is at
(X,Y)=(T_a,T_d). If b is the terminal right Betti multiplicity of H
and c the terminal left Betti multiplicity of L, that target has
dimension bc. The source has dimension m=dim Ext_A^4(T_a,T_d).
Surjectivity, not just m>=bc, is the remaining dimension-four condition.

## 1. The auxiliary endomorphism ring

Use Gamma=End_A(A direct_sum H), with idempotents f,e_H for A,H,
respectively. Write S for the added simple at e_H. The preceding
note proves

    Ext_Gamma^n(S,S)=0 for n>0,
    pd_Gamma S<=3,

and restriction identifies Ext_R with Ext_Gamma on R-modules.
There is an exact sequence

    0 -> H tensor_A f Gamma -> e_H Gamma -> S -> 0,

because the tensor obstruction vanishes.

The induced term has the projective resolution obtained from a
resolution of H: Tor_i^A(H,L)=0 for i>0. For any R-module Y,
Hom_Gamma(e_H Gamma,Y)=Y e_H=0. Derived adjunction therefore gives

    RHom_Gamma(S,Y) ~= RHom_A(H,Y)[-1].                 (3)

All complexes below use cohomological shifts, so a module V[i] has
its nonzero cohomology in degree -i.

## 2. The adjunction cone

For a right R-module X, form the counit triangle

    X tensor_A^L f Gamma -> X -> C_X -> .              (4)

Applying (-)f makes the first map a quasi-isomorphism. The cone
has cohomology supported only at e_H. Explicitly,

    H^(-i-1)(C_X) ~= Tor_i^A(X,L) tensor_k S   (i>=0).  (5)

For i=0 this is the kernel of ordinary induction onto X; for i>0
it follows from the higher homology of induction. There is no other
cohomology. Since pd L=e, (5) vanishes for i>e.

Every bounded complex whose cohomology is a sum of copies of S splits
into its cohomology objects: all positive self-Ext of S vanish.
Hence C_X has a (not generally canonical) decomposition

    C_X ~= direct_sum_(i=0)^e
                 Tor_i^A(X,L) tensor_k S[i+1].          (6)

Applying RHom_Gamma(-,Y), using (3), gives

    Ext_Gamma^n(C_X,Y)
       ~= direct_sum_(i=0)^e
          D Tor_i^A(X,L) tensor_k Ext_A^(n-i-2)(H,Y).   (7)

The identifications at the highest potentially nonzero degree
n=d+e+2 involve only i=e and are independent of the choice of
splitting in (6).

The long exact sequence of (4) now contains

    Ext_A^(n-1)(X,Y) -> Ext_Gamma^n(C_X,Y)
       -> Ext_R^n(X,Y) -> Ext_A^n(X,Y).                 (8)

For n>=6 both exterior groups vanish, since gl.dim A=4.
Equation (7) also vanishes for n>d+e+2<=6. This proves the
upper bound six and identification (2).

If d=e=2, choose a simple X detecting the last term of a minimal
left resolution of L, and a simple Y detecting the last term of
a minimal right resolution of H. The two factors in (2) are
nonzero. All A-simples remain R-simples because the trace ideal
lies in rad A. Thus Ext_R^6(X,Y)!=0 and gl.dim R=6.

For d+e<=2, the middle term of (8) also vanishes at n=5,
giving gl.dim R<=4. For d+e=3, at n=5 only i=e survives
in (7). Equation (8) identifies Ext_R^5(X,Y) with the cokernel
of (1). The simple-module test proves the stated alternatives.

## 3. Terminal support reduces the connecting map to one corner

In the negative rank-two setup, every last nonzero term of a
minimal right projective resolution is a sum of the shorter P_d.
Thus Ext_A^d(H,T_j) is zero for j!=d and has dimension b at j=d.

On the left the shorter projective is Ae_a. Therefore the last
left projective term resolving L is (Ae_a)^c. Tensoring its
minimal resolution with a right simple gives

    Tor_e^A(T_i,L)=0 for i!=a,
    dim Tor_e^A(T_a,L)=c.

When d+e=3, both d,e are positive, so these terminal arguments
apply. This proves the single-corner description of (1).
For d=e=2 it similarly identifies the unique degree-six Ext
corner of R as (T_a,T_d), of dimension bc.

This is consistent with, not a violation of, the rank-two
terminal-support theorem at global dimension six.

## 4. The negative branch excludes the automatic low-dimensional case

Let H be a trace brick in the negative branch, embedded in P_d and
with top T_a^t for t>0. This includes the cyclic and full second-socle
constructions, as well as the minimal modules constructed in
[the existence note](2026-09-16-222152-minimal-submodules-produce-elementary-traces.md).
Both H and L are nonprojective. For L, dualize a projective cover
P_a^t->H. All maps H->A land in rad A, so this embeds L into
rad(Ae_a)^t. The left projective Ae_a is the shorter one. Every
nonzero projective left module has Loewy length at least that of Ae_a,
whereas rad(Ae_a)^t has smaller Loewy length. Hence L is nonprojective.

There is a stronger implication:

    pd H=1 implies pd L=2.                             (9)

To prove it, the minimal resolution of H has the form

    0 -> P_d^b -> P_a^t -> H -> 0,       b>0.

Write the right dimension vector of H as h=(h_a,h_d), and write
C_A=[[A,B],[C,D]] as in the preceding notes. Comparing dimensions gives

    h_a=tA-bC>0,       h_d=tB-bD.

Write the left dimension vector of L as ell=(ell_a,ell_d).
Here ell_d>0 because H embeds in P_d. Projective dimension one
forces the tensor obstruction to vanish by Claim 62, so

    0=h C_A^(-1) ell=t ell_a-b ell_d.

Thus ell=alpha(b,t), with alpha=ell_d/t>0. Since det C_A=-1,
its left projective-class column is

    C_A^(-1) ell=alpha(h_d,-h_a).                       (10)

If pd L<=1, a minimal left resolution has its last projective
term supported at a. The coefficient of Ae_d in its projective
class must then be a nonnegative projective-cover multiplicity.
Equation (10) makes that coefficient negative. This contradiction,
together with pd L<=2, proves (9).

Consequently the automatic d+e<=2 branch does not occur for these
trace bricks in the negative setup. Even the pd H=1 case
requires the connecting-map test to stay within global dimension four.

## Campaign consequence

The trace quotient does not by itself furnish induction inside the
fixed-global-dimension-four class. In the (d,e)=(2,2) zero-tensor
case it leaves that class necessarily, with global dimension six.
In the remaining zero-tensor cases, (1) is an exact additional
compatibility condition, concentrated in a single terminal Ext corner.

This does not exclude the trace approach: it identifies the actual
map that must be controlled if it is to preserve the campaign scope.
Neither tensor vanishing, surjectivity of (1), nor existence of a
good ideal has been established in general.

## Canonical implications

- Strengthen Claim 62 with the sharp quotient-dimension alternatives.
- Replace the unspecified concern about preserving global dimension four
  by the exact degree-five connecting map and the forced degree-six case.
- Keep the conjecture open and do not treat a smaller algebra of global
  dimension six as a resolution of the current target.
