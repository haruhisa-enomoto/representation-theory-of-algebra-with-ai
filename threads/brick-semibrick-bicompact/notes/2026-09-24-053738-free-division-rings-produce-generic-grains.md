# Free division rings turn nonrigid classes into generic grains

Date: 2026-09-24T05:37:38+09:00
Agent: /root
Status: proved/agent

Let A be a finite-dimensional algebra over an algebraically closed field k,
of arbitrary characteristic. Use left A-modules. Write an integral class as

    gamma = [P_+] - [P_-] in K_0(proj A),

where the finite projectives P_+ and P_- have no common indecomposable
summand. A class is rigid if it is represented by a two-term presilting
complex, equivalently if it belongs to the support tau-tilting g-vector fan.
A grain is an indecomposable pure-injective G with
Ext^1_A(cogen G,G)=0. A generic module is infinite-dimensional,
indecomposable and endofinite.

## The construction and its consequences

**Theorem.** Every nonrigid integral class gamma produces a generic grain
G and a generic brick S, with

    endolength(G) <= dim_k nu P_-,
    endolength(S) <= endolength(G).                            (1)

Neither E-tameness nor generic indecomposability of gamma is required.
There is no restriction on the endomorphism division rings.

More precisely, put I_0=nu P_- and I_1=nu P_+, where nu is the Nakayama
equivalence between finite projectives and finite injectives. Choose a
k-basis h_1,...,h_m of Hom_A(I_0,I_1). Let D be the universal division
ring of fractions of the free algebra k<x_1,...,x_m>; take D=k when m=0.
Define the right D-linear map

    d = sum_j h_j tensor L_(x_j) : I_0 tensor_k D -> I_1 tensor_k D,
    N = ker d,                                               (2)

where L_x is left multiplication by x on D. Then N is endofinite and

    Ext^1_A(Cogen N,N)=0,
    cogen N = F_gamma.                                       (3)

Here Cogen allows submodules of arbitrary products; cogen restricts to
finite-dimensional modules. The numerical torsionfree class F_gamma
consists of finite modules all of whose nonzero submodules have strictly
negative gamma-value. If gamma is nonrigid, at least one indecomposable
summand of N is infinite-dimensional. Such a summand is the G in (1).

Consequently, for every A in the stated scope, the following are equivalent:

1. A is not E-finite: some integral class is outside its g-vector fan.
2. A admits a generic grain.
3. A admits an infinite-dimensional Sigma-pure-injective grain.
4. A admits an infinite-dimensional grain with no dense pp-subgroup chain.

Each condition implies an infinite semibrick and the existence of a generic
brick. A fixed-dimension infinite brick family still follows under
E-tameness, or the individual Euler-class hypothesis in Claim 139.
This theorem does not deduce any of these conditions from brick infinitude.
It therefore does not resolve Demonet's conjecture, the generic-brick
conjecture, or another full campaign target.

## Solving the commutator equations

We first record the property of D that replaces commutative specialization.
For every tuple of k-linear operators b_j:D->D there is a k-linear T:D->D
such that

    b_j = T L_(x_j) - L_(x_j) T       for all j.               (4)

Let R=k<x_1,...,x_m>. It is a free ideal ring. Its universal localization
at all full square matrices is the division ring D. Here a square matrix
is full if it does not factor through a smaller free module.

To prove (4), give V=D direct-sum D the left R-action

    x_j(u,v) = (x_j u + b_j(v), x_j v).

There are no relations to check because R is free. Every matrix in the
localization set acts invertibly on V: relative to its two D-factors its
action is block upper triangular, with the same invertible diagonal matrix
on both. Thus V is a module over R_Sigma=D. The inclusion and projection in

    0 -> D -> V -> D -> 0

are D-linear. This follows either from the universal-localization module
criterion or directly because an R-linear map between local modules
commutes with the inverses of the inverted matrices. The sequence splits
over the division ring. Write a section as v |-> (T(v),v). Its R-linearity
is exactly (4). This argument also proves Ext^1_R(D,D)=0; it does not
assume that D is an injective R-module.

In particular no division by an integer, differential in a scalar
parameter, or characteristic-zero argument is involved.

## Rigidity of the large injective complex

Place the complex

    C = (I_0 tensor D --d--> I_1 tensor D)

in degrees 0 and 1. Both terms are injective A-modules: they are direct
sums of finite injectives, and A is noetherian. Since I_0 and I_1 are
finite-dimensional, every A-linear map between these two terms has a
unique expression

    b = sum_j h_j tensor b_j,       b_j in End_k(D).

Choose T as in (4), and put T_i=Id_(I_i) tensor T. Then

    b = T_1 d - d T_0.

Every degree-one map C->C[1] is therefore null-homotopic. In other words,

    Hom_(K(Inj A))(C,C[1]) = 0.                              (5)

This computation uses all A-linear maps, not just maps commuting with
the right D-action.

Now any map N->I_1 tensor D extends to a map I_0 tensor D->I_1 tensor D,
because the target is injective. Restrict the displayed homotopy formula
to N=ker d. It follows that

    Hom_A(N,I_0 tensor D) -> Hom_A(N,I_1 tensor D)

is surjective. The same holds with a direct sum of copies of N in the
first variable. Products of copies of N are isomorphic, as A-modules, to
direct sums of copies of N: N is finite-dimensional as a right D-space,
so the natural map

    N tensor_D D^J -> N^J

is an isomorphism, and the left D-space D^J has a basis. Finally a map
from a submodule X of N^J to I_1 tensor D extends across X->N^J, again
by injectivity of the target. Consequently

    Hom_A(X,I_0 tensor D) -> Hom_A(X,I_1 tensor D)

is surjective for every X in Cogen N. Apply this also to maps whose
image is contained in im d, using

    0 -> N -> I_0 tensor D -> im d -> 0.

The resulting long exact sequence gives Ext^1_A(X,N)=0. This proves
the first assertion of (3).

The right D-action embeds D^op into End_A(N) when N is nonzero. An
End_A(N)-submodule is therefore a right D-subspace. Hence

    length_(End_A N) N <= dim_D N <= dim_k I_0.                (6)

In particular N is endofinite and thus Sigma-pure-injective. The zero
module causes no exception to the construction or to (3).

## Identifying the numerical torsion pair

For a finite A-module X, applying Hom_A(X,-) to d gives a map of finite
right D-spaces. The usual projective/injective pairing gives

    gamma(X) = dim_D Hom_A(X,I_1 tensor D)
               - dim_D Hom_A(X,I_0 tensor D)
             = dim_D coker Hom_A(X,d) - dim_D Hom_A(X,N).    (7)

Put f=cogen N and t={}^perp N inside mod A. The first assertion of (3)
makes f extension-closed: push out an extension of two members of f along
an embedding of its submodule into a finite sum of N; the pushout splits
and its middle term embeds in a finite sum of N. Thus (t,f) is a torsion
pair in mod A.

If 0!=X belongs to f, then the cokernel term in (7) vanishes and the Hom
term is nonzero. The same holds for every nonzero submodule of X. Hence
f is contained in F_gamma. If Y belongs to t, its Hom term vanishes,
so gamma(Y)>=0. This remains true for every quotient of Y, proving
t is contained in bar T_gamma. The two inclusions between complementary
torsion pairs are equalities. This proves the rest of (3), and also

    (bar T_gamma,F_gamma) = ({}^perp N,cogen N).               (8)

No injective-dimension bound on N as an A-module was used in (7): this
is the Euler difference for a two-term injective complex, not a truncated
Hom/Ext Euler characteristic for an arbitrary module.

## Descent when the underlying module has only finite summand types

We need to distinguish a generic summand from an infinite multiplicity
of a finite module. The following elementary descent lemma does this.

**Lemma.** Let M be a finite A-module and let X be a left A, right D
bimodule of finite right D-dimension. If the underlying A-module X
belongs to Add M, then there is M' in add M such that

    X isomorphic to M' tensor_k D

as an A,D-bimodule.

Replace M by a basic sum of its indecomposable summands, and put
B=End_A(M)^op. Then B is finite-dimensional and B/rad B is a product
of copies of k. The module

    H=Hom_A(M,X)

is a projective left B-module, by the equivalence Add M -> Proj B. It
also has a commuting right D-action and is finite-dimensional over D:
evaluation on a k-basis of M embeds H into a finite sum of X.

Set B_D=B tensor_k D^op. This is an artinian ring with radical
(rad B) tensor D^op and semisimple quotient a product of copies of D^op.
Its simple right modules are induced from the simple right B-modules.
For each such simple L, an induced projective resolution gives

    Tor_1^(B_D)(L tensor_k D^op,H) = Tor_1^B(L,H) = 0.        (9)

Moreover H is finitely generated over B_D because it has finite
D-dimension. The simple-module Tor test therefore makes H projective
over B_D. For completeness, take its finite projective cover and tensor
with B_D/rad B_D. Vanishing in (9) forces the kernel of the cover to
have zero top, so the kernel is zero by Nakayama's lemma.

The finite indecomposable projectives over B_D are precisely the scalar
extensions of those over B. Thus H is the extension of a finite
projective B-module. Applying the evaluation equivalence for Add M
proves the lemma, with all maps respecting the right D-action.

## Nonrigidity forces a generic summand

Every endofinite module is a direct sum of copies of finitely many
indecomposable endofinite modules. Suppose that all the indecomposable
summand types of N are finite-dimensional. Then N belongs to Add M for
a finite A-module M. The lemma yields

    N isomorphic to M' tensor_k D                           (10)

for a finite A-module M'. We show that gamma must then be rigid.

Write a minimal injective copresentation of M' as

    0 -> M' -> J_0 --a--> J_1.

Scalar extension to D is still a minimal injective copresentation in
the category of A,D-bimodules, that is, modules over A tensor_k D^op.
Here is a direct justification of the properties being used. The
modules J_i tensor D are injective over that artinian ring: Ext^1 from
each of its simple modules is the corresponding Ext^1 over A, which
vanishes. The socle is (soc J_i) tensor D. Essentiality of M' in J_0
and of im a in J_1 therefore survives extension. The same assertions
also hold on restriction to A.

The map d kills soc(I_0 tensor D). Indeed, I_0 and I_1 have disjoint
indecomposable injective types, so every h_j kills soc I_0. Consequently
N is essential in I_0 tensor D, which is its injective envelope. Using
(10), uniqueness of injective envelopes identifies I_0 tensor D with
J_0 tensor D. The injective envelope of im d is similarly J_1 tensor D
and is a direct summand of I_1 tensor D. Its complement is Q tensor D
for a finite injective A-module Q: the indecomposable injectives over
A tensor D^op are exactly the extensions of the finite injectives of A.
We obtain an isomorphism of A,D-complexes

    C isomorphic to (J_0 --(a,0)--> J_1 direct-sum Q) tensor D. (11)

Comparison of socle multiplicities over D also gives

    I_0 isomorphic to J_0,
    I_1 isomorphic to J_1 direct-sum Q                        (12)

over A. Let C' be the finite complex in parentheses in (11). As an
A-complex C' is a direct summand of C: choose a k-linear direct-sum
decomposition of D containing k as one summand. Therefore (5) implies
Hom_(K(inj A))(C',C'[1])=0.

Apply nu^(-1), and shift the resulting projective complex into degrees
-1 and 0. It is two-term presilting and, by (12), its class is
[P_+]-[P_-]=gamma. This proves rigidity, as claimed. The case N=0 is
included: then I_0=0 by essentiality and the resulting complex is a
shifted finite injective.

Thus a nonrigid gamma forces an infinite-dimensional indecomposable
endofinite summand G of N. It is pure-injective, and cogen-rigidity
passes to summands by the first assertion of (3). Hence it is a
generic grain.

Its endolength is bounded by that of N. One can see the inequality
without any multiplicity convention: an End_A(G)-stable subspace U
maps to its trace under all maps G->N; intersecting that trace with
the chosen summand G recovers U. Strict chains therefore remain
strict. Together with (6), this proves the first inequality in (1).

Schlegel's generic-grain lemma now gives

    S = soc_(End_A G) G.

This is a generic brick, its endomorphism division ring is
End_A(G)/rad End_A(G), and its endolength is at most that of G. This
proves the second inequality and the theorem.

## Equivalence, checks and source scope

The implication from a generic grain to failure of E-finiteness is
the [endomorphism-length Euler theorem](2026-09-23-203811-endofinite-cogen-rigidity-produces-an-integral-missing-weight.md).
The present construction supplies its converse without E-tameness.
The equivalence with the two chain conditions is the
[pp-subgroup extraction theorem](2026-09-23-205335-scattered-pp-subgroups-in-a-grain-force-generic-extraction.md).
The infinite-semibrick implication is part of the Euler theorem.

The construction has two important distinctions. D is an auxiliary free
division ring; it need not be the endomorphism division ring of G or S.
Also N may be infinite-dimensional even for a rigid gamma. For example,
if m=1, then d=h_1 tensor L_x is isomorphic to h_1 tensor Id, and its
kernel is a scalar extension of the finite kernel of h_1. The descent
argument, rather than the dimension of N alone, is what detects a
generic summand for nonrigid gamma.

The load-bearing literature inputs were checked as follows.

- P. M. Cohn, *Free Ideal Rings and Localization in General Rings*,
  Cambridge University Press, 2006: Corollary 2.5.2 and the following
  paragraph, printed page 135, say that free associative algebras are
  free ideal rings. Theorem 7.5.13(e) and Corollary 7.5.14, printed
  pages 450--451, identify their localization at all full matrices
  with the universal division ring of fractions. Cohn uses "field"
  to include division rings. The Benson original is
  `maths-papers/ci/cohn_pm/free-ideal-rings-and-localization-in-general-rings.pdf`;
  physical PDF pages 159, 474 and 475 were visually checked. Existing
  derivatives are `cohn-free-algebra-fir.txt` and
  `cohn-free-ideal-rings-localization-fields.txt` in
  `references/derived/text/`.
- H. Krause, *The Spectrum of a Module Category*, Habilitationsschrift
  (1997), published in Memoirs of the AMS 149 (2001), no. 707:
  Proposition 6.15 and its proof, printed pages 47--48, give the
  finite list of indecomposable endofinite summand types and
  Sigma-pure-injectivity. Physical PDF pages 51--52 of the Benson copy
  were visually checked against the existing derivative
  `references/derived/text/krause-spectrum-module-category-endofinite.txt`.
- K. Schlegel, *Infinite tau-tilting theory*, arXiv:2606.23297v1,
  `source/preprint.tex`, lines 701--735, lemma `genericbrick`: the
  endomorphism socle of a generic grain is a generic brick with the
  asserted endomorphism ring and endolength bound. This lemma is for
  arbitrary Artin algebras; the later identification of grains and
  bricks requires tameness and is not being used.

The commutator construction, the finite-summand descent argument and
their combination here are agent proofs. No priority claim is made.
No finite computation is used to certify the infinite-module argument.

## Canonical implications

Claim 139 now identifies generic-grain existence with failure of
E-finiteness for all finite-dimensional algebras over algebraically
closed fields, in arbitrary characteristic. Its earlier converse
required a tame nonrigid class; that assumption is removed, and the
endolength bound now applies to any nonrigid class. Every integral
strict numerical torsionfree class also has the explicit endofinite
cogen-rigid realization (2)--(3).

Thus a proof of Demonet's missing-integral-vector conjecture would
also produce a generic brick, through this construction and Schlegel's
endomorphism-socle lemma. For a finite-wall algebra, the missing weight
already established in Claim 137 now produces a generic grain and a
generic brick without E-tameness. E-tameness is still needed there for
the current fixed-dimension family conclusion.

The remaining global existence step is still to obtain a nonrigid
integral class, or equivalently a generic grain, from brick infinitude.
Specializing an arbitrary noncommutative generic brick to finite bricks
also remains open. All eight unrestricted campaign targets remain open.
