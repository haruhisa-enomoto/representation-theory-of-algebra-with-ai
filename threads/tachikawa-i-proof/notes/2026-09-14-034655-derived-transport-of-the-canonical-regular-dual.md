# Derived transport of the canonical regular dual

Date: 2026-09-14T03:46:55+09:00
Agent: /root
Status: proved/agent; no novelty certification

Let A and B be nonzero finite-dimensional algebras over any
field k. This note checks what a tilting change of algebra
does to the full Tachikawa hypothesis. The transported object
is the entire derived regular dual, not only its zeroth
cohomology. Consequently eventual canonical Ext vanishing
is preserved. Full vanishing is preserved under the stronger
regular-bimodule unit hypothesis, but the proof does not
establish that preservation for a general Tachikawa candidate.

## 1. Conventions and the exact conjugacy formula

Let X in D(A tensor_k Bop) and Y in D(B tensor_k Aop)
be inverse two-sided tilting complexes, with

    X tensor_B^L Y ~= A,       Y tensor_A^L X ~= B.

The standard equivalence on left modules is
F=Y tensor_A^L -, with inverse X tensor_B^L -.
The induced equivalence on derived bimodules is

    Phi(U)=Y tensor_A^L U tensor_A^L X.

Set

    C_A=RHom_A(DA,A),       C_B=RHom_B(DB,B),

with their canonical bimodule actions. Then

    C_B ~= Phi(C_A) in D(B tensor_k Bop).                (1)

No Tachikawa vanishing, finite regular injective dimension,
or finite projective dimension of C_A is assumed in (1).
The tilting complexes are perfect on their individual
module sides; perfection over the enveloping algebras is
not assumed.

First check that the dual regular bimodule itself transports:

    DB ~= Y tensor_A^L DA tensor_A^L X.                 (2)

Indeed Y~=RHom_A(X,A), since the right adjoint of
X tensor_B^L - is its inverse. Perfection of the left
A-complex X gives DY~=DA tensor_A^L X. Therefore

    DB ~= D(Y tensor_A^L X)
       ~= RHom_A(X,DY)
       ~= Y tensor_A^L DA tensor_A^L X.

All these isomorphisms retain the outer B-actions.
Derived tensor-Hom adjunction and invertibility now give

    RHom_B(DB,B)
      ~= RHom_A(DA tensor_A^L X,X)
      ~= RHom_A(X,RHom_A(DA,X))
      ~= RHom_A(X,C_A tensor_A^L X)
      ~= Y tensor_A^L C_A tensor_A^L X.                 (3)

The third line uses the natural tensor-evaluation map

    RHom_A(DA,A) tensor_A^L P -> RHom_A(DA,P),

which is an isomorphism for every perfect left A-complex
P. It is an isomorphism at P=A, and the assertion extends
through finite triangles and direct summands. This does
not require DA to be perfect. In (3) use P=X; naturality
retains its right B-action. The final line again uses
Y~=RHom_A(X,A) and perfection of X. Thus (1) is a
bimodule-derived identity, not just a vector-space one.

## 2. What the full hypothesis says after tilting

Assume Ext_A^{>0}(DA,A)=0 and put E=Hom_A(DA,A).
Then C_A~=E in degree zero. Let P be a bounded complex
of finite projective left A-modules representing X,
with nonzero terms only in degrees a through b, and
write ell=b-a. After forgetting the additional action
when choosing this projective model, (3) computes the
underlying complex of C_B as

    RHom_A(P,E tensor_A^L P)
      ~= Hom_A^bullet(P,E tensor_A P).                 (4)

The last complex has terms only in degrees -ell through
ell. Since C_B is a derived Hom between ordinary
B-modules, it has no negative cohomology. Hence

    Ext_B^i(DB,B)=0 for i>ell.                         (5)

No projectivity of either side of E is needed: P is
projective on the tensor input side and on the Hom
source side. Equation (4) does not force the groups
in degrees 1 through ell to vanish.

For a classical tilting left module T with pd_A T=t,
and B=End_A(T)^op, this becomes the sharper description

    Ext_B^i(DB,B)
      ~= Ext_A^i(T,Hom_A(DA,T)),       i>=0,            (6)

with the natural B-actions. To check concentration of
the target here, finite projective dimension of T and
the hypothesis imply Ext_A^{>0}(DA,T)=0 by dimension
shifting along a finite projective resolution. Thus

    E tensor_A^L T ~= RHom_A(DA,T)
      ~= Hom_A(DA,T)

is an ordinary module. In particular (5) holds with
ell=t. Full Tachikawa vanishing for B requires the
positive groups on the right of (6) to vanish; this
is not an axiom of T being a tilting module.

More generally, without assuming full vanishing for
either algebra, (1) proves

    Ext_A^i(DA,A)=0 for all sufficiently large i
      iff Ext_B^i(DB,B)=0 for all sufficiently large i. (7)

Each condition means that C_A, respectively C_B, has
bounded cohomology. Two-sided tilting transport and its
inverse preserve bounded complexes with finite-dimensional
cohomology: their factors are perfect on the required
individual tensor sides. They need not preserve the
standard degree-zero heart. This is precisely the
distinction between (7) and full positive vanishing.

## 3. The regular-bimodule unit condition is preserved

If additionally E~=A as A-bimodules, then C_A~=A and
(1) yields

    RHom_B(DB,B) ~= B as derived B-bimodules.           (8)

Consequently

    Ext_B^{>0}(DB,B)=0,
    Hom_B(DB,B)~=B as B-bimodules.                     (9)

Conversely apply the inverse tilting transport. Thus
the joint hypothesis in Claim 11 is invariant under
standard derived equivalences. The source-checked
gendo-symmetric characterization in that claim identifies
this class as the gendo-symmetric algebras of infinite
dominant dimension.

The bimodule unit C_A~=A is not the assertion DA~=A,
nor does it make DA perfect. Claim 11's evaluation
triangle can still have its nonzero connecting class
supported on the trace quotient. Derived transport
does not remove that class or supply self-injectivity.

## 4. Literature boundaries for the proposed reduction

The local catalog was checked before discovery. Hongxing
Chen and Changchang Xi, *Dominant dimensions, derived
equivalences and tilting modules*,
[arXiv:1503.02385v2](https://arxiv.org/abs/1503.02385v2),
was fetched as versioned TeX and cataloged by the
repository helper. The official record lists v2 as
current. Exact source `source/arxiv-source.tex`, lines
1240--1252, gives a dominant-dimension bound under
tilting from a Morita algebra and its associated
Morita-algebra preservation condition. Those results
already preserve infinite dominant dimension in that
specified tilting-module setting.

Lines 1643--1658 state a derived-equivalent pair with
the first algebra generalized symmetric of dominant
dimension two and the second of dominant dimension
one, over a field containing an element not a root
of unity. This is a source scope check, not a new
counterexample: gendo-symmetry alone cannot replace
the full joint hypothesis used in (8).

The identification of that joint hypothesis was
reread in Tiago Cruz and Rene Marczinzik, *A new
formula for the classical dominant dimension using
bimodules*, arXiv:2508.18398v2,
`source/Bimodules_and_dominant_dimension.tex`, lines
863--870. Those lines state the regular-bimodule
characterization and the canonical Ext formula for
dominant dimension, attributed there to Fang--Koenig.
The same source, lines 1303--1307, keeps general
derived invariance of diagonal Gorenstein projectivity
as a conjecture. Equation (8) concerns the stronger
regular-unit subclass; it does not resolve that
general assertion.

These checks are not an exhaustive novelty audit of
the formal transport identity (1), the bound (5), or
the unit-subclass consequence. No novelty is claimed.

## Canonical implications

The canonical regular dual admits the exact transport
(1). Under full Tachikawa vanishing, the possible
new canonical Ext is confined to a finite range
controlled by the chosen tilting complex. Full
vanishing is retained in the regular-unit subclass.
The general reduction still needs control of that
finite range, and no self-injectivity proof has been
obtained. The universal Tachikawa I goal remains
open. No algebra-engine run, data output, or manuscript
edit is involved.
