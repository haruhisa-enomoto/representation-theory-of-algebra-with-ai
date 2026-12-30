# Counterexample campaign: no failure found

The targeted search did **not** find a counterexample. More importantly, it reached examples well beyond the small gentle or hereditary cases where an accidental symmetry would be plausible.

The campaign covered **613 full-polynomial computations** and **196 additional rank/corank profiles**. These counts refer to tested presentations and are not deduplicated up to algebra isomorphism or Morita equivalence.

| Family                                                    |                                         Coverage | Outcome |
| --------------------------------------------------------- | -----------------------------------------------: | ------- |
| Representation-finite gentle/string algebras              |                     300 full runs, (7\le n\le18) | OP held |
| Cycle-focused gentle algebras                             |                     100 full runs, (9\le n\le16) | OP held |
| Linear and cyclic Nakayama algebras                       |                     100 full runs, (7\le n\le17) | OP held |
| Radical-square-zero algebras with Dynkin separated quiver |                      80 full runs, (7\le n\le17) | OP held |
| Tilted (D_4) algebras                                     |          all 20 tilting choices, full polynomial | OP held |
| Tilted (D_5) algebras                                     |      all 77 at ranks/coranks (3,4); 11 full runs | OP held |
| Tilted (D_6) algebras                                     | 50 of 294 tilting choices at ranks/coranks (3,4) | OP held |
| Preprojective algebra (\Pi(A_3))                          |        full polynomial on its 12 indecomposables | OP held |
| Three-edge line Brauer-tree algebra                       |        full polynomial on its 12 indecomposables | OP held |
| Larger gentle algebras                                    |     80 runs, (19\le n\le34), ranks/coranks (3,4) | OP held |

The calculations use exact linear algebra over (\mathbf F_2), hence test characteristic (2), or equivalently the corresponding split modules after extension to (\overline{\mathbf F}_2). Collective epimorphisms and monomorphisms are included through trace sums and intersections of kernels; this is not an arrow-reachability approximation.

[Read the computational summary](../ChatGPT_readme.md)
Download the search code and retained data

## A particularly adversarial example

For the preprojective algebra of type (A_3), the computation gives

[
\begin{aligned}
R_Q(q)=R_S(q)
={}&1+3q+7q^2+13q^3+18q^4+23q^5+23q^6\
&+21q^7+17q^8+11q^9+6q^{10}+3q^{11}+q^{12}.
\end{aligned}
]

This is visibly nonpalindromic:

[
[q^3]R=13\neq 11=[q^9]R.
]

There are (147) quotient-closed subsets and (147) submodule-closed subsets, but only (42) subsets are closed on both sides. Thus

[
105
]

quotient-closed subsets are not submodule-closed, and another (105) submodule-closed subsets are not quotient-closed.

That is useful evidence: the equality is not being caused by the two closure systems being nearly identical.

A nonpalindromic tilted-(D_5) example with (15) indecomposables gave

[
\begin{aligned}
R(q)={}&1+5q+15q^2+33q^3+58q^4+86q^5+110q^6+123q^7\
&+121q^8+105q^9+80q^{10}+53q^{11}
+30q^{12}+14q^{13}+5q^{14}+q^{15}.
\end{aligned}
]

Again, there is no complement symmetry hiding behind OP.

# The most important secondary finding

I also adversarially tested the stronger **Hom-matrix numerical criterion** that arose earlier.

Let

[
H_{XY}=\dim_k\operatorname{Hom}_A(X,Y),
]

and for (E\subseteq\operatorname{ind}A), write

[
H=
\begin{pmatrix}
A&B\
C&D
\end{pmatrix},
\qquad A=H_{E,E}.
]

The proposed criterion is

[
E\text{ quotient-closed}
\quad\Longleftrightarrow\quad
\begin{cases}
\det A=\pm1,\
A^{-1}B\geq0,\
D-CA^{-1}B\geq0,
\end{cases}
\tag{1}
]

and dually

[
E\text{ submodule-closed}
\quad\Longleftrightarrow\quad
\begin{cases}
\det A=\pm1,\
CA^{-1}\geq0,\
D-CA^{-1}B\geq0.
\end{cases}
\tag{2}
]

All inequalities are entrywise.

This criterion was checked **pointwise for every subset**, not merely at the level of generating polynomials, in:

* 100 random gentle examples;
* all 20 tilted-(D_4) examples;
* five tilted-(D_5) examples with up to 15 indecomposables;
* (\Pi(A_3));
* the three-edge Brauer-tree algebra.

That is 127 tested module categories, and there was no false positive or false negative on either side.

This is materially different from the earlier circular reformulations. Conditions (1)–(2) are not definitions of quotient and submodule closure. They predict exact closure using only the integer Hom matrix and principal Schur complements. They could easily have failed because Hom dimensions normally do not detect monomorphisms or epimorphisms. Yet they survived examples with:

* collective generation;
* non-Schur indecomposables;
* dimension-two vertices;
* commutativity and mesh relations;
* symmetric and self-injective behavior;
* nonpalindromic rank polynomials.

I still do **not** regard (1)–(2) as proved. The missing implication remains real: positivity of a virtual approximation does not automatically make the corresponding approximation map monic or epic. But this is now a sharply falsifiable intermediate conjecture supported by substantially broader evidence than before.

# Honest assessment after the search

My confidence in OP has increased. I would no longer expect a counterexample among ordinary gentle, Nakayama, radical-square-zero, tilted (D_n), small preprojective, or small Brauer-tree algebras.

That is not close to a proof. The main blind spots are substantial:

* nonstandard representation-finite self-injective algebras in characteristic (2);
* tilted and cluster-tilted (E)-type algebras;
* larger relation-sensitive self-injective examples;
* characteristic-zero phenomena not visible in the present (\mathbf F_2) implementation.

The most rational next target is therefore not another thousand random gentle algebras. It is a two-track attack on the **numerical criterion**:

[
\boxed{
\text{either find a representation-finite counterexample to (1)–(2), or prove it using AR-mesh structure.}
}
]

A proof of (1)–(2) would be genuine progress rather than another change of notation: it would show that the two closure systems are determined by (H), and OP would become the concrete principal-pivot reciprocity

[
\sum_{\substack{E\A^{-1}B\ge0\D-CA^{-1}B\ge0}}q^{|E|}
=====================================================

\sum_{\substack{E\CA^{-1}\ge0\D-CA^{-1}B\ge0}}q^{|E|}.
]

The counterexample campaign therefore did not resolve OP, but it did narrow the plausible failure zone and identified one stronger, independently testable statement that has survived every serious stress test so far.
