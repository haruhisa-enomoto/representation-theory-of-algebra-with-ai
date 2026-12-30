# A counterexample forces infinite delooping at a simple of finite grade

Date: 2026-11-18T09:18:20+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Let A be finite-dimensional over any field and n=id(_A A)<∞. The
grade of a finite left module S is the least i≥0 with Ext^i_A(S,A)≠0,
with grade ∞ if all these groups vanish. Its delooping level del S is
the least t≥0 for which Ω^t S is a direct summand of Ω^(t+1)Y in
the stable module category for some finite left Y. Set del S=∞ if
there is no such t.

Suppose id(A_A)=∞. In the minimal left injective resolution of A, let
a be the first degree in which the injective term I^a has infinite
projective dimension. Then there exist two left simples S and T with
the following properties.

- S occurs in soc I^a and its injective envelope B has infinite pd.
  It embeds in a finite module of finite pd and has grade at most a.
- T has a<grade T≤n and del T=∞. It embeds in no finite module
  of finite pd. In particular its injective envelope has infinite pd.

Thus over every field a counterexample needs at least two nonisomorphic
indecomposable left injectives of infinite projective dimension, for
every finite n. In particular, for an algebra with two simple types
any nonzero left injective of finite pd suffices for symmetry in the
presence of finite left self-injective dimension.

## A simple in the first term of infinite projective dimension

In a counterexample n≥2. Hoshino's Theorem A and the remark after it
give existence of a and a≤n−2, as checked in the
[endpoint note](2026-11-18-091012-hoshino-endpoints-and-simple-multiplicities.md).
Write Z_a for the submodule of I^a whose injective envelope it is.
It has finite pd: start from Z_0=A and use the short exact sequences
0→Z_i→I^i→Z_(i+1)→0 with i<a. Pick an indecomposable infinite-pd
summand B=I(S) of I^a. By essentiality, its simple socle S embeds
in Z_a. Applying Hom_A(S,−) to the minimal injective resolution of
A gives zero differentials, so S has grade at most a.

## The last terms of injective resolutions of syzygies of B

For q≥1 set X_q=Ω^q B. Its injective dimension d_q is finite:
B is injective and the projectives in its resolution have injective
dimension at most n. Moreover

    Ext^q_A(B,X_q) ≠ 0,       d_q ≥ q.

Indeed dimension shifting identifies the group with Ext¹_A(Ω^(q−1)B,X_q).
It contains the nonsplit projective-cover sequence because B has
infinite pd. In a minimal injective resolution of X_q, pick a simple
T_q in the socle of the last nonzero term. Then Ext^(d_q)_A(T_q,X_q)≠0.

Every T_q has finite grade. To see this, take any simple U of infinite
grade. All regular Ext from U, including Hom, vanishes on every finite
projective target. It also vanishes in every degree on B: this uses
injectivity in positive degrees and soc B=S of finite grade in degree
zero. Applying Hom_A(U,−) to the projective resolution short exact
sequences for B now gives Ext^i_A(U,X_q)=0 for every i≥0 and q≥1.
Thus U cannot occur in the chosen socle.

Since there are finitely many simple types, some T occurs as T_q for
arbitrarily large q. If del T=t<∞, choose such a q>t. Dimension shifting
and the stable retract defining del T make Ext^(d_q)_A(T,X_q) a summand of

    Ext^(d_q−t)_A(Ω^(t+1)Y,X_q) = Ext^(d_q+1)_A(Y,X_q) = 0.

Indeed the exponent d_q−t is positive, so this Ext functor kills maps
factoring through projectives. This contradicts the choice of T_q.
The argument uses Gélinas's stable-summand test on this particular
sequence of modules of finite injective dimension.

There is also a direct reason that T embeds in no finite-pd left module.
If T⊂M, extend a nonzero map from T into the last injective term of X_q
to a map from M into that term. Every boundary from the preceding term
restricts to zero on T because the differential kills its socle.
Consequently Ext^(d_q)_A(M,X_q)≠0 for an unbounded set of d_q.
No simple occurring in soc I^i with i≤a has this property: for i<a
its injective envelope itself has finite pd, and for i=a it embeds in
Z_a. Hence grade T>a. Taking M=I(T) also shows pd I(T)=∞.

## A sufficient grade condition

Finite right self-injective dimension is equivalent, under the standing
hypothesis, to finite delooping level for every left simple of finite
grade. Necessity follows since a Gorenstein algebra has Gorenstein-projective
n-th syzygies, and these are arbitrarily high syzygies by their complete
resolutions. The converse is the obstruction above. The same equivalence
holds with the condition that every finite-grade simple embeds in a
finite-pd module: in the Gorenstein case its injective envelope has finite
pd, and the simple T supplies the converse.

For a finite-grade simple L let g=grade L. Gélinas proves del L≤g
under the condition

    Ext^p_right-A(Ext^g_left-A(L,A),A)=0  for 0≤p<g.

See V. Gélinas, *The depth, the delooping level and the finitistic
dimension*, section 2.1, proposition on the first non-trivial grade
condition, local v1 source `depth.tex`, lines 913–925. The proposition
uses the Auslander–Bridger spherical filtration; apply it to left
modules by taking the opposite of the algebra in the paper.
[Gélinas, arXiv:2004.04828v1](https://arxiv.org/abs/2004.04828v1).
It follows that symmetry holds if this grade condition is satisfied
at every finite-grade left simple. A simple of infinite grade imposes
no hypothesis in this criterion. In an asymmetric algebra the displayed
Ext is nonzero for some p<grade T for the particular simple T above.
Finite one-sided regular injective dimension alone has not been shown
to imply these grade conditions or finite delooping of T.

For comparison, C. M. Ringel proves del X≤pd M whenever X embeds in
a finite module M, and treats the hypothesis that all simples embed
in finite-pd modules. See sections 2.3–2.4 of
[*The finitistic dimension of a Nakayama algebra*](https://arxiv.org/abs/2008.10044v4).
Here the choice of B ensures the simple of infinite delooping is detected
by regular Ext even when detection has not been assumed for all simples.

## Canonical implications

Claim 82 incorporates the two injectives in all finite left dimensions
and the finite-grade delooping obstruction. Both S and T also satisfy
the individual-target multiplicity conclusion in the endpoint note.
