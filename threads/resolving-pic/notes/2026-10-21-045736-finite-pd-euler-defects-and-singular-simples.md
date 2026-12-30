# Finite-pd defects can supply the full relation rank despite singular simples

Date: 2026-10-21T04:57:36+09:00
Agent: /root/nakayama_extension
Status: proved/agent for the stated criteria and explicit example; no
independent audit or owner check. The proposed general finite-enlargement
step at the end remains unproved.

This note takes the
[bounded-complex presentation](2026-10-21-043127-bounded-complex-presentation-and-full-euler-criterion.md)
and [exact-rank formula](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md)
as inputs. It uses the
[canonical-generator obstruction](2026-10-21-043801-canonical-generator-periodic-obstruction.md)
for its explicitly proved monomorphism category, ordinary generator,
proper two-cycle, and one singular quotient simple. It does not audit those
inputs.

## A finite sufficient criterion involving actual projective Euler vectors

Let C⊆mod A be contravariantly finite resolving, with relative injective
cogenerator T. Put p=s(A), i=|T|. Let E=add U⊆C contain the ambient
projectives and ordinarily resolve every object of C. Write n=|U|,
q=n−p, Γ=End_A(U)^op, and let e select the ambient projectives.
Set Σ=Γ/ΓeΓ. Denote the projective Euler relation lattice by R_E.

Suppose there are finite Σ-modules F_1,...,F_q, each of finite
Γ-projective dimension, such that their finite-resolution Euler vectors

v_j=χ_Γ(F_j)∈K_0(proj Γ)≅Z^n

are rationally independent. Then

rank K_0(C)≤p, and consequently i≤p.

Indeed each projective resolution has acyclic e-restriction, so v_j∈R_E.
Thus rank R_E≥q, and the presentation and exact-rank formula give
(p+i)/2=rank K_0(C)≤n−q=p.

This is a statement about projective Euler vectors, not merely the classes
[F_j] in the ordinary module Grothendieck group. The latter can be dependent
while the former are independent, as the example below shows.

For a fixed pair there is the following completely finite sufficient test
for equality. Assume additionally that the ambient composition vectors
of the indecomposable summands of U span Q^p. Let

D:Q^n→G_0(A)⊗Q

send a summand to its ambient composition vector. Every exact-complex
relation lies in ker D, so rank R_E≤n−p=q. Combining the two inequalities
proves rank K_0(C)=p and hence i=p.

Thus two finite rank calculations suffice: p independent ambient composition
vectors, and q independent projective Euler vectors of finite-pd Σ-modules.
No quotient simple is required to have finite projective dimension. Ambient
composition spanning is not automatic; existing finite-type examples in the
thread have smaller composition-image rank.

At the universal level, the one-sided condition without composition spanning
already suffices for PIC. Apply it to C and also to its opposite exact
category, using the established dualizing-exact Morita realization. The first
application gives i≤p and the opposite application gives p≤i. This is a
universal sufficient criterion, not a proof that such finite-pd modules
always exist. No equivalence with universal PIC is asserted here.

## Exact triples supply particularly accessible finite-pd modules

For any conflation 0→X→Y→Z→0 with X,Y,Z∈E, put

F=coker(H(Y)→H(Z)),  H=Hom_A(U,−).

Left exactness gives a finite projective resolution

0→H(X)→H(Y)→H(Z)→F→0.

Moreover eF=0 because the ambient projectives lift against Y→Z. Therefore
F is a Σ-module with pd_Γ F≤2 and Euler vector

χ_Γ(F)=[X]−[Y]+[Z].

Consequently one can implement the preceding criterion using q explicitly
given E-conflations and rational independence of their incidence vectors.
The example below shows that this test can succeed when every quotient
simple has infinite projective dimension. However, restricting to pd≤2
modules is not uniformly weaker than the quotient-simple test for a fixed
E: the [radical-square-zero line family](2026-10-21-045625-long-exact-relations-without-triple-defects.md)
has all quotient simples of finite projective dimension but no nonzero
pd≤2 quotient module. The general finite-pd criterion above does not impose
this degree-two restriction.

## Six independent defects in the periodic example

Retain R=k[t]/(t³), S=R/(t), U=R/(t²), and the notation of the preceding
note. Here E has eight basic summands

D_R,Y_R,Y_S,C₀,Y_U,D_S,B,D_U,

and p=i=2. The following six conflations have all terms in E:

(1) 0→Y_S→Y_U→Y_S→0,
(2) 0→Y_U→Y_R→Y_S→0,
(3) 0→D_S→D_U→D_S→0,
(4) 0→D_U→D_R→D_S→0,
(5) 0→D_S→B→Y_U→0,
(6) 0→D_U→C₀→Y_S→0.

The first four use the usual inclusions into the radicals of U,R and the
corresponding quotient maps. In (5), the source component D_S→B is the
identity S→S and its target component is multiplication by t²:S→R.
The quotient is Y_U. In (6), the source component is the identity U→U
and its target component is multiplication by t:U→R; the quotient is Y_S.
All six are therefore inherited exact conflations over every field.

Their pd≤2 defect modules have projective Euler vectors

v_1=2[Y_S]−[Y_U],
v_2=[Y_U]+[Y_S]−[Y_R],
v_3=2[D_S]−[D_U],
v_4=[D_U]+[D_S]−[D_R],
v_5=[D_S]+[Y_U]−[B],
v_6=[D_U]+[Y_S]−[C₀].

These six vectors generate a primitive rank-six subgroup: successively
eliminate Y_U,Y_R,D_U,D_R,B,C₀. The quotient is freely generated by
[Y_S],[D_S]. Their ambient dimension vectors (0,1),(1,1) are independent,
so the sufficient criterion proves K_0(C)≅Z² directly. This argument does
not use a census of the ten indecomposables or a pre-existing proof of PIC
for this example.

In particular, the canonical E whose quotient-simple test failed already
has enough pd≤2 Σ-modules to recover the exact relation rank. No enlargement
is needed in this example.

## Two finite-pd defects with equal composition factors and unequal Euler vectors

The Cartan matrix of Γ, in the displayed order of E, is the matrix of
Hom dimensions, with source indexing rows and target indexing columns:

    3 0 0 2 0 1 1 2
    3 3 1 3 2 1 3 2
    1 1 1 1 1 1 1 1
    3 1 1 3 1 1 2 2
    2 2 1 2 2 1 2 2
    1 0 0 1 0 1 1 1
    3 2 1 3 2 1 3 2
    2 0 0 2 0 1 1 2.

These entries follow by counting commutative R-module squares. For example,
Hom(D_L,X)≅Hom_R(L,domain X), Hom(Y_L,X)≅Hom_R(L,codomain X), and a map
from B or C₀ is a pair satisfying b(t²)=t²a or b(t)=ta, respectively.
All counts are field independent. Each summand has residue endomorphism
field k, so these dimensions are the usual Cartan entries. The matrix has
rational rank seven.

Let F_5,F_6 be the defects of (5),(6). Multiplication by the Cartan matrix
gives

[F_5]=[F_6]=[S_{Y_S}]+[S_{Y_U}] in G_0(Γ),

where S_X denotes the simple at the summand X. But

v_5−v_6=[Y_U]+[D_S]+[C₀]−[D_U]−[Y_S]−[B]≠0.

Thus two finite-pd Σ-modules with the same composition factors can have
different projective Euler vectors. This difference is a nonzero element
of ker(Cartan)∩R_E. It is also exactly the relation obtained by subtracting
the two E-proper periodic sequences from the preceding note:

0→W→Y_U⊕D_S⊕C₀→A₀→0,
0→A₀→D_U⊕Y_S⊕B→W→0.

Since those sequences remain exact under H, their projective middle terms
have the same class [H(A₀)]+[H(W)] in G_0(Γ). This supplies a direct proof
that v_5−v_6 is in the Cartan kernel, independently of the matrix calculation.
The six projective Euler vectors span rank six; their composition vectors
span only rank five. A criterion retaining only G_0(Γ) coordinates misses
one of the required relations.

## In fact all six quotient simples are singular

The preceding note proves pd S_{Y_S}=∞. The defects of (1), (3), and (5)
have composition factors, respectively,

S_{Y_S}+S_{C₀},  S_{D_S}+S_{Y_S},  S_{Y_U}+S_{Y_S}.

Each has length two and finite projective dimension. The class computations
follow from the displayed Cartan matrix; the simple top is the one indexed
by the final term of the corresponding conflation. The two-out-of-three
property for finite projective dimension in a short exact sequence
therefore implies infinite projective dimension of S_{C₀}, S_{D_S}, and
S_{Y_U}.

The remaining two simples have projective presentations whose second syzygy
is H(W). For B use the sink

D_S⊕Y_R⊕C₀→B,

with source (s,u)↦s+ū and target (s,r,r')↦t²s+r+tr'. Its kernel is W,
as follows by eliminating r and using coordinates (r',s) on the target
kernel. For D_U use the sink

Y_U⊕D_S⊕D_R→D_U,

with source (s,r)↦ts+π(r) and target (v,s,r)↦v+ts+π(r). Its kernel is
again W: write r=−ts+t²b in the domain kernel and identify it with U.

Both maps generate the radical of their represented target projective.
For the first, maps from D_L lift through D_S and maps from Y_L lift through
Y_R. Maps from C₀ are a displayed component. A radical endomorphism of B
has zero source and target multiplication by an element of tR, and factors
through Y_R. These cover all summands of E. For the second, maps from Y_L
lift through Y_U. Maps from D_L into D_U factor through D_S or D_R unless
they are invertible; the same is true of radical endomorphisms of D_U.
A map B→D_U has zero source and factors through Y_U. A map C₀→D_U has
target R→U given by multiplication by b∈U and source multiplication by tb;
lift b to R and factor the square through D_R. This proves the radical
factorization in every case. Therefore the simples at B,D_U have second
syzygy H(W), hence infinite projective dimension.

All six quotient simples thus have infinite projective dimension over every
field, while the six displayed pd≤2 modules already give the full relation
rank. This strict separation uses explicit maps, not just the GF(2) probe.

## The unresolved finite-enlargement issue

One might try to prove a universal pd≤2-defect-spanning theorem by choosing
finitely many exact E-complexes whose Euler vectors generate R_E and
adjoining their cycles. The resulting short exact sequences would indeed
be conflations between objects of a finite additive enlargement.

However, adjoining an object means adjoining all its indecomposable
summands. A tail of an ordinary E-resolution eliminates the class of the
whole cycle, but need not eliminate its summands separately. Resolving each
new summand can introduce further summands; the resolution-length bound
for the original E does not by itself make this closure terminate.
Ordinary resolutions are not known to split under the relevant idempotents.
Consequently no unconditional finite pd≤2-defect enlargement theorem, and
no equivalence of that theorem with PIC, has been proved here.

The proposed Loewy-level repair has a related precise obstruction. For a
minimal special approximation 0→V_Y→C_Y→Y→0 and a summand D of C_Y, the
restriction D→im(D→Y) is special if its kernel D∩V_Y belongs to V. The
right-hand class V is coresolving, which does not supply this intersection
closure. The summand restriction need not inherit the approximation
property merely from minimality of C_Y→Y. No termination measure follows
without an additional lemma.

The only new computational use was a diagnostic on the already selected
GF(2) certificate: Hom dimensions and the six internal sink kernels were
calculated using QPA. The field-independent constructions above supply the
mathematical evidence. No new data/ outputs, census, or independent audit
was produced for this note.

## Canonical implications

The sufficient rank test can use finite-pd quotient modules even when no
quotient simple has finite projective dimension. Their Euler vectors must
be retained in K_0(proj Γ): composition-factor vectors alone can lose an
independent relation. The universal existence of enough such vectors, and
a terminating finite-enlargement construction, remain open.

The proof and example were constructed by /root/nakayama_extension. On
promotion /root qualified the comparison with the pd≤2 restriction using
the complementary line-algebra construction. No independent audit was made.
