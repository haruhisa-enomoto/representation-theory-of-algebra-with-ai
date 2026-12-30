# Field reductions for the Cartan determinant conjecture

Date: 2026-10-24T02:22:10+09:00
Agent: /root/field_reductions (constructing proof); /root (integration)
Status: proved/agent, except where explicitly labelled open or inherited.
Independent audits and owner checking have not occurred.

These are field-scope reductions, not a proof of the Cartan determinant
conjecture. The constructing agent's arguments are preserved without an
independent lead-agent recheck, under standing research conventions.

Write U(k) for the conjecture for every finite-dimensional k-algebra of finite
global dimension, including nonsplit algebras. Write S(k) for its restriction
to split algebras, equivalently to split-basic algebras by Morita equivalence.
Cartan matrices have simple rows and indecomposable-projective columns.

## 1. Restriction of scalars does not change the ring or the Cartan matrix

If L/k is finite and A is finite-dimensional over L, regarding A as a
k-algebra changes neither its ring nor its module category. In particular it
changes neither its simples, projective covers, composition multiplicities,
nor its global dimension. Therefore

    U(k) implies U(L).

The same assertion with S in both places is not justified: a split-basic
L-algebra regarded over k has residue division rings L, and is usually
nonsplit over k.

In particular,

    U(F_p) iff U(F_(p^r)) for every r >= 1.

This means the right side is the conjunction over all r, not that a single
arbitrary r is equivalent to r=1. Further relations for individual r are
proved in Section 3.

By inherited counterexample-thread Claim 3, the following are equivalent:

    S(overline F_p);
    S(F_(p^r)) for every r >= 1;
    S(k) for every field k of characteristic p.

The descent of a split algebra over overline F_p uses only finitely many
coefficients, including its finite simple-resolution certificates. The
general-field direction is the already recorded specialization theorem.

Consequently U(F_q), for any one finite field of characteristic p, implies
S(k) for every field of characteristic p. Indeed, after the recorded
specialization to F_(p^r), pass to a common finite extension of F_q and
F_(p^r). Restriction of scalars applies U(F_q), while scalar extension of the
split algebra preserves its Cartan matrix. This does not prove U(k) for all
characteristic-p fields.

## 2. Frobenius identifies the exact extra finite-field sign

Let A be a finite-dimensional F_q-algebra of finite global dimension. Morita
replace A by a basic algebra, and write

    A/rad A = product_i F_(q^(d_i)).

Choose a finite splitting extension and a compatible basic split scalar
extension. Let C be its Cartan matrix. Frobenius permutes its simple and
projective labels by the same finite-order permutation F, with one orbit of
length d_i for each original simple. Thus CF=FC.

Let V be the real vector space on the split simple labels, identifying the
projective labels by their matching tops. For each m >= 1, the Cartan matrix
of A tensor F_(q^m) is the matrix of C on

    V^(F^m)

in the basis of sums over F^m-orbits. To see this, a simple over F_(q^m)
splits into the distinct absolute simples in one F^m-orbit, each with
multiplicity one; its projective cover splits into the matched absolute
projectives, also each once. Extending a composition series therefore gives
the asserted orbit-sum intertwining identity. Finite-field residue division
rings are fields, so there is no Schur-index multiplicity in this argument.

Over the complex numbers, decompose V into F-eigenspaces V_zeta. Since C is
real and commutes with F, the determinants on V_zeta and V_(bar zeta) are
complex conjugates. Their product is strictly positive: C is invertible
because finite global dimension makes every relevant Cartan determinant a
unit in Z. The only real eigenvalues of F are +1 and -1.

Put

    epsilon_+ = sign det(C restricted to V_1),
    epsilon_- = sign det(C restricted to V_(-1)),

with the determinant of the zero-dimensional space defined as 1. The
F^m-invariant space contains V_1 always, contains V_(-1) exactly when m is
even, and contains only conjugate pairs of any other eigenvalues. It follows
that

    det C(A tensor F_(q^m)) = det C(A)             if m is odd,
    det C(A tensor F_(q^m)) = det C(A tensor bar F_q)
                                                    if m is even.

Here all determinants are exactly +1 or -1, so equality of their signs is
equality of the determinants. Equivalently,

    det C(A) = epsilon_+,
    det C(A tensor bar F_q) = epsilon_+ epsilon_-.

This is stronger than merely factoring the determinant for a quadratic
cover: quadratic extension already has the geometric Cartan sign even when
the residue degrees contain arbitrarily large powers of two and quadratic
extension does not split A.

Immediate consequences:

1. Every odd finite extension preserves the Cartan sign of every finite-field
   algebra of finite global dimension.
2. If all d_i are odd, scalar extension to a splitting field preserves the
   sign, so S(bar F_q) would imply the conjecture for this A.
3. Assuming S(bar F_q), every A acquires determinant one after every even
   extension, and an original negative sign can survive only in the real
   -1 Frobenius sector. It is not forced to vanish by this calculation.
4. Knowing determinant one after arbitrarily many even extensions gives no
   further information about the original sign.

This uses no claim that the existing quadratic-descent examples have finite
global dimension. It neither constructs a counterexample nor orients the
remaining real sector.

## 3. Individual finite-field scopes form at most a 2-adic hierarchy

If v_2(a)=v_2(b), then

    U(F_(p^a)) iff U(F_(p^b)).

Let c=lcm(a,b). Then c/a and c/b are odd. From U(F_(p^a)), restriction of
scalars gives U(F_(p^c)). For an algebra over F_(p^b), extension to F_(p^c)
has odd degree and preserves its sign by Section 2; hence U(F_(p^b)) follows.
The reverse implication is symmetric.

Thus every individual finite-field scope reduces to one of

    U(F_p) => U(F_(p^2)) => U(F_(p^4)) => ... .

No reverse implication between adjacent displayed stages is proved here.
Every stage implies the same split-algebra conjecture in characteristic p.
The distinction between stages concerns nonsplit forms over the respective
base fields, not arbitrary coefficient extension for split algebras.

## 4. Number-field specialization preserving the Cartan determinant

Theorem. Let A be a finite-dimensional algebra over an arbitrary
characteristic-zero field k, with finite global dimension d. There is a
finite-dimensional algebra B over a number field k_0 such that

    number of simple B-modules = number of simple A-modules,
    gldim B = d,
    det C(B) = det C(A).

One can start with a basic A and keep total algebra dimension in the
specialization before Morita reduction. The resulting B need not be basic.
The theorem does not assert that individual simple division algebras retain
their indices or that the two Cartan matrices are equal entry by entry.

### 4.1 Descending finite data

Morita replace A by a basic algebra and choose primitive idempotents e_i.
Write

    A/J = product_i D_i,
    E_i = center(D_i),

where D_i are finite-dimensional division k-algebras. Every E_i/k is finite
separable because char k=0, and D_i is central simple over E_i.

Choose bases adapted to the e_i A e_j and to J, the quotient multiplication,
the central subfields E_i, and the finite minimal projective resolution of
each S_i=Ae_i/Je_i. All these data involve finitely many coefficients.
They descend to a finitely generated subfield K of k, and then to a
finite-type Q-domain R in K after localizing. Faithful extension K->k
shows that the descended quotient factors D_(i,K) are division algebras:
multiplication by a nonzero element becomes an invertible linear map after
extension to k and hence is already invertible over K. Centers commute with
this extension because they are kernels of finitely many commutator maps.

Arrange the model so that A_R is free on the chosen Peirce-adapted basis,
J_R is nilpotent, the idempotents survive, and

    A_R/J_R = product_i D_(i,R).

After further localization, the center models E_(i,R) are finite étale over
R and each D_(i,R) is an Azumaya algebra over E_(i,R). This follows directly
by spreading the center action and the isomorphism

    D_i tensor_(E_i) D_i^op -> End_(E_i)(D_i).

The finite simple-resolution complexes have projective terms expressed as
fixed direct sums of A_R e_j. Enlarge R to include their matrix entries.
Make their finitely many cycle modules locally free over R by localization,
and kill generic homology by localization. Their exact short sequences
then split as R-module sequences and remain exact after every base change.
All positive differential entries stay in J_R, so all fiber resolutions
remain minimal once their quotient algebra is semisimple. The last nonzero
projective terms remain nonzero because A_R e_j are free of positive rank.

### 4.2 A Hilbert specialization with field-valued centers

We need a number-field-valued point of Spec R at which every E_(i,R) has a
field fiber, not merely an étale product. This does not require a rational
point of Spec R.

Choose a transcendence basis t=(t_1,...,t_r) for K/Q. The case r=0 is already
a number-field model. Otherwise K is finite separable over Q(t). Choose a
finite Galois extension N/Q(t) containing K and all E_(i,K), using chosen
embeddings into a common separable closure. Put B_0=Q[t,1/h] after choosing
a nonzero h large enough for the following finite conditions:

- all selected coefficients and inverse denominators from R are integral
  over B_0;
- the integral closures B_N, B_K, B_i of B_0 in N, K, E_(i,K) are finite
  étale;
- the center models after base change to B_K agree with B_i;
- B_N=B_0[theta] for a primitive element theta of N/Q(t), with monic
  minimal polynomial f(t,Y) in B_0[Y].

These conditions are achieved by clearing the finitely many denominators
and discriminants. Coefficient-module freeness and exactness from the
previous step are retained by base change. In particular R maps into B_K.

Hilbert irreducibility gives a tuple a in Q^r with h(a) nonzero and
f(a,Y) irreducible. Therefore

    N_0 = B_N tensor_(B_0,t=a) Q

is a number field. Each inclusion B_K -> B_N and B_i -> B_N has a
B_0-linear retraction given by the normalized field trace: finite étaleness
ensures that the trace preserves the integral models, and the degree is
invertible in Q. The inclusions therefore remain injective after the
specialization. Their fibers are finite-dimensional Q-subalgebras of the
field N_0, so they too are fields. Put

    k_0 = B_K tensor_(B_0,t=a) Q.

This gives the required R->k_0 specialization, and every center fiber B_i
is a field finite over k_0. In particular each D_(i,R) specializes to a
single central simple algebra, not a product of several simple factors.

The Hilbert ingredient is the classical simultaneous irreducibility theorem
with avoidance of a prescribed nonzero polynomial. A checked statement is
in Bodin--Dèbes--König--Najib, *The Hilbert-Schinzel specialization property*,
arXiv:2009.07254v2, source `Debes-et-al_11590.tex`, lines 210 and 1131--1150;
the rational-number-field instance is discussed at lines 260--264. This
paper is used only for that classical ingredient. Its source was fetched
with the repository helper after an empty local catalog lookup.

### 4.3 Schur-index changes only diagonally conjugate the Cartan matrix

Let B=A_R tensor_R k_0 and let the i-th quotient factor be

    D_(i,R) tensor_R k_0 = M_(m_i)(D'_i)

with D'_i a division algebra over its field center. Since J_R is nilpotent
and this quotient is semisimple, the fiber of J_R is exactly rad B. The
fiber e_i of the original primitive idempotent is the identity of the
i-th matrix block modulo rad B; thus

    B e_i = (P'_i)^(direct-sum m_i),
    (B e_i)/(rad B)e_i = (S'_i)^(direct-sum m_i),

where P'_i is the projective cover of S'_i. The finite minimal resolutions
constructed above resolve m_i copies of S'_i by finite direct sums of the
B e_j. Consequently every S'_i has finite projective dimension, and
minimality shows that the original maximum d is retained.

Let C be the original Cartan matrix and C' the Cartan matrix of B. The
original Peirce ranks satisfy

    dim_K e_i A_K e_j = C_ij dim_K D_(i,K).

All these dimensions are ranks of free coefficient modules and remain
constant in the fiber. On the other hand,

    dim_(k_0) e_i B e_j = m_i m_j C'_ij dim_(k_0) D'_i,
    dim_(k_0) (D_(i,R) tensor k_0) = m_i^2 dim_(k_0) D'_i.

Cancelling gives

    C'_ij m_j = m_i C_ij,
    C' M = M C,                 M=diag(m_i).

Thus C' and C are conjugate over Q, and their determinants agree. This
also shows exactly why insisting on preservation of division-algebra index
would be unnecessary.

### 4.4 Full Q scope is full characteristic-zero scope

The specialization B has finite dimension over k_0 and hence over Q.
Restriction of scalars keeps its ring, Cartan matrix and global dimension
unchanged. Therefore

    U(Q) iff U(k) for every characteristic-zero field k.

This equivalence includes nonsplit algebras. It is stronger than the
standard split-algebra specialization, but it is a reduction, not a proof
of either side.

## 5. Comparison with C and the exact limitation of finite residues

The following are equivalent:

    U(C);
    U(overline Q);
    S(k) for every characteristic-zero field k.

One direction uses descent to a finitely generated characteristic-zero
subfield and an embedding into C. The converse from overline Q can use
ordinary split finite-certificate specialization to a number field followed
by extension to overline Q. Split scalar extension keeps the Cartan matrix
and finite minimal simple resolutions unchanged.

Thus U(Q) implies U(C), but the reverse implication is not established by
scalar extension: nonsplit simple centers can split into multiple absolute
simples and carry additional real Galois sectors. Section 4 does not remove
that distinction.

The Hilbert argument cannot simply be replaced by specialization to finite
residue fields. For example the three quadratic centers obtained by
adjoining sqrt(a), sqrt(b), and sqrt(ab) cannot all stay quadratic fields
over an odd finite field: if the first two radicands are nonsquares, their
product is a square. Equivalently no element of the biquadratic Galois group
acts nontrivially in all three quadratic quotients. This obstructs the
specific simultaneous-field-fiber method; it does not prove that every
possible finite-field reduction of the conjecture fails.

There is also a precise linear-algebra warning about using only cyclic
Frobenius restrictions of a noncyclic Galois action. Let G be the Klein four
group and let V be two copies of its real regular representation. Acting
on the two-copy factor by

    T = [[1,2],[1,1]]

gives a nonnegative integral unimodular G-equivariant matrix C=I_(R[G])
tensor T. For each cyclic subgroup H of G the determinant on V^H is
(-1)^[G:H]=+1, but on V^G it is det T=-1. Hence positivity on all cyclic
fixed spaces does not formally imply positivity on the full G-invariant
space, even for a nonnegative integral unimodular matrix with positive
diagonal. This is only a matrix obstruction to an inference, not a
finite-global-dimension algebra realization.

Finally, inherited split specialization implies that U(F_p), or even
S(overline F_p), for an unbounded collection of primes p would imply U(C):
a characteristic-zero split negative example would specialize to every
sufficiently large characteristic. A theorem at one fixed prime supplies
only its characteristic-p split scope by this route.

## Remaining proof burden

No field-wide instance of the conjecture is proved here. The useful new
reductions are the full nonsplit characteristic-zero reduction to Q, the
finite-field quadratic stabilization of the geometric sign, and the
2-adic hierarchy of individual finite-field scopes. A finite-field proof
still needs an argument orienting the projective/simple comparison; the
Frobenius decomposition alone does not supply one.

## Canonical implications

Record the nonsplit characteristic-zero specialization and the finite-field
Frobenius sign theorem as separate reusable claims. The goal continues to
permit a freely chosen field assumption: these reductions describe its
possible scopes and do not fix one. No field-wide case of CDC is settled.
No new computation or data/ output is used.
