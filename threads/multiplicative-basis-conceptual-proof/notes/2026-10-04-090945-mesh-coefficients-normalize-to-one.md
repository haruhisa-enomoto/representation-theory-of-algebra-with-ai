Date: 2026-10-04T09:09:45+09:00
Agent: Claude Code (Claude Opus 5.5), direct bounded mathematical check
Status: proved/agent; not owner-checked

# The coefficient-bearing mesh category is the classical one

The owner asked whether the manuscript's k(Γ_A) agrees with the classical mesh
category. The manuscript, at commit 89f31202c, defines k(Γ_A) as
C(Γ_A, c), using the coefficients c_{Y,a} = u_a v_a read off from the almost
split sequences of A (`graded-category.tex:165`). The classical mesh category
of a translation quiver with its polarization uses coefficient one on every
mesh path. The FR-9 reader (finding FR-3) noted that if the two could differ,
the paper's "standard" might not be the classical notion.

## Claim

Let A be basic and representation-finite over an algebraically closed field k,
in any characteristic. For every system c of nonzero mesh coefficients on Γ_A,
there is an isomorphism C(Γ_A, c) ≅ C(Γ_A, 1). It is the identity on objects
and rescales each arrow by a nonzero scalar. In particular the paper's k(Γ_A)
is isomorphic, compatibly with the vertex labels, to the classical mesh
category. So the paper's Definition of standardness agrees with the classical
one.

## Proof

Work with one connected component at a time. Let K be the 2-complex of
`scalar-normalization.tex:23` (Subsection `subsec:mesh-walk-cover`). Its
vertices are the vertices of Γ_A. Its edges are the arrows of Γ_A and one edge
t_X: τX → X for each nonprojective X. Its 2-cells are one triangle for each
arrow a: Y → X with X nonprojective, with boundary (σa) a t_X^{-1}.

So the 2-cells of K are exactly the terms (X, a) of the mesh relations. A
coefficient system c is therefore a cellular 2-cochain with values in the
abelian group k^*, written multiplicatively.

A gauge has two parts: rescale each arrow, a ↦ φ(a) a, and divide each mesh
relation r_X by φ(t_X). Together these form a 1-cochain φ ∈ C^1(K; k^*). The
gauge changes the coefficient of (σa)a in r_X to

    c_{X,a} · φ(σa) φ(a) / φ(t_X) = c_{X,a} · (δφ)(triangle (X, a)).

Rescaling arrows induces an object-fixing isomorphism of path categories.
Rescaling a relation does not change the ideal it generates. Hence C(Γ_A, c) ≅
C(Γ_A, c·δφ). Thus coefficient systems modulo these isomorphisms are classified
by

    C^2(K; k^*) / δ C^1(K; k^*) = H^2(K; k^*),

since K has no 3-cells.

By Lemma `lem:mesh-walk-free` (`scalar-normalization.tex:50`, credited to
Bongartz–Gabriel, Theorem 4.2), K is homotopy equivalent to a graph. Cellular
cohomology of a CW complex is a homotopy invariant, so H^2(K; k^*) = 0. Hence
c = δφ for some φ, and the rescaling by φ^{-1} carries C(Γ_A, c) to C(Γ_A, 1).
No characteristic assumption enters.

Non-circularity: Lemma `lem:mesh-walk-free` uses only the quiver Γ_A and
Proposition `prop:periodic-tree-model`. That proposition needs the periodic
part to have a finite-dimensional scalar mesh category. This holds for A's own
coefficients by the object-quotient identification in Section 2, and the
conclusion of the proposition concerns only the quiver. The present claim
uses the lemma only as a statement about the topology of K.

## Remarks for the manuscript

- One sentence suffices, placed after Lemma `lem:mesh-walk-free`, with a
  forward pointer from the definition of k(Γ_A) in Section 2. No introduction
  change is needed beyond what already exists ("Changing the arrow bases gives
  an isomorphic presentation").
- The same argument may give the characteristic-two all-one normalization of
  Subsection `weights-and-parameters.tex:11` (§7.1) directly. That subsection
  currently argues by periodic gauges and mate chains. The periodic models of
  Lemma `lem:periodic-scalar-gauges` are also stable components whose complexes
  retract to circles, possibly through a Möbius band for the odd quotient, so
  H^2 vanishes there too. Using this would be a simplification, not a repair.
  It is recorded here only as an option and has not been worked through
  against the signed conventions of Appendix A.
