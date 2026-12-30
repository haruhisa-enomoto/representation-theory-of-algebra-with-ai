# When fixed-module solid parts form a lattice: prior art and criteria

Date: 2026-10-03T09:23:09+09:00
Agent: Codex (GPT-6)

Scope: finite-dimensional algebras over any field, finite right modules,
actual submodule inclusion. This is the owner's requested intrinsic
lattice question, not categorical detection or a completion campaign.
Symbolic deductions below are proved/agent, not independently audited or
owner-checked. No novelty is claimed. No computation/data files are produced.

## 1. What has already been studied

The fixed object is not new. Pavon, *Torsion-simple objects in abelian
categories*, arXiv:2312.04384v1, defines the set of ALL torsion subobjects
of x before defining torsion simplicity; his characterization lemma gives
exactly {U<=x: Hom(U,x/U)=0}. For finite-length objects in a noetherian
abelian category, he proves that this set is {0,x} exactly when x has
only one simple composition-factor type.

His later *Detecting derived equivalences with the CHZ criterion*,
arXiv:2509.12983v2, Section 1.3, partitions all torsion pairs by the actual
torsion sequence of a fixed object; the fibers are intervals.
Enomoto's arXiv:2609.10217v2 Proposition 2.3 identifies their endpoints
as [T(U),left-perp(M/U)], and Theorem 2.5 proves finiteness.

I did NOT find a general necessary-and-sufficient module-theoretic
characterization of when this inclusion poset is a lattice in the
checked sources and existing thread. This is a scoped search result,
NOT a claim that no such characterization exists. Focused public searches
for solid submodules and torsion parts repeatedly returned mostly
irrelevant lexical matches, even with domain filters. They do not support
a comprehensive priority/absence claim.

Exact primary locators, relative to references/items/arxiv:

| Source | Checked material |
|---|---|
| [2312.04384v1](https://arxiv.org/abs/2312.04384v1), source/torsion-simple.tex 434--465 | Fixed-object torsion parts and the intrinsic Hom characterization |
| Same, 562--585 | Stability under endomorphisms; the regular-module two-sided-ideal observation is explicitly attributed to Jans (1965), p.4 |
| Same, 751--784 | Finite-length torsion-simple iff one simple composition-factor type; label prop:finite-length |
| [2509.12983v2](https://arxiv.org/abs/2509.12983v2), source/2026-03-06_DetectingDerivedEquivalencesWithTheCHZCriterion.tex 325--368 | Fixed-object interval partition |
| [2609.10217v2](https://arxiv.org/abs/2609.10217v2), source/main.tex 340--395, 463--499 | Solid/torsion equivalence, endpoints, and finiteness |
| [1808.10346v1](https://arxiv.org/abs/1808.10346v1), source/main.tex 858--890, Definition 6.1/Lemma 6.2 | Torsion shadows T intersect C, their complete lattice, and the intersection/meet argument |
| [2405.19023v1](https://arxiv.org/abs/2405.19023v1), source/arxiv-source.tex, Proposition subfun and Remark latticecor around 380--413 | Ideal torsion pairs correspond to subfunctors of identity and form a complete modular lattice; these are different objects from classical torsion parts on M |

The shadow lemma also asserts a blanket join-preservation statement which
we do not use: the one-arrow counterexample and the exact issue under
its literal hypotheses are already recorded in the
[prior-art comparison](2026-10-02-204102-finite-completion-prior-art-and-torsion-shadows.md).
The elementary meet/closure-system proof is sufficient here.
No new judgment about the paper's specialized results is made.

The representation-finite additive generator recovers tors A by summand
membership. The all-bricks sum for a brick-finite algebra does likewise;
this is the actual-submodule translation of the established
Asai--Iyama--Mousavand--Paquette setting, Proposition 5.9 of
arXiv:2506.13602v2, as explained in the existing
[precise comparison](2026-10-02-214940-trim-lattices-and-torsion-observations.md).
Neither is a characterization of arbitrary M.

## 2. Three different properties must be separated

For e_M:T->t_T(M), distinguish:

1. Sol(M) is an intrinsic lattice.
2. e_M preserves meets or joins.
3. e_M preserves both (or all arbitrary meets and joins).

(3) implies (1). The converse fails even for P=[1,2] over k(1->2):
Sol(P) is the chain 0<S2<P, while
e_P(T(S1))=0, e_P(T(S2))=S2 and
e_P(T(S1) join T(S2))=P.

Nor does intrinsic meet have to be ambient intersection. Over the same
algebra, Sol(A) is B2 with atoms Ae1A and Ae2A. Their actual intersection
is the arrow ideal ka, which is not solid; their intrinsic meet is zero.

The fully invariant plus rigidity descriptions in
[the preceding note](2026-10-03-090955-fixed-module-solid-posets-and-standard-generators.md)
characterize individual cuts of projective/injective modules. They do
not, by themselves, characterize lattice existence. The radical-square-zero
regular-module counterexample there is already rigid as a module, since
it is projective; rigidity of M alone therefore does not suffice.

## 3. A categorical sufficient condition through torsion shadows

Assume that every solid submodule of M belongs to add(M).
Then e_M induces an order isomorphism

    Sol(M) ~= { T intersect add(M) : T in tors A }.

Proof. Inclusion t_T(M)<=t_U(M) implies the same inclusion after taking
finite powers and restricting to any direct summand, hence for every
X in add(M). If X belongs to T, t_T(X)=X, so X belongs to U.
Thus inclusion of evaluated parts implies inclusion of shadows.
In particular equality of parts makes the indicated shadow well defined.

Conversely, if T intersect add(M) is contained in U intersect add(M),
the assumption puts t_T(M) in add(M) intersect T, hence in U.
It is a U-submodule of M, so t_T(M)<=t_U(M). This proves the isomorphism.

The shadow family is closed under arbitrary intersections:
the intersection of T_i intersect add(M) is
(intersection T_i) intersect add(M). It includes add(M).
It is therefore a complete lattice, and restriction preserves all meets.
Consequently Sol(M) is a lattice and e_M preserves all meets.

A module-theoretic sufficient hypothesis is that add(M) is closed under
submodules. Dually, if every solid quotient M/U belongs to add(M),
in particular if add(M) is closed under quotients, then Sol(M) is a
lattice and e_M preserves all joins. If both hypotheses hold, it
preserves both. These are sufficient conditions, not a characterization.

This proof applies known shadow structure to the actual fixed module.
It adds no summands and does not invoke finite adaptive completion.
The condition is not necessary: for the length-two one-arrow projective
P above, add(P) omits its solid socle, but Sol(P) is a chain.

## 4. Hereditary projectives and injectives: a more explicit result

Let A be basic for notation, with primitive idempotents e1,...,en.
For J subset {1,...,n} and any module X define the usual projective trace

    Tr_J(X) = sum_{j in J} X e_j A.

This is always solid in X, without hereditaryness. It is generated by the
projectives e_j A, j in J; and (X/Tr_J(X))e_j=0, so maps from those
projectives, hence from their generated module Tr_J(X), to the quotient
are zero.

Conversely, if U is a projective solid submodule of X, decompose U as
a sum of the indecomposable projectives e_j A, j in J, with multiplicities.
Solidity gives Hom(e_j A,X/U)=0, hence Xe_j<=U for j in J.
Thus Tr_J(X)<=U. The chosen projective summands generate U by elements
in Ue_j<=Xe_j, which gives the reverse inclusion. Therefore

    every projective solid U is exactly Tr_J(X).          (*)

Now let A be hereditary and P any finite projective module. Every
submodule of P is projective, so (*) gives the exact description

    Sol(P) = { Tr_J(P) : J subset {1,...,n} }.

This family is closed under ordinary submodule sums. Hence it is a finite
lattice, with

    U join V = U+V,
    U meet V = sum_{j : Pe_j <= U intersect V} Pe_j A.

For the meet formula, every solid lower bound is a sum of such trace
terms, and conversely each displayed term is contained in U intersect V.
This computes the meet by vertex-space containment, not by enumerating
unknown minimal upper/lower bounds.

Dually, for every finite injective E over a hereditary algebra, Sol(E)
is a lattice with U meet V=U intersect V; its join is dual to the formula
above on D(E). No evaluation-homomorphism assertion for arbitrary P or E
is inferred from this intrinsic lattice description.

For the full regular module, the traces are

    I_J=A(sum_{j in J} e_j)A.

They are distinct and I_J<=I_K iff J subset K, as can be checked modulo
the Jacobson radical. Thus Sol(A_A)=B_n. Every solid ideal is idempotent
in this hereditary case. Dually Sol(D(_A A))=B_n.
The general finite-dimensional case follows from the basic case by Morita
equivalence. These are elementary corollaries of projectivity, not
claimed as new literature theorems.

Here add(A) is submodule-closed, so e_A preserves arbitrary meets by
Section 3. Even here it need not preserve joins: for k(1->2),
T(S1),T(S2) evaluate to 0,Ae2A while their join evaluates to A.
The dual statement for the injective cogenerator preserves joins but
need not preserve meets.

## 5. Why distributivity of the entire submodule lattice is not enough

The following small symbolic test refutes a plausible stronger shortcut.
It also shows that indecomposability does not repair lattice failure.

Let Q have vertices 1,2,3 and arrows

    x:1->1,  a:1->2,  b:3->1,  c:3->2,

and let A=kQ/(all paths of length two). Define M by

    M1=k u + k v,  M2=k w,  M3=k z,
    x(v)=u, x(u)=0,
    a(v)=w, a(u)=0,
    b(z)=u, c(z)=w.

Every composite of two arrows is zero, so these define an A-module.
At vertex 1 the only x-invariant subspaces are 0,ku,M1.
The other spaces are one-dimensional. The arrows force v to include w,
and z to include both u and w. Thus the EXACT submodules are

    0, U=ku, V=kw, W=ku+kw,
    L=ku+kv+kw, R=ku+kw+kz, M.

Their order is two four-element Boolean intervals [0,W] and [W,M]
glued at W. This seven-element lattice Sub(M) is distributive.

But precisely W is not solid:

- Hom(U,M/U)=0 because a maps the remaining v nontrivially to w;
- Hom(V,M/V)=0 because the quotient's vertex-2 space is zero;
- M/L=S3 and L has no vertex-3 space, so Hom(L,M/L)=0;
- M/R=S1, and b(z)=u forces every map R->S1 to vanish;
- W maps nontrivially to the S1 summand of M/W=S1 direct-sum S3.

Therefore Sol(M) consists of the other six submodules. U,V have the
two incomparable minimal upper bounds L,R and no join.
Finally, every endomorphism is a common scalar at all vertices plus
a possible map v->u: End(M)=k[epsilon]/(epsilon^2).
Thus M is indecomposable.

This refutes 'distributive module implies Sol(M) is a lattice', even
with indecomposability. It does not conflict with the old distributive
factorial estimate, which did not claim lattice closure.

## 6. What the present answer does and does not settle

Known natural positive classes include semisimple M, multiplicity-free
M (all submodules are solid), uniserial M (the solid submodules form a
finite chain), and the all-bricks/additive-generator benchmarks.
Sections 3--4 provide categorical closure criteria and the explicit
hereditary projective/injective calculation. Sections 2 and 5 show why
rigidity, projectivity over arbitrary algebras, or distributivity of
Sub(M) cannot alone serve as the desired general characterization.

A general intrinsic necessary-and-sufficient structural criterion is
not established here or located in the checked literature. The next
useful check is whether a proposed criterion explains these contrasting
examples while distinguishing intrinsic lattice operations from
evaluation preservation. No classification campaign or new research
direction is started at this checkpoint.

## Canonical implications

- Add Claim 34 for the one-sided closure/shadow criterion and hereditary
  projective/injective trace description.
- Strengthen Claim 33's negative boundary: even an indecomposable module
  with distributive full submodule lattice may have nonlattice Sol(M).
- Record Pavon's 2023 fixed-object definition and the exact known two-element
  characterization; leave general-characterization literature status scoped.
