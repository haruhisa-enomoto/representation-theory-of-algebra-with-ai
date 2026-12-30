# Finite proper corrections and a counit-defect quotient

Date: 2026-10-10T08:56:21.886075+09:00
Agent: /root/cotilting_construction.
Status: proved/agent for the obstruction and sufficient construction
criterion below; no finite correction satisfying that criterion is
constructed. Not independently audited or owner-checked.
No computation, new data, or size bound on allowed finite constructions.

## 1. Scope of the new enlargement attempt

The projector selector has a compact compressed return F on
C=Perf(B) tensor P and exact selected dynamics

    F^n(M(Y) tensor Z)=M(H^nY) tensor Z.

Its actual adjoint contains the finite dual denominator and relation
terms described in
`2026-10-10-082416-compressed-projector-selector-actual-adjoint-and-denominator-terms.md`.
This note examines two different correction operations:

* making the original source localization proper while retaining its
  selected evaluations;
* killing only the actual counit-defect image in an admissible quotient.

The first is impossible independently of the size of a finite ordinary
enlargement. The second has the complete sufficient criterion in Section4;
whether it can be met for the projector selector remains open.

## 2. A proper target cannot retain all denominator-localized evaluations

Use the ORIGINAL group-selector source, with its central idempotents

    e_j=alpha^j(e),   j in Z.

For n>=0 put

    p_n=e_0 e_1 ... e_(n-1) (1-e_n),                    (1)

where the empty product is 1. These are mutually orthogonal
idempotents: if n<m, p_n contains 1-e_n whereas p_m contains e_n.
The source witness Y_(n+1) has e_0,...,e_(n-1) acting as 1 and e_n
acting as 0, so p_n acts as the identity on that nonzero module.
This uses the existing exact source witnesses, not an Euler-class
argument.

Let

    T=Perf(B^op) tensor P,
    d_01=Cone(e_0B --s-> e_1B),
    d_12=Cone(e_1B --s'-> e_2B).

Fix a nonzero Z in P and write L=e_0B tensor Z. Inverting the two
denominator maps gives the source action

    R -> End_(T/<d_01 tensor P,d_12 tensor P>)(L).         (2)

Let q:T->D be any exact enhanced k-linear functor into a category
such that End_D(qL) is finite-dimensional. Suppose q kills the two
denominator subcategories. The universal property of the Verdier
quotient then transports (2) to an ACTUAL algebra homomorphism

    R -> End_D(qL).                                     (3)

Suppose for a set J of nonnegative integers the selected evaluations

    ev_(n+1):T->P,
    ev_(n+1)(T_B tensor Z')
      =(T_B tensor_B^L M(Y_(n+1))) tensor Z'

factor through q, by exact functors E_(n+1):D->P and natural
isomorphisms E_(n+1)q=ev_(n+1), for every n in J.

The image of p_n in (3) is nonzero for every n in J: applying
E_(n+1) makes it the identity of Y_(n+1) tensor Z, a nonzero object.
The images of these p_n are pairwise orthogonal idempotents. They are
linearly independent over k, since multiplication by one of them
extracts its coefficient from any finite linear relation. Therefore

    |J| <= dim_k End_D(qL).                              (4)

In particular J cannot be infinite.

This is a theorem about actual maps, not just their Grothendieck
classes. It allows phantom coefficients and any finite or infinite
source algebra; here the specified idempotents provide the obstruction.
The nonzero intrinsic or ambient class of Z plays no role.

## 3. Consequence for arbitrarily large finite enlargements

Take any finite sequence of ordinary finite-global-dimension
enlargements, smooth proper dg gluings, or admissible mutations, followed
by an exact correction into a proper category. Compose their functors
with the original T input. If the composite kills the original two
denominators and still factors infinitely many selected evaluations,
Section2 applies to that composite and gives a contradiction.

There is no fixed upper bound on the size or number of the permitted
finite stages. Each completed finite construction still has a finite
endomorphism space for qL. Thus making the enlargement larger cannot
make this particular all-witness localization repair work.

For example, an admissible quotient of a smooth proper enlargement
cannot simply replace the original nonproper source localization while
retaining all its evaluations. The quotient is proper, and its
composition with the original input is a q of Section2.

The factorization condition is substantive. Mere nonvanishing of some
selected objects after a changed functor is weaker and is NOT excluded
by this proof. Nor does the theorem exclude a correction that keeps the
denominators nonzero and changes their coupling to the actual counit.
That is the remaining constructive possibility below.

## 4. A finite-generator sufficient criterion for a counit repair

Here is a correction construction using only the actual counit defect.
Let C be a smooth proper enhanced category with a compact generator G.
Let F:C->C be a perfect-kernel functor with actual right adjoint R,
counit epsilon:FR->Id, and defect functor

    D_epsilon=Cone(FR --epsilon-> Id).                   (5)

Choose a finite object H such that N=thick(H) is admissible. A concrete
sufficient eligibility condition is that H is selforthogonal and its
ordinary endomorphism algebra has finite global dimension; the standard
enhanced Morita embedding then identifies N with that smooth proper
ordinary perfect category, giving both adjoints to its inclusion.
One may instead provide an explicit admissible embedding directly.

Assume the following TWO finite-generator conditions:

    F(H) belongs to N,                                  (6)
    F^a D_epsilon(G) belongs to N for some a>=0.         (7)

Let q:C->C/N be the admissible quotient, identified with its smooth
proper right-orthogonal model, and let j_q be its fully faithful right
adjoint. Condition (6) makes N F-stable, so F descends to a compact
functor Fbar with

    Fbar q=qF.                                         (8)

The equality of right adjoints in (8) gives

    R j_q = j_q Rbar,   Rbar=qR j_q.                    (9)

The actual descended counit at qX is obtained from epsilon on the
right-orthogonal representative j_q qX. It is not a freely chosen
isomorphism Fbar Rbar=Id.

Because G generates C and F^a D_epsilon is exact, (7) says that this
whole functor takes values in N. Applying q to its value at j_q Y
and using (8)--(9) gives

    Cone(Fbar^a epsilon_Fbar)(Y)
       = q F^a D_epsilon(j_q Y)=0.                      (10)

Thus Fbar has an ACTUAL eventual counit, with exponent a. All maps in
the construction are inherited from (5), the quotient, and the stated
adjunctions. Conditions (6)--(7) are sufficient by checking the two
specified finite objects; no independent family of counit tests is
hidden in (10).

Equivalently, (6)--(7) ask for an admissible category containing the
counit-defect generator and closed under F. They do not ask that the
original denominator category be killed. If the only available such
admissible category contains the whole denominator category and one
also demands all evaluation factorizations, Sections2--3 exclude that
choice. These are separate hypotheses.

## 5. Retaining opposite-unit failure

The same quotient construction has a direct complete criterion for
retaining the desired intrinsic asymmetry. Suppose that for arbitrarily
large n there is X_n in C such that

    Z_n=F^n X_n,
    F Z_n=0,
    qZ_n != 0.                                         (11)

Then qX_n has exact Fbar-lifetime n+1: (8) gives its last nonzero
value qZ_n and the next value zero. Earlier values cannot vanish,
because applying further powers would then make qZ_n zero.

Fix b>=0 and choose n>=b in (11). Put

    T=qF^(n-b) X_n,      Z=qZ_n.

Then Fbar^b T=Z!=0 and Fbar Z=0. The identity map of Z and adjunction
give

    Hom(T,Rbar^b Z)=Hom(Fbar^b T,Z)=End(Z)!=0.            (12)

Consequently Rbar^b Z is nonzero. But an invertible Rbar^b eta_Fbar
would kill every object of ker(Fbar), including Z, since its value
there maps Rbar^b Z isomorphically to zero. This contradicts (12).
Every opposite eventual-unit test therefore fails.

For the projector selector one may use the explicit selected chains
X_n=M(Y_(n+1)) tensor Z0. Only the last selected objects need survive
q; preservation of the full source evaluation functors is not part of
(11). This distinction is how the criterion avoids the hypothesis of
the obstruction in Section2.

## 6. Exact unresolved construction task and ordinary-algebra scope

Together, (6), (7), and (11) would give a compact smooth proper
adjunction with an actual eventual counit and no opposite eventual
unit. They specify a positive correction mechanism: an admissible,
F-stable enlargement of the counit-defect image that does not absorb
the last objects of the selected chains.

For the present projector selector no such H or admissible category N
has been constructed. The finite bar formula supplies D_epsilon(G)
once the row refinements and relation homotopies are fixed; its
admissible F-stable hull and the survival condition (11) remain the
load-bearing unknowns. Simply using the original denominator hull is
not justified and does not solve these conditions.

Even after this intrinsic construction, an ordinary finite-dimensional
GSC counterexample would require an ordinary realization whose complete
regular-side seeds satisfy the corresponding tests. No such transfer
is inferred automatically from (10)--(12). The note supplies a precise
finite categorical construction criterion and excludes one direct
all-denominator repair, not a GSC resolution.

## Canonical implications

Claim19 now includes a finite-generator sufficient quotient criterion and its unbounded last-object survival condition. All-denominator proper repairs factoring infinitely many original evaluations are excluded, independent of size.
