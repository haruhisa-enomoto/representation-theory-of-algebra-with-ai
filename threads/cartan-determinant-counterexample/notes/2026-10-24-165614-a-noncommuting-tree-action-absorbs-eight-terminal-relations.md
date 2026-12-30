# A local relation extension acting through all eight terminal relations

Date: 2026-10-24T16:56:14+09:00
Agent: /root/geometric_orientation
Status: proved/agent, every field, not independently audited or
owner-checked. No parameter search or computation is used.

/root proposed the binary-tree extension and identified the shorter
Loewy-length bound. This note constructs its coefficient action,
faithfulness, and the exact quotient map of coefficient algebras.
The actual R-leaf maps and the full quotient/nonlifting consequences
are developed by /root/field_reductions in
2026-10-24-165614-tree-leaf-maps-create-a-nonprojective-coefficient-quotient.md. The strict minimal source
is 2026-10-24-165614-noncommutative-endomorphisms-and-a-strict-minimal-projective-cover.md.

## 1. The terminal relation space

Fix the genuinely noncommutative augmented algebra

~~~
T=k<x,y>/(all words of length three),
I=rad T,       dim T=7.
~~~

Use R=R_T and its strict minimal cover rho:U→X from the preceding
note, with U=(I⊗P_0)⊕P_1 and K=ker rho. The subspace of
directed terminal vectors is the T–R submodule

~~~
D=(I⊗span{ac,ad})⊕span{c,d}⊂U.
~~~

It is annihilated by rad R and is supported at vertex 2. Its
left T-module structure identifies it with T^2 by

~~~
(r,s) ↦ (delta(r)⊗ac+delta(s)⊗ad,
          epsilon(r)c+epsilon(s)d).
~~~

Under this identification rho|D is the actual left T-linear map

~~~
T^2→I,       (r,s)↦r x+s y.                       (1)
~~~

Distinct terminal letters of free words make the image contributions
independent. Thus

~~~
L=K∩D=ker(1)=(I^2)^2,
dim_k L=8,       I L=0.                            (2)
~~~

A canonical R-simple basis is

~~~
ell_(w,c)=(w⊗ac,0),
ell_(w,d)=(w⊗ad,0),
w∈{xx,xy,yx,yy}.                                 (3)
~~~

These are exactly the eight directed terminal relations. No
identification with the whole R-socle of K is intended.

## 2. Seven projective buffers and two exact operators

Let

~~~
S=k<s,t>/(all words of length four),
J=rad S,       dim S=15,
pi:S→T,        s↦x, t↦y.
~~~

Then ker pi=J^3, with its eight cubic word basis. Define the
right R-projective module

~~~
U'=U⊕⊕_(|w|≤2) P_(2,w),                          (4)
~~~

where the seven buffers are indexed by binary words in s,t,
including the empty word. Denote their generators by q_w.

On the old U, let s and t act by the previously constructed
strict x and y operators. On the buffers they prepend a letter:

~~~
s q_w=q_(s w),       t q_w=q_(t w)       if |w|<2.
~~~

At length two, use the following leaf maps. For letters u,v
in {s,t}, write bar u,bar v for x or y, and set

~~~
(uvs) q_empty =ell_(bar u bar v,c),
(uvt) q_empty =ell_(bar u bar v,d).                (5)
~~~

Equivalently, the generator a sends q_w for |w|=2 by the
R-map P_2→L corresponding to the cubic word aw in (5).
Each leaf map kills rad P_2 and is extended R-linearly.
This fixes the order convention: st q_empty means applying t
first and then s, and equals q_st before the leaf level.

All generator operators are R-linear. Any word of length four
annihilates U': on old U a word of length three already vanishes;
starting at the root buffer, three letters reach L and the next
letter kills it by (2); starting deeper reaches L earlier.
Therefore these operators define a strict left S–right R action.

It is faithful. If an element of S acts as zero, its image in
T acts as zero on the quotient X and is therefore zero by
End_R(X)=T. It is consequently a cubic element. Acting on
q_empty then gives its coefficients in the independent basis (3),
so that cubic element is also zero.

In particular the constructed coefficient algebra is the stated
S, rather than an unspecified quotient of a free algebra.

## 3. The strict source and its coefficient-kernel image

Define

~~~
rho':U'→X,       rho'=(rho,0).
~~~

This is S-linear with X regarded as an S-module through pi.
The buffer images either stay in buffers or land in L⊂K, so
their rho' images are zero. Thus

~~~
0→K'→U'→X→0
~~~

is exact in S–R bimodules, and as right R-modules
K'=K⊕P_2^7.

The old T-linear section sigma:X→U from the strict-cover note
remains S-linear after inclusion U⊂U'. Hence this sequence
still splits as left S-modules. In particular tensoring it by
any right S-module remains exact. No loss of tensor injectivity
is claimed or required by this construction.

Instead the coefficient-kernel action has changed:

~~~
J^3 U'=L,       J^3 K'=L.                         (6)
~~~

Cubic words kill U and every buffer of positive depth. On
q_empty they have exactly the eight independent images (3).
This proves (6), and gives the actual right R-module quotient

~~~
T⊗_S U'=U'/J^3 U'
        ≅(U/L)⊕P_2^7.                            (7)
~~~

The field agent's leaf-map note proves that U/L is R-nonprojective
and that no map from (7) to the old U lifts its quotient map to X.
The relevant source properties are concrete: L is a nonzero sum
of S_2 submodules in the minimal R-projective cover U, and
Hom_R(U,S_2)=0. Thus this is a change in R-projectivity of a
coefficient quotient, despite the retained left-S splitting.

For numerical checks on the actual source, R has dimension 74,
P_2 has dimension 21, U has dimension 193, and X has dimension
20. Consequently U' has dimension 340, K' dimension 320, and
the quotient (7) dimension 332. These are exact dimensions of
the specified construction, not bounds used in a search.

## 4. The coefficient extension cannot split

The algebra quotient pi:S→T has no algebra section. Any
prospective lift of x is s+c with c∈J^3. In S its cube is
s^3: every term involving c has length at least five and is
zero. But s^3 is a nonzero cubic basis element, whereas x^3=0
in T. This contradiction is characteristic-independent.

More directly for the Hom-lifting issue, the identity right
T-map T→T cannot be lifted to a right S-map T→S followed by
pi. Such a map would send 1 to 1+c, c∈J^3. Since T is
annihilated by J^3, its image must annihilate J^3 on the right.
But (1+c)J^3=J^3≠0. Thus

~~~
Hom_S(T,S)→Hom_S(T,T)
~~~

does not contain the identity in its image. The coefficient
algebra is local and carries no idempotent-supported copy of
the old T that would supply this lift.

## 5. Exact scope

The completed construction is one explicit local coefficient
extension, with a faithful action on a right R-projective source,
and with all eight directed terminal kernel relations in its
coefficient-kernel image. It does not merely add redundant
projective summands with the old action.

The premise it removes is the ability to lift coefficient maps
to the old coefficient regular module while retaining an
R-projective quotient source. The source remains left-S-split;
splitting alone was not the relevant obstruction.

No finite-global-dimension or termination claim is made. The
actual relative evaluation Hom spaces and subsequent kernels for
this new source are separate constructing tasks.
