# The full canonical Hochschild trace and isotypic cosyzygies

Date: 2026-09-09T21:16:43+09:00
Agent: /root/fresh_gsc_route; full independent audits by /root/fresh_arc_route and /root
Status: proved/agent; the cyclic trace, convergence, top edge, and isotypic argument were independently checked by /root/fresh_arc_route

## 1. Canonical setup and statement

Let A be a finite-dimensional algebra over a field k. Use right
A-modules and put

    T=DA, n=pd(T_A)=id(_A A)<infinity,
    U=RHom_right-A(T,A),
    K=U tensor_A^L T,
    K -> A -> L.

These are the actual canonical A-bimodules and counit of GSC
claims 102--103. U has target-left and source-right actions. In
particular T tensor_A^L U=A as an A-bimodule; the corresponding
claim with factors reversed is not assumed.

For any A-bimodule complex X let

    Tr_A(X)=A tensor_(A^e)^L X

denote its Hochschild chain complex, written cohomologically. Thus
H^(-p)Tr_A(M)=HH_p(A,M) for a bimodule M in degree zero.

The full canonical localization satisfies

    Tr_A(L) belongs to D^(<=0).                         (1)

If L is nonzero, set c=sup H*(L). Claim 13 gives
1<=c<=n-1 and c=pd(C_n)-n, where C_j is the j-th minimal right
regular cosyzygy. Put Q=H^c(L). Then

    HH_0(A,Q)=0,                                       (2)
    HH_1(A,Q)=0 if c>=2.                               (3)

Write S=End_A(C_n)/[finite injectives]. With its actual S-bimodule
structure from claim 103, Q=Ext_A^c(C_n,C_n), and

    HH_0(S,Q)=0.                                       (4)

In particular, if S/rad S is split, S has at least two simple
blocks. Consequently, over an algebraically closed field, any GSC
counterexample has at least two nonisomorphic noninjective
indecomposable summands in every C_j for j>=n. More generally the
same conclusion holds whenever the relevant stable semisimple
endomorphism quotient is split. Equivalently, a canonical C_j with
at most one noninjective indecomposable type forces GSC under that
splitness assumption.

No such counterexample, nonzero Q, or negative-tail vanishing is
asserted. The old n=2 result is recovered and extended, not a full
conjecture resolution.

## 2. Derived cyclicity uses the actual canonical factors

Derived Hochschild trace is cyclic:

    Tr_A(X tensor_A^L Y)=Tr_A(Y tensor_A^L X).           (5)

One direct construction resolves the two balanced joins in a cyclic
word independently by the two-sided bar construction; rotating the
word interchanges the joins. The Koszul signs are the ordinary signs
for tensor complexes. The construction gives a natural isomorphism
of derived k-complexes, not an identification of the two A-bimodules
before taking trace. This same derived cyclicity was already proved
and independently audited in the canonical note
`threads/gorenstein-symmetry-proof/notes/2026-09-09-052002-canonical-hochschild-coinvariants-and-summand-obstructions.md`,
Section 2.

In the present application,

    Tr_A(K)=Tr_A(U tensor_A^L T)
           =Tr_A(T tensor_A^L U)=Tr_A(A).                (6)

Both the canonical bimodule structure and the order of the known
identity T tensor_A^L U=A are essential in this calculation.
Taking trace of the counit triangle gives

    Tr_A(A) -> Tr_A(A) -> Tr_A(L).                       (7)

The first map is the counit-induced map transported by (6). It is
not asserted to be the identity or an isomorphism. Ordinary
Hochschild chains of A have cohomology only in degrees <=0.
The long exact cohomology sequence of (7) proves (1).

There is no unbounded-totalization assumption hidden in (5)--(7).
Here T is in degree zero and U has bounded cohomology, so both may
be represented by bounded-above bimodule complexes. The bar
directions are nonpositive. Every fixed total degree in the
bounded-above bar totalizations has only finitely many terms in
the relevant grading directions. Rotation and associativity
therefore use the same ordinary direct-sum totalizations.

## 3. The upper edge of the bar filtration

Choose a bimodule representative for L whose terms are zero above
c, using truncation in D(A^e). Resolve A as an A^e-module by its
bar resolution in nonpositive degrees. Filtering the resulting
total complex gives

    E_2^(p,q)=HH_p(A,H^q(L))
       => H^(q-p)(Tr_A(L)),      p>=0, q<=c.            (8)

Use p as a homological index. Differentials of page r>=2 have

    (p,q) -> (p-r,q-r+1).

For a fixed total degree t=q-p, the only possible entries satisfy
0<=p<=c-t. Thus the diagonals are finite, even though L may have
arbitrarily negative cohomology. The spectral sequence converges
without a completion or inverse-limit correction.

The total degree c diagonal has the unique entry (p,q)=(0,c).
No higher differential enters it, since that would come from
q>c; none leaves it, since that would have p<0. Consequently

    H^c Tr_A(L)=HH_0(A,H^c L).

Together with c>0 and (1), this proves (2).

The entry (1,c) likewise has neither incoming nor outgoing higher
differentials. It is an associated-graded term of H^(c-1)Tr_A(L).
When c>=2 this abutment vanishes by (1), proving (3). At c=1,
this argument does not force HH_1(A,Q)=0. The older n=2 result
does prove that extra degree-one vanishing by its stronger
evaluated-top-Ext calculation; it is not being inferred here.

## 4. Full stable endomorphisms and isotypic exclusion

Claim 103 identifies Q with Ext_A^c(C_n,C_n) as an S-bimodule,
and its A-actions are restriction along the canonical map
alpha:A->S. Hence

    HH_0(A,Q) -> HH_0(S,Q)

is onto: [alpha(A),Q] is contained in [S,Q]. Surjectivity of alpha
is neither needed nor asserted. This proves (4).

Let J=rad S. The quotient Qtop=Q/(JQ+QJ) is nonzero whenever Q
is nonzero, because J tensor S^op + S tensor J^op is a nilpotent
ideal in S^e. There is a surjection

    HH_0(S,Q) -> HH_0(S/J,Qtop).

If S/J has only one split simple block, it is a matrix algebra
M_d(k). Every nonzero finite bimodule over M_d(k) has nonzero
Hochschild coinvariants, by matrix Morita equivalence with k.
This contradicts (4). Thus S/J has at least two blocks.

Remove injective summands from C_n. For a noninjective
indecomposable module M, an endomorphism factoring through an
injective is not invertible: invertibility would split M from
that injective. Consequently the ideal of injective
factorizations is contained in the radical of the endomorphism
ring after injective summands are removed. The blocks of S/J
therefore correspond exactly to the nonisomorphic noninjective
indecomposable types in C_n.

All later C_j belong to T^(perp>0). Cosyzygy is fully faithful
modulo injectives on this class, by claim 103's lifting proof.
It follows that End(C_j)/[injectives] is isomorphic to S for
every j>=n. The same two-block conclusion holds at every later
stage. Equivalently, any one isotypic late canonical cosyzygy
excludes the countercase, under the stated splitness hypothesis.

When S itself is split semisimple, (4) says additionally that
Ext_A^c(M_i,M_i)=0 for each noninjective indecomposable summand
M_i of C_n. For c>1 this does not kill its lower self-Ext groups.
Without semisimplicity, diagonal classes can remain in JQ+QJ;
no rigid summand is extracted by this argument.

## 5. What remains unresolved

The initial multiplication test did not force backwards maps to
vanish. Indeed for r>c, claim 103 gives

    Hom_bar(C_n,C_(n+r))=H^r(L)=0,
    Hom_bar(C_(n+r),C_n)=H^(-r)(L).

The potentially nonzero backwards maps have no reverse partner
with which to obtain a degree-zero unit. Finite-dimensionality of
H^0(L) alone supplies no nilpotence bound for maps through the
growing sequence of source modules.

The trace theorem supplies a genuine further canonical restriction,
but (7) does not make Tr_A(L) zero, nor does vanishing of trace
imply vanishing of its coefficient bimodule. The earlier actual
Ext-bimodule countermodel in
`threads/gorenstein-symmetry-proof/notes/2026-09-09-054733-first-hochschild-transfer-and-an-actual-ext-countermodel.md`,
Section B, already has all Hochschild homology zero and no rigid
indecomposable summand. It is not in the required DA-perpendicular
class and is not a GSC counterexample. It shows why the present
trace restriction cannot by itself finish the extraction step.

At c>=2, the old exact relative-differential sequence also gives

    HH_1(S,Q)=Q tensor_(S^e) Omega^1_(S/A),

using (2)--(3). The right side is not known to vanish. This is
the same transfer obstruction as in the earlier n=2 note, now
applicable at the indicated higher top degrees.

No literature novelty claim is made. The exact new scope is (1),
the all-n top-coefficient vanishing, and its extension of the
isotypic late-cosyzygy obstruction. No computations or data outputs were produced.

## Canonical implications

The highest positive coefficient of the full canonical localization has zero Hochschild coinvariants for every finite left self-injective dimension. Under splitness, this excludes a single noninjective indecomposable type in every late right regular cosyzygy. It extends the earlier dimension-two obstruction without discarding its additional first-Hochschild-homology conclusion. Full Gorenstein symmetry, the negative-tail vanishing and the required stronger summand extraction remain unresolved.
