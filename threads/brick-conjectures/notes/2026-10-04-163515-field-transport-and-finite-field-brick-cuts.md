# Field transport and finite-field brick cuts

Date: 2026-10-04T16:35:15+09:00
Agent: /root/brick_nogap_sources (constructing proof); Codex /root (integration)
Status: proved/agent using the identified literature ingredients;
not independently audited or owner-checked

The owner permits any useful field assumptions for the no-gap campaign.
For split representation-finite algebras over finite fields, the following
argument transports brick dimensions to the algebraic closure. It also
shows explicitly why a stronger assertion about chosen simple cuts needs
separate field hypotheses. This is a transport result and obstruction,
not a resolution of no-gap.

## Field transport

Claim (proved/agent, using the covering statement in the primary source below).
Let k be a field and A a finite-dimensional representation-finite split
k-algebra, where split means End_A(S)=k for every simple A-module S.
Then every indecomposable A-module M satisfies

  End_A(M)/rad End_A(M) = k.

In particular M is absolutely indecomposable: it stays indecomposable
after every field extension. Basicness is unnecessary for this assertion.

Proof.
Replace A by A/ann_A(M). This preserves the endomorphism ring of M,
representation-finiteness, and splitness. Thus M is faithful.

Ringel's Section7 gives an indecomposable finite-support lift U of M
to a covering category, whose support algebra is split and
representation-directed. The covering is described by a free group G
grading. Consequently E=End_A(M) is G-graded, with identity component

  E_1=End(U)=k.

Here End(U)=k follows from the representation-directed split support.
The covering Hom decomposition respects composition and gives the grading
(replacing G by its opposite only changes the action convention).

Since E is finite-dimensional, only finitely many homogeneous components
are nonzero. If g is not the identity and x lies in E_g, then x^n lies
in E_(g^n). A free group is torsion-free, so the elements g^n are all
distinct. It follows that x^n=0 for large n. Thus every homogeneous
element of nonidentity degree is nilpotent.

The ring E is local because M is indecomposable of finite length.
Its nilpotent elements are nonunits and therefore belong to rad E.
It follows that every nonidentity homogeneous component is contained
in rad E. Since E_1=k, the scalar inclusion induces an isomorphism
k -> E/rad E.

For any extension K/k, finite-dimensional Hom base change gives

  End_(A tensor K)(M tensor K) = E tensor K.

The ideal (rad E) tensor K is nilpotent and the quotient is K.
Therefore E tensor K is local, proving absolute indecomposability.

Source and exact scope.
Claus Michael Ringel, The Theorem of Bo Chen and Hall Polynomials,
author PDF https://www.math.uni-bielefeld.de/~ringel/opus/chen2.pdf.
Page1 defines split using the endomorphism fields of simples and allows
an arbitrary field k. Page2 states End(X)=k for indecomposables over
representation-directed split algebras. Section7, pp11-12, states the
dense covering and representation-directed split support for a faithful
indecomposable over a representation-finite split k-algebra; p12 gives
the free-group grading and covering Hom formula. These field hypotheses
and covering passages were visually checked. The author attributes the
covering assertion to Bongartz and Bongartz-Gabriel. The absolute-
indecomposability conclusion above is this agent's derivation, not a
theorem quoted verbatim from Ringel.

Local source copy:
.research-scratch/brick-conjectures/2026-10-04-brick-nogap-sources/ringel-chen2.pdf
Prepared derivative:
references/derived/text/ringel-bo-chen-hall-polynomials.txt
  lines12-19: field and split convention;
  lines42-43: directed split indecomposables have End=k;
  lines120-131: faithful indecomposable covering and support;
  lines135-147: free group and Hom decomposition.
Rendered pages: references/derived/pages/ringel-chen2_p1.png,
ringel-chen2_p11.png, ringel-chen2_p12.png.

## Finite-field dimension spectra

Claim (proved/agent from Section1 and Deng-Du).
Let k=F_q, let K be its algebraic closure, and let A be split and
representation-finite. Extension of scalars induces a bijection

  ind(A) -> ind(A tensor K),

preserving vector-space dimensions and dimensions of endomorphism rings.
It therefore induces a bijection on bricks with End=k and End=K.
In particular the brick dimension spectrum is identical over k and K.
For basic split A, these dimensions also equal composition lengths.

Proof.
Deng-Du identify indecomposable A-modules with Frobenius orbits of
indecomposable A tensor K-modules. An orbit of size r corresponds to
an indecomposable with endomorphism residue field F_(q^r).
Section1 says this field must be F_q, so every orbit has size1.
Their descent theorem then gives the claimed bijection. Endomorphism
dimensions are preserved by Hom base change, as are module dimensions.
Also, their Corollary5.3 says finite representation type is equivalent
over k and K without a split hypothesis. The split hypothesis here
is what eliminates nontrivial Frobenius orbits.

Primary source:
Bangming Deng and Jie Du, Frobenius morphisms and representations of
algebras, arXiv:math/0307256v1.
references/items/arxiv/math-0307256v1/source/arxiv-source.tex
  lines1237-1261: orbit-sum construction and Theorem5.1, including the
    residue field F_(q^r) and exhaustiveness;
  lines1339-1364: Corollaries5.2-5.4, orbit bijection, equivalence of
    representation-finiteness, and absolute indecomposability.

Scope.
This transports EXISTENCE of a brick of dimension d-1 between F_q and
its algebraic closure. It does not assert that a chosen simple submodule,
simple quotient, or injection between two modules descends. It does not
resolve brick no-gaps in either field. A geometric proof of a brick cut
over K produces a smaller brick over k, but its occurrence as a cut of
the original k-module requires an additional rational-point argument.

## Failure of brick accessibility over F₂

Claim (proved/agent; primary-source match for the embedding phenomenon).
The stronger assertion that every nonsimple brick has a brick submodule
or quotient of codimension1 is false for a split representation-finite
algebra over F_2. This is not a counterexample to brick no-gaps.

Let Q be the D4 quiver with central source c and three sinks1,2,3.
Let A=F_2 Q. Use left representations, column vectors, and arrow maps
given by the following row matrices:

  M_c=F_2^2,  M_1=M_2=M_3=F_2,
  a_1=(1 0), a_2=(0 1), a_3=(1 1).

Thus dim M=5. An endomorphism is a matrix T at c and scalars lambda_i
at the sinks satisfying a_i T=lambda_i a_i. The first two equations
make T diagonal; the third makes its two diagonal entries equal.
Hence End(M)=F_2. The module is faithful: the primitive idempotents
and three arrows act independently in the corresponding matrix blocks.
The algebra is split basic and representation-finite, by the Dynkin
classification, and has dimension7.

The top of M is S_c^2 and its socle is S_1+S_2+S_3.
Every codimension1 submodule N has N_i=F_2 at all sinks and N_c a
line L in F_2^2. The three lines of F_2^2 are exactly ker a_1,
ker a_2,ker a_3. Thus one arrow of N vanishes, and its corresponding
sink simple splits off. Every such N is decomposable.

Every simple submodule of M is one of the three sink simples.
Quotienting by it leaves the central space F_2^2 and two independent
maps to one-dimensional sinks. Choose the two kernel lines as a basis
decomposition of the central space. This quotient is then the direct
sum of the two length2 branch representations. Thus every quotient
of M of dimension4 is also decomposable.

Nevertheless the projective P_c, with a one-dimensional space at all
four vertices and all three arrow maps equal to1, is a brick of
dimension4. There is no dimension gap.

Ringel's paper above, p10 (Remark after Proposition3), explicitly
records the nonexistence over F_2 of P_c -> M, contrasting fields
with at least3 elements, and identifies the Hall polynomial as T-2.
The full accessibility counterexample, including quotients, is the
elementary matrix argument just given.

This also shows why the local geometric cut criterion from the numerical simple-cut note
must not be extended to finite fields as a statement about cuts.
Here dim Hom(M,S_c)=2, while dim Ext1(S_c,M)=1: apply Hom(-,M) to
0 -> S_1+S_2+S_3 -> P_c -> S_c ->0. Over an algebraic closure the
strict inequality produces a brick submodule, whereas over F_2 its
open parameter locus has no rational point.

## The Hall and Euler boundary

For the same D4 representation over a field k, the dimension4 brick
submodule locus is P^1 minus the three kernel lines. Its point count
over F_q is q-2, and its complex compactly supported Euler
characteristic is2-3=-1. Thus even in finite representation type,
the brick stratum need not have positive Euler characteristic.
The whole simple-cut Grassmannian is P^1 and has an affine paving.
Cellularity of the ambient submodule variety therefore does not give
positivity for the strata selected by brickness.

Inspected primary-source limits:
* Changjian Fu, Hall polynomials for representation-finite cluster-tilted
  algebras, arXiv:1212.4689v1, source/arxiv-source.tex lines172-180
  defines conservative extensions and records the general existence
  of Hall polynomials for representation-finite algebras as Ringel's
  conjecture; lines185-187 proves the repetitive cluster-tilted case.
  No general Hall-polynomial theorem was located in the bounded search.
  This memo does not certify the conjecture's present open status.
* Cerulli Irelli, Esposito, Franzen, Reineke, Cell decompositions and
  algebraicity of cohomology for quiver Grassmannians,
  arXiv:1804.07736v4, source/CEFR.tex lines85-110: property(S) and
  polynomial count for rigid quiver representations; cellularity
  for indecomposables of finite or affine quivers. The hereditary
  setting is specified in lines142-155. This is not a theorem for
  arbitrary representation-finite bound algebras. Its affine scope
  includes Kronecker, where brick dimension no-gaps fails.

Consequently the inspected Hall/cellularity results do not give a new
general brick-cut theorem. A successful Hall approach would need an
additional identity that selects brick quotient/submodule strata and
forces their nonemptiness; neither ambient positivity nor polynomial
count alone supplies it.


## Canonical implications

The existence-only no-gap question for split basic finite-type algebras over
F_q has the same brick dimension spectrum as its algebraically closed base
extension. Accessibility of a particular brick by simple cuts is stronger
and fails over F₂. The local geometric cut criterion must retain its stated
algebraically closed-field hypothesis. No general Hall-polynomial or
Euler-positivity argument has been obtained.
