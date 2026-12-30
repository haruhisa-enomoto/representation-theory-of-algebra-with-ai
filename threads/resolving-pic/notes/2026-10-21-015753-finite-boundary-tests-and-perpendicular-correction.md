# Finite boundary tests and the failure of finite perpendicular correction

Date: 2026-10-21T01:57:53+09:00
Agent: /root
Constructing agent: /root/nakayama_extension; proof preserved without independent audit.
Status: proved/agent; not independently audited or owner-checked.
Resolving PIC remains open.

This continues claim 25 using its inherited-exact equivalence as input,
without independently auditing that construction:

[the perpendicular-reduction note](2026-10-21-014024-perpendicular-reduction-and-mutation-growth.md).

All modules are finite left modules over Artin algebras. Let A be
self-injective, let (C,V) be a complete hereditary cotorsion pair with
basic core U, and let R be a basic summand of U containing a basic
projective generator P. Put

    B = End_A(R)^op,
    F = Hom_A(R,-),
    Z = {X : Ext_A^{>0}(R,X)=0=Ext_A^{>0}(X,R)}.

The input identifies the inherited exact category Z with Gproj B through
F. It also gives the complete hereditary pair

    (C intersect Z, V intersect Z)

inside Z. The question here is approximation in the ambient finite module
categories, rather than approximation inside Z.

## Ambient approximation finiteness is equivalent on the two sides

**Theorem.** The following are equivalent:

1. Z is contravariantly finite in mod A.
2. Z has weak kernels as an additive category.
3. Gproj B is contravariantly finite in mod B.

Here a weak kernel of f:X->Y is a morphism g:K->X with fg=0
through which every morphism killed by f factors; uniqueness of the
factorization is not required.

**Proof of 1 implies 2.** For a map f:X->Y in Z, form its ordinary
A-module kernel K. A right Z-approximation Z_K->K, followed by K->X,
is a weak kernel.

**Proof of 2 implies 1.** The category of finitely presented
contravariant additive functors on Z is abelian when Z has weak
kernels. This follows directly by taking weak kernels between finite
representables and then forming presentations.

For any finite A-module M choose an injective copresentation

    0 -> M -> I_0 -> I_1.

Since A is self-injective, I_0 and I_1 belong to add P and hence to Z.
Restricting Hom_A(-,-) to Z gives

    Hom_A(-,M)|Z
      = ker[Hom_Z(-,I_0) -> Hom_Z(-,I_1)].

This kernel is finitely presented, hence finitely generated. By Yoneda,
an epimorphism from a finite representable onto it is exactly a right
Z-approximation of M.

**Proof of 2 implies 3.** Let R_s range over the indecomposable summands
of R. The corresponding injective left B-module is

    I_s^B = D Hom_A(R_s,R),

where D is the usual finite-module duality for the Artin base. For X in Z,
tensor-Hom evaluation gives

    Hom_B(FX,I_s^B) ~= D Hom_A(R_s,X).                           (1)

Choose an A-projective presentation

    P_1 -> P_0 -> R_s -> 0.

Dualizing the sequence obtained by Hom_A(-,X), and using projective
Nakayama duality, gives the finite functor presentation

    Hom_Z(-,nu P_1) -> Hom_Z(-,nu P_0)
      -> Hom_B(F-,I_s^B) -> 0.                                 (2)

Here nu P_i=D Hom_A(P_i,A) is an injective A-module. It belongs to Z
because A is self-injective. Thus these restricted injective
B-representables are finitely presented on Z without assuming
approximation finiteness.

For a finite B-module N, choose an injective copresentation
0->N->I_0^B->I_1^B. The functor Hom_B(F-,N) is the kernel of the
corresponding map between the finitely presented functors (2).
Under condition 2 it is finitely presented and in particular finitely
generated. A finite representable epimorphism onto it corresponds to a
map F(Z_0)->N through which all maps from Gproj B factor. This is a
right Gproj B-approximation.

**Proof of 3 implies 1.** Approximate F(M) for an arbitrary finite
A-module M by Gproj B. Every source is F(Z_0), and full faithfulness
of F identifies the approximation map with Z_0->M. Factorization
of maps from F(Z) is exactly factorization of maps from Z. QED.

Thus claim 25's odd-codimension conclusion also gives failure of
contravariant finiteness of Z in mod A, and failure of weak kernels
in Z. The original complete pair does not automatically supply
these weak kernels.

## A finite list of concrete A-module tests

Write G=Gproj B. For an arbitrary finite B-module M, let

    H_M(G_0)=stable Hom_B(G_0,M),       G_0 in G,

where maps through projective B-modules are factored out.

**Lemma.** M has a right G-approximation if and only if H_M is
finitely generated on the stable category of G.

A right approximation gives an epimorphism from a finite stable
representable. Conversely, a finite stable representable epimorphism
is induced by a map G_M->M. Add a projective cover P_M->M.
Every error in a factorization through G_M factors through a projective,
and therefore lifts through P_M. Thus G_M direct-sum P_M->M is an
ordinary right approximation.

**Syzygy invariance.** M has a right G-approximation if and only if
Omega_B M does.

For G_0 in G, the two projective-cover sequences give natural isomorphisms

    stable Hom_B(G_0,M)
      ~= Ext_B^1(G_0,Omega M)
      ~= stable Hom_B(Omega G_0,Omega M).                        (3)

For the first equality, Ext_B^1(G_0,P_M)=0, and maps factoring through
any projective lift through P_M. For the second, any map
Omega G_0->P' to a projective extends across the projective cover
of G_0, since Ext_B^1(G_0,P')=0. These facts identify precisely the
two stable quotients. The syzygy functor is an autoequivalence of
the stable Frobenius category G. Hence finite generation on the
two sides of (3) is equivalent, proving the assertion.

For each simple B-module S_s, choose a minimal projective presentation

    F(R_{s,1}) --F(d_s)--> F(R_{s,0}) -> S_s -> 0,
    R_{s,i} in add R,

and put

    K_s = ker_A d_s.

Left exactness of F gives

    F(K_s)=Omega_B^2 S_s.                                      (4)

Full faithfulness identifies right Z-approximations of K_s with
right G-approximations of F(K_s).

Finally, G is contravariantly finite if every simple B-module has a
right G-approximation. Here is the usual finite-module argument.
Minimal approximations are surjective because G contains the
projectives. Wakamatsu's lemma makes their kernels Ext^1-orthogonal
to G; resolvingness of G and dimension shifting give orthogonality
in every positive degree.

The modules admitting these special approximations are extension
closed. For an extension with endpoints M_1,M_2, use their special
approximations 0->K_i->G_i->M_i->0. Pull the extension back to G_2.
The obstruction to lifting this class to Ext^1(G_2,G_1) lies in
Ext^2(G_2,K_1)=0. The lifted extension has middle term in G and maps
onto the original middle module with kernel an extension of K_1
by K_2. Its kernel remains in G-perpendicular, so it is again a
special approximation. Induction on a composition series finishes.

For completeness, the Wakamatsu step uses only extension closure and
right minimality. Push an extension of a G-object by the kernel out
along its inclusion into the approximation source. The pushout lies
in G and therefore maps back through the approximation. Right
minimality makes the induced endomorphism of the original source
invertible; adjusting by its inverse gives a retraction onto the
kernel and splits the original extension.

Combining these facts yields the finite criterion

    Z cf in mod A
      iff Gproj B cf in mod B
      iff every K_s has a right Z-approximation.                (5)

The test list has s(B)=|R| members. It consists of explicitly defined
ordinary kernels of maps between objects of add R. It does not say
that right Z-approximations of the ordinary A-simples alone suffice;
Z need not be resolving in mod A.

## What the original two special approximations preserve

For any finite A-module X, a special C-precover

    0 -> V_X -> C_X -> X -> 0

satisfies

    C_X in {}^perp R,
    Ext_A^n(R,C_X) ~= Ext_A^n(R,X),       n>=1.                  (6)

The second assertion follows because R belongs to C and V_X belongs
to V, so Ext_A^{>0}(R,V_X)=0. Thus this approximation imposes one
perpendicular condition while preserving every obstruction to the
other one.

Dually, a special V-preenvelope

    0 -> X -> V^X -> C^X -> 0

satisfies

    V^X in R^perp,
    Ext_A^n(V^X,R) ~= Ext_A^n(X,R),       n>=1.                  (7)

Taking a C-precover of V^X gives a source in the core add U; taking
a V-preenvelope of C_X also gives an object of add U. However the
arrows have the wrong directions for replacing X by that core
object. The usual pullback or pushout restores a special approximation
of X and preserves the same obstruction in (6) or (7). Thus
alternation does not by itself impose both conditions.

There is an explicit failure even on targets already in Z. Choose an
indecomposable summand W of U outside add R. A minimal left add R
approximation gives

    0 -> W -> R_0 -> W^+ -> 0.

The inherited Frobenius construction puts W^+ in Z. It does not
belong to C: otherwise W's injectivity in C would split the
sequence and put W in add R. The displayed map R_0->W^+ is a
special C-precover since Ext_A^1(C,W)=0. It cannot be a right
Z-approximation, since the identity of W^+ would have to factor
through it and split it.

## Right add R correction shifts the error without removing it

Let X belong to C. Successively take right add R approximations,
which are epimorphisms because R is a generator:

    K_0=X,
    0 -> K_{m+1} -> R_m -> K_m -> 0.

All K_m belong to C by resolving closure. Selforthogonality of R
and the approximation property give

    Ext_A^i(R,K_m)=0                     for 1<=i<=m,
    Ext_A^{m+j}(R,K_m) ~= Ext_A^j(R,X)   for j>=1.               (8)

Indeed the approximation kills Ext^1 at each step, and all higher
groups shift by one. Since C is contained in {}^perp R, equation
(8) proves the exact termination criterion

    K_m in Z for some finite m
      iff X in Z already.                                     (9)

No bound based on the dimension of End_A(R) or the Loewy length of A
changes (9).

## The distinguished boundary kernel when R=P direct-sum J

Assume now that J is indecomposable and nonprojective and
R=P direct-sum J. Let S_J be the simple B-module at the projective
F(J). Its minimal projective presentation is

    F(R_1) --F(d)--> F(J) -> S_J -> 0.

The image of F(d) is rad_B F(J), equivalently the radical maps from
add R into J. The morphism d:R_1->J is surjective. To see this,
an ambient projective cover P_J->J is a radical map from add R:
no component can be an isomorphism because J is nonprojective.
It factors through d by the projective presentation, so d is onto.

Put K_J=ker_A d. Since R_1 and J belong to C, K_J belongs to C.
The short exact sequence and selforthogonality of R give

    Ext_A^1(R,K_J) ~= S_J as a left B-module,
    Ext_A^n(R,K_J)=0 for n>=2.                                 (10)

In particular K_J is outside Z, with precisely one nonzero degree
of right-perpendicular obstruction.

Take a C-injective inflation

    0 -> K_J -> U_0 --f--> D_1 -> 0,
    U_0 in add U, D_1 in C.

Equation (10), together with Ext_A^{>0}(R,U_0)=0, gives
Ext_A^{>0}(R,D_1)=0. Thus U_0 and D_1 both belong to C intersect Z.

Consequently the following are equivalent:

- S_J has a right Gproj B-approximation;
- K_J has a right Z-approximation;
- the morphism f:U_0->D_1 has a weak kernel in Z;
- the functor

      ker[Hom_Z(-,U_0) -> Hom_Z(-,D_1)]                         (11)

  is finitely generated.

The last functor is exactly Hom_A(-,K_J)|Z. The original category C
supplies the actual kernel K_J, but that kernel is outside Z.
Thus its finite presentation on C does not supply a presentation
on Z.

This gives a particular finite functor-kernel whose existence would
solve the distinguished-simple test. It does not prove that (11)
fails finite generation. Under the odd-codimension hypotheses,
equation (5) and claim 25 prove that at least one boundary kernel
K_s fails. They do not identify K_J as that kernel. The other
boundary kernels cannot currently be discarded.

## The Ext constraints on C are genuinely an infinite family

For each i>=1, the covariant functor

    E_i = Ext_A^i(R,-)|C

is finitely presented. An ambient projective resolution of R stays
in C, and dimension shifting gives a presentation

    Hom_C(P_{i-1},-) -> Hom_C(Omega_A^i R,-) -> E_i -> 0.         (12)

Since C is already left orthogonal to R,

    C intersect Z = {X in C : E_i(X)=0 for every i>=1}.          (13)

This infinite list cannot be replaced by any finite subset of its
members. Apply (8) to K_J and call the resulting objects K_J^(m).
Equations (8) and (10) say exactly

    E_i(K_J^(m)) = 0 for i != m+1,
    E_(m+1)(K_J^(m)) ~= S_J != 0.                              (14)

All these objects belong to C. Thus for every N, an object of C
satisfies the first N constraints but fails the next one. Given
any finite subset of the E_i, choose m+1 outside that subset to
obtain an object satisfying all listed constraints but not (13).

Moreover the short add R-coresolution ending in J gives

    injdim_C K_J^(m) = m+1.

The upper bound uses its m+1-step coresolution by objects of add R,
all injective in C. The nonzero group in (14), with R in C,
gives the lower bound.

The finite presentation of each E_i therefore gives no finite
degree cutoff, even within the fixed contravariantly finite category
C. This is a precise obstruction to the proposed finite-constraint
intersection argument. It does not rule out a different finite
presentation or a new approximation construction that simultaneously
controls all degrees.

## Remaining transfer problem

For R=P direct-sum J, the question has been reduced to |R| ordinary
A-module kernels K_s. The distinguished kernel lies in C and has
the particularly simple error (10). The other kernels can retain
the higher Ext behavior of ambient A-simples.

Original C/V approximations preserve the uncorrected Ext side,
and right add R syzygies move an error to higher degree exactly.
The common-zero description on C is not reducible to finitely
many of its natural finitely presented Ext functors. What is still
needed is finite generation of kernels such as (11), or another
construction of the finitely many right Z-approximations in (5).
No such positive transfer or identification of the necessarily
failing individual boundary kernel is proved here.

## Canonical implications

Claim 25 now identifies ambient approximation finiteness on both sides
with weak kernels and with a finite list of concrete kernel tests. The
original complete pair does not yet supply these approximations. The
Ext-shifting formula and the arbitrarily delayed single-degree witnesses
exclude finite termination of the stated correction and finite-degree
truncation of the natural perpendicular constraints. They do not identify
which boundary kernel fails or settle resolving PIC.
