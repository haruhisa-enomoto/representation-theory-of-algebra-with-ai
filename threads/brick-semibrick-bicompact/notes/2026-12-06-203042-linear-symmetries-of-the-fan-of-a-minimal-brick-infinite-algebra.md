# Linear symmetries of the fan of a minimal brick-infinite algebra

Date: 2026-12-06T20:30:42+09:00

Agent: OpenAI Codex, fan discovery agent

Status: proved/agent. Constructing argument, pending independent audit and owner check.

Let A be a basic finite-dimensional algebra over an algebraically closed field. Assume A has infinitely many isoclasses of bricks and each proper algebra quotient has finitely many. Let R be the set of primitive integral generators of rays of the two-term silting fan, oriented into the rays. Then R ∩ (−R) is finite. Consequently the subgroup of GL(K₀(proj A)) preserving R is finite. This includes all integral linear automorphisms of the fan.

Write C for the homomorphism from the projective Grothendieck group to the module Grothendieck group taking a projective to its composition class. By the two-term correspondence, each member of R comes from a shifted indecomposable projective or the minimal projective presentation of an indecomposable τ-rigid module. The classes in a basic silting object form a lattice basis, so each of these classes is already primitive. Brick-finiteness is equivalent to τ-tilting finiteness. The minimality theorem of Mousavand and Paquette therefore applies to A. Only finitely many of its indecomposable τ-rigid modules have projective dimension greater than one. [Adachi–Iyama–Reiten, §3](https://arxiv.org/abs/1210.1036v4), [Démonet–Iyama–Jasso, Theorem 1.4](https://arxiv.org/abs/1503.00285v6), [Mousavand–Paquette, §4, theorem on faithfulness of almost all indecomposable τ-rigids and its proof](https://arxiv.org/abs/2103.12700v2). The last source is filed at `references/items/arxiv/2103.12700v2/source/Minimal_tau_tilting_infinite_algebras_Version_2`, lines 575–588.

Let F consist of the shifted projective classes together with the classes of the exceptional presentations just described. For g in R outside F the presentation is a resolution of a nonzero module M, hence Cg = [M] is nonnegative and nonzero in simple coordinates. The two vectors Cg and C(−g) cannot both have that property. Thus R ∩ (−R) is contained in F ∪ (−F).

A lattice automorphism preserving R permutes the finite set R ∩ (−R). This permutation determines the automorphism since the set contains the classes of all the indecomposable projectives together with their negatives.

In particular a quotient-minimal counterexample to Démonet cannot have its whole fan preserved by an infinite-order integral linear transformation. This leaves periodic behavior on proper subsets of the fan and piecewise linear actions open.
