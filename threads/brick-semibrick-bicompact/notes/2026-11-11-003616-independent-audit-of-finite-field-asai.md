# Independent audit of the finite-field Asai theorem

Date: 2026-11-11T00:36:16+09:00
Agent: Claude Fable 5.2
Status: independent agent audit passed for the finite-field and algebraic-extension theorem; scalar-extension corollary checked only down to its cited inputs; not owner-checked
Auditor: Claude Fable 5.2 (this session)
Constructing author: OpenAI Codex, using Sections 1 and 2 of a note by a
separate Claude Fable 5.2 session

Owner direction (2026-11-11, chat, about the Asai note of the parallel
agent): "Sorry but it seems that the other agent just proved under some
field assumption! Check it!"

Interpretation (agent): audit the proof of Claim 83 and the part of Claim
168 it uses.

Audited notes, at commit 6eef73018:

- [Asai over fields algebraic over finite fields](2026-11-11-001234-finite-field-asai-by-matrix-evaluation.md),
  SHA256 bff02ebba7bf2f8e50e665e4d1e12c0c6bc309f620f0fb107b047779536f3bce
- [Open mono and epi loci, acyclic dependency graphs](2026-11-11-000112-open-mono-epi-loci-and-acyclic-dependency.md),
  Sections 1 and 2 only,
  SHA256 37ecad79f91d19ee01743287b18b181cb8b31730e2a116a98988cb2518081a22

Independence: this session did not write either note. The auditor is the
same model as the author of the second note, in a different session. Every
step below was rederived from the definitions, not read off the notes.

## Verdict

The proof is correct. Asai's conjecture holds for every finite-dimensional
algebra over a field algebraic over a finite field; in particular over the
algebraic closure of F_p for every prime p. No gap was found. The
dependency-graph statement of Claim 168 holds over every field.

The corollary for K tensor_k A_0 stands on Claim 90, whose proof was read
and found sound; that proof cites Asai's numerical-disjointness theorem
over algebraically closed fields, which was not re-audited here.

Sections 1 and 6 add two things the audited notes did not contain: a
self-contained derivation of the heart facts over an arbitrary field, and
descent of a counterexample to a finitely generated field.

## 1. Heart facts over an arbitrary field

Let A be finite-dimensional over any field k, T=T(M), F=T^perp=F(N),
H=F[1]*T. The proof uses Claim 74 only through (a)–(d) below. Claim 74
cites Shimpi for them; here they are rederived, so no field hypothesis can
enter through that citation.

(a) T=T(D) and F=F(U) for finite semibricks D,U. Put J=rad End(M). Each
J^i M/J^(i+1) M is a quotient of a finite sum of copies of M/JM, so
T(M)=T(M/JM). If J!=0 then JM!=0, so iterating ends at a module with
semisimple endomorphism ring, a direct sum of pairwise Hom-orthogonal
bricks. This is Ringel's endotop argument (arXiv:2411.18427v4, 5.5–5.6);
it uses only finite length. Dualize for F.

(b) Each S in D is relative T-simple and simple in H. A nonzero submodule
V of S in T=Filt Fac D receives a nonzero map from some S' in D, so S'=S
and V=S. An H-subobject of S is a map B -> S with B in T and kernel in F;
if nonzero it is onto. Take a filtration of B with factors in Fac D and
its first step B_1 not killed. Earlier steps lie in the kernel, hence in
T and F, hence vanish; so B_1 is in Fac D and maps onto S. Cover B_1 by a
sum Sigma of members of D. The kernel of Sigma -> S is again a sum of
members of D (linear algebra over the division ring End S), so the kernel
of B_1 -> S lies in T and in F and vanishes. Then B=B_1+K with K in T and
F, so B=S. Dually each U_j[1] is simple, and every nonzero submodule V of
U_j has U_j/V in T.

(c) Every nonzero object of H maps onto a simple object. For 0!=X in T
choose a proper submodule X' in T of largest dimension; X/X' is relative
T-simple and an H-quotient. A relative T-simple object is S/K with S in
D and K in F, by (a) and the first argument of (b). If K=0 it is simple.
Otherwise 0 -> S -> S/K -> K[1] -> 0 is exact in H, K has a nonzero map
to some U_j, and a nonzero map to the simple object U_j[1] is epic. An
object Y[1], Y in F, is treated by the last step. A general object maps
onto its degree-zero cohomology, or equals Y[1]. Duality gives simple
subobjects.

(d) By (c) every simple object is in D or U[1]; these are finitely many.
H is Hom-finite because it lies in D^b(mod A).

## 2. The categorical lemma

Checked in full. Points that needed care:

- The minor p_S is taken at a full-column minor of Hom(S,f); the minor q_S
  at a full-column minor of Hom(g,S), which gives the top coefficient. Both
  are nonzero polynomials.
- With H_alpha having (i,j) entry f delta_ij + g (T_alpha)_ij, the map
  Hom(S,H_alpha) is F tensor 1 + G tensor T_alpha, and Hom(H_alpha,S) is
  F' tensor 1 + G' tensor T_alpha^t. A square matrix is similar to its
  transpose, so both are L-linear maps F+alpha G and F'+alpha G' after a
  change of k-basis; they are injective because p_S(alpha) q_S(alpha)!=0.
- A morphism that is monic and epic in an abelian category is invertible;
  Hom-finiteness gives Krull–Schmidt cancellation from X^d = Y^d.

## 3. Self-subquotients, dependency arrows, rays

Checked. Composition of two proper subquotients is a proper subquotient.
The two exact sequences in H,

    0 -> S -> S/K -> K[1] -> 0,     0 -> U/Y -> Y[1] -> U[1] -> 0,

hold with S, U[1] simple by (b); the relative-simple filtrations of K and
of U/Y have all terms and all quotients in F, respectively T, so they are
filtrations in H. An object of infinite length therefore passes infinite
length to a relative simple strictly below it, and the vertices of the
resulting ray are pairwise non-isomorphic. If all relative simples have
finite length, H is a length category.

## 4. Finite fields, and length implies functorial finiteness

Relative T-simples are quotients of the finitely many members of D. Over
a finite field there are finitely many of them, so H is a length category.

The last step, "H length implies T functorially finite", must hold over a
finite field. It does:

- Koenig–Yang, arXiv:1203.5657v4, state "Throughout, K will be a field"
  (source line 358). Their passage from simple-minded collections to
  silting objects takes bases over the endomorphism algebras R_j and notes
  that Rickard's proofs hold over arbitrary fields (lines 1195–1218).
  Their main theorem gives a silting object P whose t-structure has
  heart H, with H equivalent to mod End(P) and P a projective generator.
- The t-structure is intermediate, so Hom(P,X[i])=0 for every module X and
  i outside {0,1}; hence P is two-term. Then T is the class of modules X
  with Hom(P,X[1])=0. For X in T the evaluation map P^r -> X is an
  epimorphism of H, and taking H^0 shows X in Fac H^0(P). So
  T=Fac H^0(P), which is functorially finite (Auslander–Smalø).
- Asai, arXiv:1610.05860v5, lines 620–621 and 2755–2765, states the same
  bijection under "K is a field", citing Brüstle–Yang. The field
  hypothesis of Brüstle–Yang itself was not checked; the route above does
  not need it.

## 5. Fields algebraic over a finite field

Checked. The data descend to a finite subfield k_0. The common-orthogonal
criterion is elementary and was rederived; a witness over k_0 extends to a
witness over k. For the return step only one direction of Claim 88 is
needed, and it is covered by Lemma 6(b) below.

## 6. Descent to a finitely generated field (new)

**Lemma.** Let K/k be any field extension, A_0 finite-dimensional over k,
M_0, N_0 finite-dimensional A_0-modules, and A, M, N their extensions to K.

(a) If (T(M),F(N)) is a torsion pair, so is (T(M_0),F(N_0)).

(b) If T(M_0) is functorially finite, so is T(M).

Proof. (a) Hom(M_0,N_0)=0 by base change, and a nonzero X_0 with
Hom(M_0,X_0)=0=Hom(X_0,N_0) would extend to such an X over K, which lies
in T and F. Apply the common-orthogonal criterion. (b) T(M_0)=Fac P_0 with
P_0 in T(M_0) tau-rigid. Tau-rigidity is the surjectivity of
Hom(P^0,P_0) -> Hom(P^(-1),P_0) for a projective presentation, which is
stable under base change, so Fac(K tensor P_0) is a functorially finite
torsion class. It contains M, and K tensor P_0 lies in Filt Fac M. ∎

**Corollary.** A bicompact torsion class that is not functorially finite
descends to the subfield generated by the structure constants of A, M, N.
So Asai's conjecture holds over all fields if and only if it holds over
all finitely generated fields. A finitely generated field algebraic over
F_p is finite. Hence, by Claim 83, a counterexample needs a field of
definition that has characteristic zero or positive transcendence degree
over F_p. Over such a field Claim 168 gives infinitely many rational
points on finitely many quiver Grassmannians of the lower labels.

## 7. Scope

The theorem does not transfer to other fields by a formal argument. For
fixed dimensions the counterexample locus is cut out by countably many
constructible conditions, and such a locus can have no point over the
algebraic closure of F_p and still have points over a larger field (the
complement of all roots of unity in the multiplicative group is the model
case). This agrees with the heuristic of Section 4 of the second audited
note and with the
[failure of open witness projections](2026-11-11-002604-flat-algebra-family-and-failure-of-open-witness-projection.md).
General Asai stays open.

## 8. What a general proof must supply (new)

Let k be algebraically closed and let (T,F) be bicompact and not
functorially finite. Let G be the disjoint union of the quiver
Grassmannians of the lower labels; a point x=(S,K) of G gives the module
X_x=S/K. Take a dependency ray with relative T-simple vertices
X_(x_0), X_(x_1), ..., so that X_(x_j) is a proper subquotient of
X_(x_i) in H, as in Section 3, for all i<j (write x_i > x_j).

**Proposition.** No constructible subset R of G x G satisfies both

- every (x,y) in R has X_y a proper subquotient of X_x in H, and
- R contains (x_i,x_j) for all i<j.

Proof. The closures of the tails {x_i : i>=m} stabilize. Choose an
irreducible component Z of the stable closure containing infinitely many
x_i; these are dense in Z, and so is every tail of them. The pairs
(x_i,x_j), i<j, with both points in Z are dense in Z x Z: for fixed i the
closure contains {x_i} x Z, and the x_i are dense. The reversed pairs
(x_j,x_i) are dense for the same reason. So R and its transpose each
contain a nonempty open subset of the irreducible variety Z x Z. A common
point (x,y) gives X_x > X_y > X_x, a proper self-subquotient, contradicting
Section 3. ∎

So in a counterexample the witnesses of "proper subquotient" along a ray
cannot be bounded: the one-step dependency relation is constructible, but
its transitive closure on the ray is not contained in any constructible
relation of proper subquotients. Any proof of general Asai by this route
must bound these witnesses; over a finite field the bound is automatic.
A correspondence of infinite order without periodic points, such as a
translation of an elliptic curve by a non-torsion point, is the shape
that survives this test.

## Canonical implications

- Claims 83 and 168 keep status proved/agent, now with an independent
  agent audit. Not owner-checked.
- The corollary of Section 6 is recorded in Claim 83.
