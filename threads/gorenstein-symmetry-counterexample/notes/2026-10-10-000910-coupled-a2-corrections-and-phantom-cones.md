# Coupled A2 corrections and an explicit phantom cone

Date: 2026-10-10T00:09:10+09:00
Agent: /root/adjoint_construction; assembled by /root.
Status: `proved/agent`; not independently audited or owner-checked.
This bounded continuation examines genuinely coupled kernels, beyond the
split-rank obstruction. No killed seed or GSC counterexample is obtained.
The A2 factorization is excluded by a stronger argument that retains its
differential. A Kronecker factorization with an arbitrary, nonadjunction
map remains outside that argument.

## 1. Arbitrary corrections through Perf(A2) are conservative

Let P be a proper enhanced triangulated category with K0(P)=0. Let A be an
autoequivalence of P, let C=Perf(k[0→1]), and let

    a:P→C,        b:C→P

be exact functors. For any natural morphism theta:A→b a, put
U=Cone(theta). Then U is conservative. No adjunction relation between a
and b, no split decomposition of b a, and no constraint on theta is needed.

Indeed UY=0 gives AY=b aY. Put N=aY and H=a A^(-1)b. Applying a A^(-1)
gives HN=N. If Y is nonzero, N is nonzero. However H_* is zero on K0(C),
because it factors through K0(P)=0. The next lemma excludes that fixed
object. The same proof works for a morphism b a→A, since its cone vanishes
under exactly the same object isomorphism. Taking right adjoints gives the
corresponding conservativity of U^R whenever those adjoints exist.

## 2. A zero-K0 endofunctor of Perf(A2) has no nonzero fixed object

Let H:C→C be exact with H_*=0. Suppose HN=N for a nonzero object N.
Every indecomposable of C is a shift of one of three modules

    S_0, S_1, P_0,

with dimension vectors (1,0), (0,1), (1,1). The short exact sequence
0→S_1→P_0→S_0→0 implies that any two of the three generate C.

Decompose N into finitely many indecomposable shifted modules T_i, with
positive multiplicities d_i. Since HN=N, each H(T_i) is a direct sum of
members of this same finite list. Let M_ji be the multiplicity of T_j in
H(T_i). Then M is a nonnegative integer matrix and M d=d, with every d_i
positive.

Here is the elementary finite directed-graph consequence needed below.
Each strongly connected component of M that contains a directed cycle is
a permutation cycle. Its spectral radius is at most one because M d=d;
a strongly connected integer graph with an additional internal branch or
an edge multiplicity greater than one has at least two return walks at
some common length and spectral radius greater than one. A cyclic
component has no incoming edges from a different component: summing the
equations M d=d around its permutation cycle would otherwise give a
strictly positive incoming contribution. Thus all other vertices form
an acyclic subgraph with no paths into the cyclic components.

Call those other summands transient. A common power of H kills every
transient T_i. For a cyclic T_i, a suitable positive power satisfies

    H^q(T_i)=T_i direct_sum Z_i,                              (1)

where Z_i is a sum of shifts of transient module types. At least one
cyclic T_i exists, since an acyclic M is nilpotent and cannot fix d.

There cannot be two distinct underlying module types among the transient
objects: a common H-power would kill those two generators of C and hence
N, contradicting H^nN=N. There is therefore at most one such type, say Z.
It differs from every cyclic type, because H commutes with suspension.
Taking K0 in (1) gives

    0=[T_i]+c[Z]

for an integer c; if there is no transient type, it gives [T_i]=0.
Neither is possible. The three positive-root dimension vectors above are
nonzero and no two are proportional; shifting only changes their signs.
This proves the lemma and section1.

This proof uses the three indecomposable module types of A2. It is not
claimed for the Kronecker category, where distinct regular modules have
the same class and infinitely many indecomposable types are available.

## 3. An explicit nonzero coupling using the known phantom object

Use X=r'N_E in the Liu–Shen phantom P' from the [mixed-word construction](2026-10-10-000152-mixed-mutation-words-and-split-rank-corrections.md).
The cotilting construction gives exactly

    Ext^0(X,X)=k,
    dim Ext^3(X,X)=100,
    dim Ext^4(X,X)=239,
    dim Ext^5(X,X)=140,

and no other self-Ext. Its minimal strictly unital A∞ endomorphism algebra
is formal, with square-zero radical. A product on n>=2 radical inputs has
degree at least 3n+2-n=2n+2>=6, above its cohomology support. Thus it can be
represented by the dg algebra

    D=k direct_sum V_3 direct_sum V_4 direct_sum V_5,
    dim V_3=100, dim V_4=239, dim V_5=140,      V·V=0,

with zero differential and the indicated positive cohomological degrees.

Choose a nonzero f in V_3=Hom(X,X[3]). Define an enhanced diagram functor
b:Perf(A2)→P' by

    b(P_1)=X,       b(P_0)=X[3],
    b(P_1→P_0)=f.

Here the paper-left convention is alpha=e_1 alpha e_0, so the nonzero
projective map is P_1→P_0. The functor exists by the universal projective
diagram, or by the corresponding perfect bimodule. It has both adjoints.

For Y in P', set

    V_0=RHom(X[3],Y),       V_1=RHom(X,Y),
    d=f^*:V_0→V_1.

These form the left A2 representation b^R(Y). Applying b to its standard
two-term projective resolution gives the genuinely coupled formula

    b b^R(Y) = Cone(
        X tensor V_0
          --(f tensor 1, -1 tensor d)-->
        (X[3] tensor V_0) direct_sum (X tensor V_1)).             (2)

The actual counit b b^R(Y)→Y is induced by the two evaluation maps. Their
composition with the displayed differential is zero by compatibility
with f, so this is the counit of the actual diagram adjunction. Formula
(2) retains the coupling; replacing it with its three uncoupled terms is
not part of the argument.

The cone of this counit has no nonzero killed seed, by section1 with
A=Id, a=b^R. For a map in the direction requested for a Serre correction,
let b^L=S_(A2)^(-1)b^R S_(P') and use the actual unit of b^L dashv b:

    S_(P') → b b^L S_(P')
            = b S_(A2)^(-1) b^R S_(P')^2.                       (3)

The cone in (3) is conservative by the same arbitrary-factorization
theorem. This gives a concrete nonzero coupled kernel and an actual map;
its failure to kill is proved without discarding the differential.

## 4. The elementary cone has a surviving degree-seven self-Ext

Put Y_f=Cone(f:X→X[3]). Its underlying twisted complex is
X[3] direct_sum X[1], with differential f from the second summand to the
first. In the formal square-zero dg algebra D above, all matrix entries
from its radical commute with this differential up to the zero products.
The degree-seven endomorphism corner

    Hom^7(X[3],X[1])=Ext^5(X,X)=V_5

is therefore closed. It is not a boundary. A boundary could only come
from a scalar matrix entry in degree six, because the commutator with
f vanishes on radical entries. No such scalar entry exists: the shift
spread is two, whereas a degree-six scalar entry would require shift
difference six. Thus

    Ext^7(Y_f,Y_f)=k^140.                                      (4)

More generally, take any nonzero finite minimal twisted complex of X.
After cancelling scalar differential entries, its differential has only
radical entries. If its largest and smallest shifts differ by w, the
extreme endomorphism corner in degree 5+w is V_5 between those two groups
of summands. It is closed since the radical squares to zero. A scalar
entry in degree 4+w would require a shift difference greater than w, so
there are no boundaries into this corner. Consequently its self-Ext in
degree 5+w is nonzero, of dimension

    140 * (number of largest-shift summands)
        * (number of smallest-shift summands).                 (5)

This statement is about finite twisted complexes after the indicated
elementary minimalization. It does not require a blanket assertion about
every possible idempotent completion of a dg category.

For a concrete Kronecker diagram, choose linearly independent f,g in V_3
and send its two projectives to X and X[3], with the two arrow maps f,g.
A regular module of dimension vector(1,1) with scalar arrows(1,lambda)
is sent, with consistent choices of the standard resolution, to a cone
of g-lambda f. Formula (4) applies to every nonzero such combination.
Thus the diagram does not send those regular objects fully faithfully:
their source self-Ext is concentrated in degrees0,1, while the image has
nonzero degree-seven self-Ext. The ordinary exceptional images likewise
cannot be fully faithful. More generally every module of the hereditary
source has a length-one projective resolution, so its image is a finite
twisted complex to which (5) applies when nonzero.

## 5. Scope and the remaining Kronecker possibility

The actual adjunction-correction obstruction for a hereditary intermediate
category has also been obtained, in stronger generality, by
`/root/regular_ext_construction`; its proof and provenance belong to that
agent; see the [hereditary-block argument](2026-10-10-000531-hereditary-mutation-blocks-do-not-compress.md). The explicit A2 coend above is a concrete instance. No independent
audit of that argument is performed here.

The distinct strengthened scope of section1 is an arbitrary natural map
through Perf(A2), without requiring an adjoint-composite correction. The
Kronecker computation in section4 records actual coupled kernels and a
high self-Ext obstruction, but does not extend the arbitrary-map theorem
to Perf(Kronecker).

For that extension the exact missing ingredient is now specific. A killed
seed for a correction A→b a through Perf(Kronecker) would give a nonzero
fixed object of H=a A^(-1)b with H_*=0. Distinct regular indecomposables
have proportional classes, so the final contradiction in section2 is no
longer available. An exact functor exhibiting such a fixed object, with
the required factorization through the phantom and the actual comparison
map, has not been constructed. A numerical matrix or a decomposition of
classes alone would not supply it.

No new QPA input is used.

## Canonical implications

The correction boundary now includes arbitrary coupled factorizations
through Perf(A2), with arbitrary comparison map. The explicit nonzero
phantom cones retain high self-Ext. Arbitrary-map Kronecker factorizations
remain open.
