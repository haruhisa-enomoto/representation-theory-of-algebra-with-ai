# Long approximation pivots and a unique-source/unique-sink reduction

The stress test exposed an important correction to the previous active-defect proposal:

[
\boxed{\text{One should not pivot through simple AR defects one at a time.}}
]

An individual AR slide can leave the hereditary locus, even when the initial and final exact structures are hereditary. The correct primitive operation is a possibly long **approximation-kernel pivot**. It can cross several AR meshes in one step.

This leads to a clean rank-independent formulation as a unique-source/unique-sink problem on a mutation graph.

---

## 1. An exact test for the hereditary locus

Let (\mathcal B) be a representation-finite abelian category, and let (\mathcal E) be one of the relative exact structures considered previously. Write

[
\mathcal P=\operatorname{Proj}(\mathcal B,\mathcal E).
]

Assume (\mathcal P) contains the ambient projectives, as it does for every (\mathcal E_R).

For (X\in\mathcal B), choose a minimal right (\mathcal P)-approximation

[
p_{\mathcal P}(X):P_{\mathcal P}(X)\longrightarrow X.
]

Since (\mathcal P) contains the ambient projectives, this map is an epimorphism. Put

[
\Omega_{\mathcal P}X=\ker p_{\mathcal P}(X).
]

## Proposition 1.1: Relative-syzygy criterion

[
\boxed{
\operatorname{gldim}(\mathcal B,\mathcal E)\leq1
\iff
\Omega_{\mathcal P}X\in\mathcal P
\quad\text{for every indecomposable }X\in\mathcal B.
}
\tag{1.1}
]

### Proof

A short exact sequence in (\mathcal B) is an (\mathcal E)-conflation precisely when it remains exact after applying

[
\operatorname{Hom}_{\mathcal B}(P,-)
\qquad(P\in\mathcal P).
]

The nontrivial implication follows from the exact-category obscure axiom: if an (\mathcal E)-deflation from a projective factors through an ambient epimorphism, then that epimorphism is itself an (\mathcal E)-deflation.

Because (p_{\mathcal P}(X)) is a right (\mathcal P)-approximation,

[
0\longrightarrow
\Omega_{\mathcal P}X
\longrightarrow
P_{\mathcal P}(X)
\longrightarrow X
\longrightarrow0
]

is therefore an (\mathcal E)-conflation. It is a relative projective resolution of (X). Hence (X) has relative projective dimension at most one exactly when its first relative syzygy is in (\mathcal P). It suffices to test indecomposables. ∎

For our coordinate exact structures,

[
\mathcal P_R
============

\operatorname{add}
\left(
\operatorname{Proj}\mathcal B
\cup
\tau^{-1}R
\right).
]

Thus (1.1) is a finite and exact test for

[
R\in\mathfrak H(\mathcal B).
]

It uses all morphism relations in (\mathcal B), not merely the AR graph.

---

# 2. The correct pivot is a minimal-approximation kernel

Let

[
R\in\mathfrak H(\mathcal B)
]

and choose (Z\in R). Put

[
Q_Z=\tau^{-1}Z,
]

an indecomposable relative projective, and remove it temporarily:

[
\overline{\mathcal P}
=====================

\operatorname{add}
\left(
\operatorname{ind}\mathcal P_R\setminus{Q_Z}
\right).
]

Because (Q_Z) is not ambient-projective, (\overline{\mathcal P}) still contains all ambient projectives. Hence its minimal right approximation of (Q_Z) is epic:

[
B_Z\twoheadrightarrow Q_Z,
\qquad
B_Z\in\overline{\mathcal P}.
]

Write its kernel as

[
0\longrightarrow K_Z
\longrightarrow B_Z
\longrightarrow Q_Z
\longrightarrow0.
\tag{2.1}
]

Suppose that, after discarding summands already in (\overline{\mathcal P}), the new part of (K_Z) is one indecomposable (L_Z). Since all ambient projectives are in (\overline{\mathcal P}), (L_Z) is nonprojective. Therefore

[
Y_Z=\tau L_Z
]

is defined and is noninjective.

If

[
Y_Z\notin R,
]

define

[
R'
==

(R\setminus{Z})\cup{Y_Z}.
\tag{2.2}
]

Then, formally,

[
\boxed{
\mathcal P_{R'}
===============

\operatorname{add}
\left(
\overline{\mathcal P}\cup{L_Z}
\right).
}
\tag{2.3}
]

Thus the projective exchange is

[
\boxed{Q_Z\rightsquigarrow L_Z.}
\tag{2.4}
]

This is the correct version of the earlier exchange

[
Z\rightsquigarrow\tau L.
]

The object (Z) is not chosen as an arbitrary composition factor of a bad defect. It is determined by an entire minimal approximation block.

---

## 2.1 Block pivots

The same construction should allow a subset

[
\mathbf Z\subseteq R.
]

Put

[
Q_{\mathbf Z}
=============

\bigoplus_{Z\in\mathbf Z}\tau^{-1}Z
]

and approximate (Q_{\mathbf Z}) by the projectives complementary to it:

[
0\longrightarrow K_{\mathbf Z}
\longrightarrow B_{\mathbf Z}
\longrightarrow Q_{\mathbf Z}
\longrightarrow0.
\tag{2.5}
]

If the new basic indecomposable support of (K_{\mathbf Z}) is

[
{L_1,\ldots,L_r},
\qquad
r=|\mathbf Z|,
]

then the balanced target is

[
\mathbf Y
=========

{\tau L_1,\ldots,\tau L_r},
]

and

[
R'
==

(R\setminus\mathbf Z)\cup\mathbf Y.
\tag{2.6}
]

This is a balanced block pivot. It preserves (|R|) automatically.

The one-object move above is the case (r=1). Overlapping one-object pivots should naturally combine into a block pivot.

---

# 3. A counterexample to simple AR sliding

Consider the commutative-diamond algebra

[
\xymatrix{
&1\ar[dr]^\beta&\
0\ar[ur]^\alpha\ar[dr]*\gamma&&3\
&2\ar[ur]*\delta&
}
\qquad
\beta\alpha=\delta\gamma.
\tag{3.1}
]

Write (M_{S}) for the thin module supported on a connected subset (S). The relevant indecomposables include

[
M_{012},\qquad M_{123},\qquad M_{0123}.
]

The ambient injectives are

[
S_0,\ M_{01},\ M_{02},\ M_{0123},
]

and the ambient projectives are

[
M_{0123},\ M_{13},\ M_{23},\ S_3.
]

Part of the AR translation is

[
\tau S_0=M_{012},
\qquad
\tau M_{012}=M_{123},
\qquad
\tau M_{123}=S_3.
\tag{3.2}
]

Take

[
R={M_{012}}.
]

Then

[
\mathcal I_R
============

\operatorname{add}
{S_0,M_{01},M_{02},M_{0123},M_{012}}
]

is quotient-closed. Thus (R) is a valid quotient-boundary point.

Its relative projectives are

[
\mathcal P_R
============

\operatorname{add}
{M_{0123},M_{13},M_{23},S_3,S_0}.
]

They are not submodule-closed, since

[
M_{123}\hookrightarrow M_{0123}
]

and (M_{123}\notin\mathcal P_R).

### The tempting adjacent slide fails

The adjacent AR slide would be

[
{M_{012}}\longmapsto{M_{123}}.
]

For (R_1={M_{123}}), the relative projectives are

[
\operatorname{Proj}\mathcal B\cup{M_{012}}.
]

The minimal relative-projective epimorphism onto (S_0) is

[
M_{012}\twoheadrightarrow S_0,
]

whose kernel is

[
S_1\oplus S_2.
]

Neither (S_1) nor (S_2) is relatively projective. Hence, by Proposition 1.1,

[
R_1\notin\mathfrak H(\mathcal B).
]

So an individual simple-defect slide exits the hereditary locus.

### The long pivot works

Remove the relative projective

[
Q=\tau^{-1}M_{012}=S_0.
]

Its minimal approximation by the remaining relative projectives is

[
M_{0123}\twoheadrightarrow S_0,
]

with kernel (M_{123}):

[
0\longrightarrow M_{123}
\longrightarrow M_{0123}
\longrightarrow S_0
\longrightarrow0.
\tag{3.3}
]

Consequently,

[
Y=\tau M_{123}=S_3,
]

and the long pivot is

[
\boxed{{M_{012}}\longmapsto{S_3}.}
\tag{3.4}
]

The new relative projectives are

[
\operatorname{add}
{M_{0123},M_{13},M_{23},S_3,M_{123}},
]

which are submodule-closed.

Thus a single long pivot passes directly from the quotient-boundary point to the submodule-boundary point, skipping the nonhereditary intermediate exact structure.

This corrects the previous suggestion that heredity should be preserved by successive simple HRS or AR slides.

---

# 4. Reversible long pivots are monotone

Put

[
\mathcal F_R=\operatorname{Fac}(\mathcal I_R),
\qquad
\mathcal S_R=\operatorname{Sub}(\mathcal P_R).
\tag{4.1}
]

Suppose (R\rightsquigarrow R') is a long pivot as above, both (R,R') are hereditary, and the removed injective-boundary object is recovered as a quotient on the new side:

[
Z\in\mathcal F_{R'}.
\tag{4.2}
]

For a block pivot, require every (Z\in\mathbf Z) to belong to (\mathcal F_{R'}).

## Proposition 4.1: Hull monotonicity

For a reversible long pivot,

[
\boxed{
\mathcal F_R\subseteq\mathcal F_{R'},
}
\tag{4.3}
]

and

[
\boxed{
\mathcal S_{R'}\subseteq\mathcal S_R.
}
\tag{4.4}
]

### Proof

Every generator of (\mathcal I_R), except (Z), is already in (\mathcal I_{R'}). The remaining generator (Z) is, by (4.2), a quotient of an object of (\operatorname{add}\mathcal I_{R'}). Hence every object quotient-generated by (\mathcal I_R) is quotient-generated by (\mathcal I_{R'}).

On the projective side, every new projective is either common to both structures or is a summand of (K_Z). But

[
K_Z\hookrightarrow B_Z,
\qquad
B_Z\in\operatorname{add}\mathcal P_R.
]

Thus every new relative projective is submodule-generated by (\mathcal P_R). Consequently every submodule of a sum of new projectives is a submodule of a sum of old projectives. ∎

This gives a natural direction:

[
\text{quotient hull grows},\qquad
\text{submodule hull shrinks}.
]

A pivot is **reduced** when at least one inclusion in (4.3)–(4.4) is strict.

Then the pair

[
\lambda(R)
==========

\left(
|\operatorname{ind}\mathcal F_R|,
,
n-|\operatorname{ind}\mathcal S_R|
\right)
\tag{4.5}
]

strictly increases coordinatewise along every reduced pivot. Hence reduced pivoting terminates.

---

# 5. The long-pivot mutation graph

Fix (k). Define a directed graph

[
\mathscr G_k(\mathcal B)
]

as follows.

Its vertices are

[
R\in\mathfrak H(\mathcal B),
\qquad
|R|=k.
]

Its directed edges are the reduced reversible balanced block pivots

[
R\rightsquigarrow R'.
]

Every edge preserves (k).

## Proposition 5.1

If (\mathcal I_R) is quotient-closed, then (R) has no incoming pivot.

If (\mathcal P_R) is submodule-closed, then (R) has no outgoing pivot.

### Proof

For an incoming pivot (R_0\rightsquigarrow R), the definition of reversibility requires an object removed from (R_0) but absent from (R) to lie in

[
\operatorname{Fac}\mathcal I_R.
]

If (\mathcal I_R) is quotient-closed, then

[
\operatorname{Fac}\mathcal I_R=\mathcal I_R,
]

which is impossible.

For an outgoing pivot, the new kernel summand (L) lies in

[
\operatorname{Sub}\mathcal P_R\setminus\mathcal P_R.
]

This is impossible when (\mathcal P_R) is submodule-closed. ∎

Thus:

[
\boxed{
\begin{aligned}
\text{quotient-admissible boundary points}
&\subseteq
{\text{sources of }\mathscr G_k},\
\text{submodule-admissible boundary points}
&\subseteq
{\text{sinks of }\mathscr G_k}.
\end{aligned}
}
\tag{5.1}
]

The missing “pivot completeness” assertion is that these inclusions are equalities.

---

# 6. A unique-source/unique-sink theorem would prove OP

The computational evidence suggests the following strengthening.

## Long-pivot USO conjecture

Every weakly connected component of (\mathscr G_k(\mathcal B)) is of one of two kinds:

1. it contains neither a quotient-admissible nor a submodule-admissible point;
2. it contains exactly one quotient-admissible source and exactly one submodule-admissible sink.

“USO” refers to a unique-source/unique-sink orientation.

If this holds, the source and sink in each relevant component give a canonical componentwise correspondence

[
R_Q\longmapsto R_S,
\qquad
|R_Q|=|R_S|=k.
]

Consequently,

[
Q^\partial_{\mathcal B}(q)
==========================

S^\partial_{\mathcal B}(q).
]

The subquotient-hull decomposition then gives

[
R_Q(A,q)=R_S(A,q).
]

This is a genuinely rank-independent route. One proves one mutation theorem for all (k), rather than one coefficient at a time.

---

# 7. Termination plus a two-pivot diamond is enough

There is a standard rewriting argument available.

Assume:

### Pivot completeness

Every hereditary (R) for which (\mathcal P_R) is not submodule-closed has an outgoing reduced pivot.

Dually, every hereditary (R) for which (\mathcal I_R) is not quotient-closed has an incoming reduced pivot.

### Local confluence

Whenever

[
R\rightsquigarrow R_1,
\qquad
R\rightsquigarrow R_2,
]

there is an (R_{12}) such that

[
R_1\rightsquigarrow^{*}R_{12},
\qquad
R_2\rightsquigarrow^{*}R_{12}.
]

Because (\lambda(R)) strictly increases, there are no infinite reduction paths. Termination plus local confluence implies that every (R) has a unique terminal normal form. Pivot completeness identifies the terminal normal forms with the submodule-admissible points.

Applying the transpose construction gives a unique initial normal form, which is quotient-admissible. Thus each component has one source and one sink.

So the global conjecture reduces to:

[
\boxed{
\text{pivot completeness}
+
\text{the two-pivot coordinate diamond}.
}
\tag{7.1}
]

This is much smaller than a coefficient-by-coefficient proof.

---

# 8. Why only two simultaneous pivots matter

Suppose two pivots are supported on disjoint approximation blocks. Then they commute immediately.

Indeed, assume

[
0\longrightarrow L_i
\longrightarrow B_i
\longrightarrow Q_i
\longrightarrow0,
\qquad i=1,2,
]

and (B_1,B_2) lie in the common projective core after deleting (Q_1,Q_2). If the approximation of (Q_1) does not use (Q_2), and conversely, then replacing

[
Q_1,Q_2
]

by

[
L_1,L_2
]

can be done in either order. Both orders give

[
R_{12}
======

\bigl(R\setminus{Z_1,Z_2}\bigr)
\cup
{\tau L_1,\tau L_2}.
]

The only nontrivial case is when the two approximation blocks overlap.

At the linear level, overlapping pivots are governed by a block matrix

[
\mathsf A
=========

\begin{pmatrix}
A_{11}&A_{12}\
A_{21}&A_{22}
\end{pmatrix}.
]

After pivoting (A_{11}), the second block becomes the Schur complement

[
A_{22}-A_{21}A_{11}^{-1}A_{12}.
]

Pivoting in the other order gives the transposed expression. The standard Schur-complement identity says that eliminating the union block is independent of the order:

[
(\mathsf A/A_{11})/
(A_{22}-A_{21}A_{11}^{-1}A_{12})
================================

\mathsf A/{A_{11},A_{22}}.
\tag{8.1}
]

Therefore the **linear** part of confluence is automatic.

The unresolved categorical statement is:

> The common Schur-complement kernel must again be a basic direct sum of actual indecomposable modules, with exactly as many new summands as deleted ones, and the resulting coordinate exact structure must satisfy the relative-syzygy criterion (1.1).

This is the precise two-pivot coordinate lemma.

It is independent of the total number (k) of selected defects.

---

# 9. Stress-test results

I checked the long-pivot graph using the exact relative-syzygy criterion, rather than only AR-arrow data.

## 9.1 An asymmetric Nakayama algebra

For

[
A=
k(0\longrightarrow1\longrightarrow2\longrightarrow3)/
(0\to1\to2),
]

there are eight indecomposables and four noninjective AR indices.

Among the (2^4=16) coordinate exact structures:

[
11
]

are hereditary.

The long-pivot graph has seven components:

* six components contain exactly one quotient-admissible source and exactly one submodule-admissible sink;
* one component contains neither.

The common boundary distribution, indexed by (|R|), is

[
q+2q^2+2q^3+q^4.
]

One nontrivial reduction path is

[
{I_{11},I_{22},I_{23}}
\rightsquigarrow
{I_{11},I_{23},I_{33}}
\rightsquigarrow
{I_{22},I_{23},I_{33}}.
]

The initial point is quotient-admissible and the terminal point is submodule-admissible.

## 9.2 The commutative diamond

Here (|\Omega|=7). Of the (2^7=128) coordinate exact structures,

[
70
]

are hereditary.

The one-object long-pivot graph has 25 weak components:

* 24 contain exactly one quotient-admissible source and exactly one submodule-admissible sink;
* one contains neither.

There are 24 boundary points on each side, with common (|R|)-enumerator

[
q+3q^2+5q^3+6q^4+5q^5+3q^6+q^7.
\tag{9.1}
]

The long pivot

[
{M_{012}}\rightsquigarrow{S_3}
]

is one of the two-vertex components.

These calculations strongly favor the unique-source/unique-sink formulation.

---

# 10. Revised assessment

The earlier active-defect idea had the correct general shape

[
R'
==

(R\setminus{Z})\cup{\tau L},
]

but it was too fine-grained. An arbitrary active simple composition factor is not sufficient, and successive simple AR slides need not preserve heredity.

The correct object is the whole minimal approximation

[
0\longrightarrow K_Z
\longrightarrow B_Z
\longrightarrow\tau^{-1}Z
\longrightarrow0.
]

Its kernel determines the pivot. In defect-language, this moves across an entire indecomposable defect block, not across one simple defect at a time.

The most promising all-rank target is now:

[
\boxed{
\begin{array}{c}
\text{balanced approximation-kernel pivots are complete,}\
\text{strictly terminating, and satisfy the two-pivot coordinate diamond.}
\end{array}
}
]

Once that is established, confluence supplies a unique submodule-normal form for every quotient-admissible point, reverse confluence supplies the inverse, and preservation of (|R|) is built into every balanced pivot. This would prove strong OP directly.
