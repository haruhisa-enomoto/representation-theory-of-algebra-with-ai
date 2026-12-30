# Anti-exchange can coexist with a decomposable binary middle

Date: 2026-10-09T22:37:39+09:00
Agent: Codex /root
Status: proved/agent. The unrestricted converse is refuted by the explicit
example below. Not independently audited or owner-checked. No novelty claim.
Question: anti-exchange-converse

## Result and reason for choosing the question

Claim 22 proves anti-exchange when every nonsplit extension between
indecomposable endpoints has indecomposable middle. The converse would
characterize that convexity boundary. Failure would instead show how other
rules prevent a decomposable middle from producing mutual forcing.

The converse is false for representation-finite Artin algebras, even for
a finite-dimensional hereditary algebra over a field. The five-dimensional
real algebra

    A = [ ℝ  ℂ ]
        [ 0  ℂ ]

has four indecomposables S,T,X,Y. Its complete nonsplit binary rules are

    {S,T}→X,       {S,X}→Y,       {T,Y}→X.                   (1)

The last rule comes from an exact sequence with middle X⊕X. Nevertheless
the closure defined by (1) is anti-exchange. After scalar extension to ℂ,
the algebra is the inward-oriented A₃ path algebra and anti-exchange fails.
The algebraically closed-field converse is not settled by this example.

## 1. The module category and its four indecomposables

Work with finite left A-modules. They are triples (V,W,f), where V is a
real vector space, W is a complex vector space, and f:W_ℝ→V is real-linear.
This is the triangular-matrix module description: the off-diagonal bimodule
is {}_ℝℂ_ℂ, so its action is determined by f. Morphisms are pairs of a
real-linear map on V and a complex-linear map on W commuting with f.
Put

    S=(ℝ,0,0),       T=(0,ℂ,0),
    X=(ℝ,ℂ,Re),     Y=(ℂ_ℝ,ℂ,id).

Their dimension pairs (dim_ℝ V,dim_ℂ W) are (1,0),(0,1),(1,1),(2,1),
and their endomorphism rings are ℝ,ℂ,ℝ,ℂ respectively. For X, the
equation a Re(z)=Re(cz), with a real and c complex, forces c=a. For Y,
the map on V must be multiplication by the same complex scalar as on W.
Thus all four modules are indecomposable.

Here is a direct classification, requiring no species classification theorem.
First split off a complement to im f in V; it gives copies of S. For the
remaining surjective f, write L=ker f⊆W_ℝ. The subspace L₀=L∩iL is
complex-linear. Choose a complex complement W₀ to L₀ in W, and put
L₁=L∩W₀. Then L=L₀⊕_ℝL₁ and L₁∩iL₁=0. A real basis of L₁ is
complex-linearly independent: separating real and imaginary parts of a
complex dependence would give a vector in L₁∩iL₁, and both real
dependences must vanish. Extend this basis to a complex basis of W₀.

In these coordinates, L is a direct sum of whole complex coordinates,
real lines in complex coordinates, and zero subspaces in the remaining
coordinates. The corresponding quotient maps W_ℝ→W_ℝ/L are copies of
T, X, and Y respectively; ℂ/ℝ→ℝ is isomorphic to Re after multiplying
by i. This proves that the four displayed modules exhaust ind A.

The projectives are S=Ae₁ and Y=Ae₂. The sequences below give projective
resolutions of X and T of length one, so the classification also proves
that A is hereditary.

## 2. The complete binary extension table

There are projective presentations

    0→S→Y→X→0,       0→S²→Y→T→0.                            (2)

The first surjection is Re at V and the identity at W; its kernel is
iℝ at V. The second kills V and is the identity at W; its kernel is
ℂ_ℝ at V. Applying Hom(-,N) gives the following real dimensions:

| dim_ℝ Ext¹(first argument, second argument) | S | T | X | Y |
| --- | ---: | ---: | ---: | ---: |
| S | 0 | 0 | 0 | 0 |
| T | 2 | 0 | 0 | 2 |
| X | 1 | 0 | 0 | 0 |
| Y | 0 | 0 | 0 | 0 |

For detail, Hom(S,N) is its V-space. Hom(Y,S)=0; Hom(Y,X) is the
space of all real-linear functionals ℂ→ℝ; Hom(Y,Y) consists of complex
multiplications; Hom(Y,T) consists of all complex multiplications on W.
Restriction to iℝ is surjective for targets X,Y, giving the X-row.
Restriction to the full ℂ_ℝ is an isomorphism for target X and has
two-dimensional image in a four-dimensional space for target Y, giving
the T-row. This proves the entire table.

The nonsplit middles are as follows.

- Extensions of T by S have dimension pair (1,1); a nonzero arrow map
  gives X and the zero map gives the split S⊕T. Thus their unique
  nonsplit middle is X.
- Ext¹(X,S) is one-dimensional over ℝ, and the first sequence of (2)
  is nonsplit. Every nonzero class therefore has middle Y.
- Extensions of T by Y have dimension pair (2,2). The possible module
  decompositions with this pair are X², Y⊕T, X⊕S⊕T, and S²⊕T².
  An injection of Y forces the arrow map to have real rank two, excluding
  the last two. If the middle is Y⊕T, an injection on W is
  z↦(az,bz), and compatibility forces the map on V to be multiplication
  by a. Its injectivity forces a≠0. An automorphism of Y⊕T removes b
  and scales a, so the extension splits. Hence every nonsplit middle is X².

For explicit existence of that last nonsplit sequence, use

    0→Y→X²→T→0.

At W the injection is z↦(z,iz), and at V it is the real isomorphism
z↦(Re z,Re(iz)). The quotient at W is given by (z₁,z₂)↦z₂−iz₁,
and the quotient at V is zero. These maps commute with the arrow maps
and are exact at both vertices. The sequence cannot split because X²
is not isomorphic to Y⊕T.

This establishes (1) as the full binary closure table. Claim 4 makes
these rules sufficient for arbitrary extension- and summand-closure.
No computation or inference from an unvalued diagram is involved.

## 3. Why mutual forcing does not occur

S and T never occur as conclusions of the rules, so two distinct objects
that force one another over a closed background would have to be X and Y.
If Y∉C and Y∈e(C∪{X}), the only rule producing Y forces S∈C.
If X∉C and X∈e(C∪{Y}), a rule producing X forces T∈C.
But S,T∈C already force X and Y by (1), contradicting their absence.
Thus anti-exchange holds.

For completeness, the closed supports are exactly

    ∅;
    {S}, {T}, {X}, {Y};
    {S,Y}, {T,X}, {X,Y};
    {S,X,Y}, {T,X,Y};
    {S,T,X,Y}.

They have sixteen covers, all adding one ground element. The apparent
cycle X→Y→X from the last two rules requires S and T as the background;
that background already closes to the whole category. This is the precise
reason the decomposable middle does not produce mutual forcing.

## 4. Scalar extension destroys anti-exchange

Since ℂ⊗_ℝℂ≅ℂ×ℂ, extending scalars splits the second diagonal vertex
into two vertices, and the off-diagonal bimodule splits into one copy of
ℂ from each to the first vertex. Thus A⊗_ℝℂ is the path algebra of

    a → c ← b.

Let S_c,S_a,S_b be its simples, E_a,E_b its two edge modules, and L
the thin module on all three vertices. The category
C₀=add{S_c,S_a,E_a} is extension-closed: it consists of all modules
supported on {a,c}. There are exact sequences

    0→S_c→E_a⊕E_b→L→0,
    0→E_b→L→S_a→0.

The first uses diagonal and difference maps at c; the second is the
evident edge submodule. Therefore E_b∈e(C₀∪{L}) and
L∈e(C₀∪{E_b}), while both lie outside C₀. Anti-exchange fails.

## Canonical implications

Retire anti-exchange-converse as refuted in the stated Artin scope.
Retain the sufficient theorem in claim 22, add its strictness and this
scalar-extension boundary, and add the algebraically closed-field
converse as a new question. The example has a repeated middle summand
and a nontrivial residue division field; it does not decide whether the
converse holds for split algebras over algebraically closed fields.
