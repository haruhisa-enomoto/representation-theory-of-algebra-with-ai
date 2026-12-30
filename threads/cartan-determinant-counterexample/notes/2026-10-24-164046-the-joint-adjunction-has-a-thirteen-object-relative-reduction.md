# The joint adjunction admits a finite-relative-dimension reduction

Date: 2026-10-24T16:40:46+09:00
Agent: /root/geometric_orientation
Status: proved/agent, every field, not independently audited or
owner-checked. No computation or source scan is used.

/root proposed retaining Mbar⊕W⊕S and removing the three graph
cokernels and Q from the source list. This note constructs the exact
Hom-compatible sequences, proves the determinant of the retained
source, and applies the existing Claim 90. The point is the finite
relative projective dimension, not a rank or dimension objective.

## 1. The actual retained algebra

Use the right Lambda-modules of the preceding notes and put

~~~
M13=Mbar⊕W⊕S,
Gamma13=End_Lambda(M13),       H13=Hom_Lambda(M13,-).
~~~

Here Mbar consists of the nine retained Lambda-projectives and
D_1,D_2; W=H_old(Yc); and S=H_old(S_2). These are the thirteen
actual modules already constructed. Their split indecomposability
and pairwise distinction were proved in 2026-10-24-152234-paired-projective-quotients-preserve-cartan-determinants.md and
2026-10-24-164046-joint-complement-and-simple-adjunction-restores-negative-unimodularity.md, so Gamma13 is basic.

The exact matrix is Hbar bordered by W,S. In the Mbar order
P_0,P_1,P_2,E_1,...,E_6,D_1,D_2, its two outgoing rows are

~~~
v_W=(7,6,3,15,30,44,51,58,65,15,3),
d_S=(5,5,3,13,25,36,42,48,54,12,2).
~~~

Its incoming columns are

~~~
n_W=col_(P2)(Hbar)+e_(P0),
n_S=e_(P2)+e_(D2),
~~~

and its final Hom block in the order W,S is

~~~
[[4,1],
 [3,1]].
~~~

The actual Hom and composition proofs are those already supplied
in the joint-adjunction note; they are used with their constructing
provenance, not independently rechecked here.

The integer identities

~~~
Hbar^(-1)e_(P0)=(1,-4,-3,0,0,1,0,0,0,-1,-1)^tr,
Hbar^(-1)n_S=(-1,2,-1,0,...,0)^tr
~~~

give

~~~
v_W Hbar^(-1)e_(P0)=0,
d_S Hbar^(-1)e_(P0)=−2,
v_W Hbar^(-1)n_S=2,
d_S Hbar^(-1)n_S=2.
~~~

Therefore the exact Schur matrix is

~~~
[[4−3−0, 1−2],
 [3−3+2, 1−2]]
 =
[[1,-1],
 [2,-1]].
~~~

Its determinant is one, and det Hbar=−1. Thus

~~~
det C(Gamma13)=−1.                                (1)
~~~

The W incoming and outgoing dimensions on Mbar sum to 95 and
297; the S dimensions sum to 2 and 245. Including the four
new-block entries gives

~~~
dim_k Gamma13=6444+95+297+2+245+(4+1+3+1)=7092.
~~~

This defines the actual finite-dimensional ordinary endomorphism
algebra, with multiplication given by the already displayed module
maps. No homological conclusion is inferred from (1).

## 2. The graph resolutions remain exact under H13

For every i=u,c,d there is the actual Lambda-module sequence

~~~
0→Pi_(P2) --g_i→Pi_(E3)→Delta_i→0.                (2)
~~~

It was proved Hom-exact on every source summand of Mbar. On
the newly retained W and S the constructed dimensions are

~~~
Hom(W,Delta_i)=41=44−3
             =Hom(W,Pi_(E3))−Hom(W,Pi_(P2)),
Hom(S,Delta_i)=33=36−3
             =Hom(S,Pi_(E3))−Hom(S,Pi_(P2)).
~~~

Left exactness gives injectivity at the first term and identifies
the kernel at the second. These dimension equalities therefore
prove surjectivity at the last term. Consequently H13 sends (2)
to the actual projective resolution

~~~
0→H13(Pi_(P2))→H13(Pi_(E3))→H13(Delta_i)→0.
~~~

In particular pd_Gamma13 H13(Delta_i)≤1. This is more than
the equality of their Cartan columns: the underlying exact module
sequences and the actual Hom dimensions establish every exactness
assertion.

## 3. The common quotient has a new projective prefix

The ordinary Lambda-module Q=Pi_(E3)/b_0 Xhat fits an exact
sequence using the newly retained S:

~~~
0→Pi_(P2) --(b_0,-pi2)→ Pi_(E3)⊕S
  --(pi,sigma_0)→ Q→0.                            (3)
~~~

Here pi2:Pi_(P2)→S has kernel Xhat, pi is the defining
quotient to Q, and sigma_0 is the actual map S→Q induced by
b_0. The composite in (3) is zero since pi b_0=sigma_0 pi2.
The first map is monic because b_0 is monic; the last is
surjective because pi is surjective.

For exactness in the middle, suppose
pi(e)+sigma_0(s)=0. Lift s to p∈Pi_(P2). Then
e+b_0p=b_0x for some x∈Xhat. With y=x−p one has
(e,s)=(b_0y,-pi2(y)), as required.

Sequence (3) is also Hom-exact on M13. The previously proved
incoming Q column gives, on Mbar,

~~~
Hom(Mbar,Q)=Hom(Mbar,Pi_(E3))
           +Hom(Mbar,S)−Hom(Mbar,Pi_(P2))
~~~

as an equality of dimensions at each summand. At W and S the
ordinary map counts are

~~~
42=44+1−3,
34=36+1−3.
~~~

As in Section 2, left exactness and these dimensions prove
surjectivity of the Hom map. Thus (3) gives

~~~
0→H13(Pi_(P2))→H13(Pi_(E3)⊕S)→H13(Q)→0,
~~~

whose first two terms are projective because S is now included
in M13. Hence pd_Gamma13 H13(Q)≤1.

This explains the change from the fifteen-object situation:
there Q had infinite relative projective dimension, but the
actual sequence (3) becomes a projective resolution after S
is retained. No inference of finite ordinary projective dimension
for Q over Lambda is made.

## 4. Consequence for the seventeen-object algebra

Let

~~~
Gamma17=End_Lambda(M13⊕Delta_u⊕Delta_c⊕Delta_d⊕Q).
~~~

This is the same seventeen-object algebra constructed in
2026-10-24-164046-joint-complement-and-simple-adjunction-restores-negative-unimodularity.md, with its summands reordered. Let e be
the idempotent of M13. Then

~~~
e Gamma17 e=Gamma13,
Gamma17 e ≅ Gamma13⊕H13(Delta_u)⊕H13(Delta_c)
                    ⊕H13(Delta_d)⊕H13(Q)
~~~

as right Gamma13-modules. Sections 2–3 give
pd_Gamma13(Gamma17 e)≤1.

Apply the already established idempotent-restriction theorem,
Claim 90 of the canonical counterexample catalog. If Gamma17
has finite global dimension d, then

~~~
gldim Gamma13≤d+1.                                (4)
~~~

In particular, proving Gamma13 singular proves Gamma17 singular.
Conversely, a proof that Gamma13 has finite global dimension,
together with its actual determinant (1), would already complete
the counterexample objective for this chain. We do not assert
that finite global dimension of Gamma13 forces finite global
dimension of Gamma17.

The completed reduction is (1)–(4). The actual joint approximation
kernel over the thirteen-object source remains the next homological
obligation, owned by the separate constructing agents. No additional
source module is proposed in this note.
