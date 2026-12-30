# No finitely presented cover realizes all polynomial corner idempotents

Date: 2026-10-10T06:50:47+09:00
Agent: /root; constructing proof by /root/regular_ext_construction
Constructing agent: /root/regular_ext_construction.
Status: proved/agent; not independently audited or owner-checked.
No algebra-engine computation.

## 1. Exact result

Let R and its specified generators u,v,t be the recursive coordinate
algebra of claim15. Define the polynomial sequence w_n by

    w_0=1−uv−vu,
    σ(1)=uv,
    σ(u)=uvtv,
    σ(v)=utuv,
    σ(t)=uvtuv,
    w_(n+1)=σ(w_n).                                         (1)

In the free algebra, σ denotes linear replacement of the constant word
by uv and of every nonempty word by the product of the displayed
generator replacements. It is not asserted to be a nonunital algebra
homomorphism before imposing the corner relations.

There is no finitely presented unital k-algebra C, unital map π:C→R,
and elements U,V,T in C mapping respectively to u,v,t, such that

    w_n(U,V,T)²=w_n(U,V,T)    for every n≥0.                  (2)

This holds over every field, and permits any finite number of
additional generators in a presentation of C. In particular no
finitely presented cover admits a nonunital endomorphism φ satisfying
the following exact equations:

    φ(1)=UV,
    φ(U)=UVTV,
    φ(V)=UTUV,
    φ(T)=UVTUV,                                             (3)

with 1−UV−VU idempotent. Iterating φ would imply (2).

The result excludes the requested finite invariant relation set for
the exact polynomial substitution. It does not exclude an endomorphism
lifting the corner map only after π, with nonzero kernel corrections
to (3). In that case φ^n(1−UV−VU) need not equal w_n(U,V,T).

## 2. Inherited finite-tail input

Use the completed source calculation in canonical
`threads/gorenstein-symmetry-counterexample/notes/2026-10-09-214120-recursive-compression-is-not-finitely-presented.md`,
constructed by /root/adjoint_construction. Its section “Source and
finite-depth kernels” specifies β, A_N, π_N, and the coordinate algebra
R (lines 12–54); the section “Every invisible polynomial loses degree
under sectioning” establishes equation (3), I=⋃_N J_N and
R=colim_N A_N (lines 102–129). These are the source inputs, not
an independently repeated audit. The source itself records
proved/agent over every field.

Put S=k⟨u,v,t⟩. The surjection

    β:S→k×M_2(S)

has values

    β(u)=(0,E12),
    β(v)=(0,E21),
    β(t)=(0,[[t,u],[v,uv]]),
    β(1)=(1,I2).

For N≥0 let

    A_N=(∏_(0≤i<N) M_(2^i)(k))×M_(2^N)(S),    A_0=S,

and let π_N:S→A_N be the N-fold section map. Transitions act as the
identity on the existing finite factors and as M_(2^N)(β) on the
free tail. Write J_N=ker π_N and I=ker(S→R). The inherited exact
identification is

    I=⋃_N J_N,       R=colim_N A_N.                          (4)

The new obstruction below concerns covers and one specified sequence
of polynomial idempotents, not merely the finite presentation of R.

## 3. The next polynomial is nonidempotent in every finite tail

Put p=uv. A direct calculation with β gives

    β(p)=(0,E11),
    β(ptv)=(0,E11 u),
    β(utp)=(0,E11 v),
    β(ptp)=(0,E11 t).

Therefore for every free polynomial f,

    β(σ(f))=(0,E11 f).                                     (5)

Products of E11 corner matrices multiply their entries, and the
constant replacement p maps to the corner identity, so (5) includes
both constant and nonconstant terms. Also

    β(w_0)=(1,0).

Inductively, at depth N the polynomial w_N has zero entries in every
finite scalar-matrix factor and has one diagonal corner entry w_0 in
the remaining free tail:

    π_N(w_N)=(0,...,0, E_(0^N,0^N) w_0).                    (6)

For N=0 this simply says w_0 is still the free polynomial w_0.

In S,

    w_0²−w_0
      =uvuv+uvvu+vuuv+vuvu−uv−vu                            (7)

is nonzero. In particular its degree-two part is −uv−vu, nonzero
over every field. The matrix in (6) is consequently not idempotent:

    w_N²−w_N ∉ J_N.                                        (8)

For comparison, π_N(w_n) is an idempotent for every n<N: it is the
appropriate rank-one corner in the n-th finite factor and is zero
elsewhere. Thus each finite tail verifies all preceding idempotents
and still detects the next failure.

## 4. Finite presentation forces a finite-tail factorization with the generators fixed

Suppose C is finitely presented and π:C→R is a unital map with
chosen U,V,T mapping to u,v,t. Present

    C=k⟨z_1,...,z_m⟩/(q_1,...,q_s).

Choose polynomials f_i∈S representing π(z_i). Choose expressions
U(z),V(z),T(z) for the three distinguished elements of C. Then the
finite list

    q_j(f_1,...,f_m),
    U(f_1,...,f_m)−u,
    V(f_1,...,f_m)−v,
    T(f_1,...,f_m)−t

lies in I. By (4), it is contained in J_N for some common finite N.
Therefore

    h:C→A_N,       z_i↦π_N(f_i)

is a well-defined homomorphism satisfying

    h(U)=π_N(u),   h(V)=π_N(v),   h(T)=π_N(t).                (9)

This proves the finite-tail factorization with the distinguished
elements fixed, directly from the finite presentation. No assumption
that C has only three generators or that ker(C→R) is finitely generated
is used.

If (2) held, apply h to its n=N instance. Equation (9) would make
π_N(w_N) idempotent, contradicting (8). This proves the theorem.

## 5. The endomorphism and finite-relation consequences

If φ is a genuine nonunital algebra endomorphism satisfying (3), then
for every polynomial f,

    φ(f(U,V,T))=σ(f)(U,V,T).

The constant term is handled by the exact equation φ(1)=UV.
Consequently

    φ^n(1−UV−VU)=w_n(U,V,T).

Endomorphisms preserve idempotents, so an idempotent 1−UV−VU would
give (2), which is impossible in a finitely presented cover.

In particular, one cannot find a finite ideal-generating relation
set in S, all relations valid in R, which both makes 1−uv−vu
idempotent and makes the displayed nonunital substitution descend.
Any finite such relation set vanishes in some A_N, where its proposed
consequences would falsely make the free-tail matrix (6) idempotent.

The theorem is stronger than non-finite-presentation of R: even a
larger finitely presented cover mapping onto R cannot impose this
entire exact polynomial idempotent family. Additional finite
generators do not repair it, by Section4.

## 6. Grading, witnesses, and the remaining changed-action gap

All algebras in the proof map into the degree-zero algebra R=P_0.
Under the specified evaluation, w_n maps to r_n and the graded left
modules P r_n remain the distinct Fock witnesses of claim25. No
ungraded use of x_i,y_i, no identification of internal shifts, and no
change to the reset has entered the argument.

The earlier finite-set encoding remains valid: adding the finitely
many equations w_n²=w_n for a fixed set gives a finitely presented
cover and then an undoubled phantom-valued compact lift. The theorem
shows why this prescription cannot be made simultaneous for all n
using one finitely presented cover with the exact polynomial action.

A different extension may only require

    πφ=απ,

and allow corrections to (3) lying in ker π. This proof does not
exclude it: after a finite-tail factorization, the corrected iterates
need not map to the specific matrices (6). Constructing such a
corrected-action cover, or a different finite dg localization that
retains the graded witnesses, is a separate open problem. No reset
endofunctor or eventual adjunction test is obtained here.


## Canonical implications

No finitely presented cover of the recursive source can realize every literal corner polynomial as an idempotent. This is stronger than non-finite-presentation of the source itself. Finite witness sets remain valid; corrections in the covering kernel or a different reset source remain open.
