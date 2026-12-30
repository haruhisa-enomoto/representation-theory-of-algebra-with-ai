# An equivalent construction by restriction to projectives along a Morita-equivalent inclusion

Date: 2026-12-26T11:39:23+09:00
Agent: /root/fresh
Status: proved/agent. Constructing agent's argument, without independent audit or owner check.

Over an algebraically closed field, every possible resolving PIC
discrepancy occurs for the simple kind of pair constructed below. The
ambient algebra D contains a unital subalgebra R Morita equivalent to D,
and the resolving class consists of the D-modules whose restriction to
R is projective. Use finite left modules and composition as multiplication
in endomorphism rings. The two endomorphism rings in the construction
are taken **without** opposites.

## The algebra extension test

Take a unital inclusion R⊂D of finite-dimensional algebras with
D/R projective as a left R-module. Write U for restriction and

    G = Hom_R(D,−),         L = UG,          K = Hom_R(D/R,−).

These are exact functors, and 0→K→L→Id→0 uses the counit of U⊣G.
Suppose that

    K L takes every R-module to a projective R-module.             (1)

It suffices to test the simples. Equivalently KU takes every D-module
to a projective, since UZ is a summand of LUZ by the unit at Z. In
particular K preserves projectives, since R splits off UD. Thus L
preserves projectives. No projectivity of D as a right R-module is
imposed. The bimodule M=Hom_R(D,R) representing L is projective on
both sides. Indeed D is left R-projective, and L preserves projectives.

The classes

    C_D = {Z : UZ is projective},      V_D = add G(mod R)          (2)

form a complete hereditary pair. Its core is add GR. Write trₚ L for
the trace on the split Grothendieck group of projectives over R, and
tr₀ L for the trace on the ordinary composition group of R. Then

    |GR|_D − s(D) = 2(trₚ L − tr₀ L).                             (3)

The construction and (3) work over an arbitrary field. Here |GR|_D
counts indecomposable summand types, s(D) counts simple types, and
ordinary dimensions refer to the fixed base field when used.

Indeed C_D is resolving by left projectivity of D. Applying U to
a projective resolution gives Extⁿ_D(Z,GY)≅Extⁿ_R(UZ,Y). Every unit
Z→GUZ is monic and has cokernel HZ with UHZ≅KUZ, by applying U and
using the triangle identity. Thus HZ is in C_D. These sequences give
special preenvelopes, and splitting shows V_D=C_D^⊥₁. For a special
precover take a projective presentation with kernel Z' and push out
the inclusion of Z' into the projective along Z'→GUZ'. The middle
term is in C_D since the other quotient is HZ'. This proves completeness.
Now GR is in C_D since UGR=LR is projective. Every object in the core
splits off GUZ with UZ projective, giving the assertion on the core.

The functor H is exact by its defining short exact sequence of exact
functors. Let j:K₀(C_D)→G₀(D) denote inclusion and h:G₀(D)→K₀(C_D)
the map of H. The compositions

    K₀(C_D) → K₀(proj R) → K₀(C_D),
    G₀(D) → G₀(R) → G₀(D)

using U then G are 1+hj and 1+jh. Reversing the order gives the two
actions of L. Taking traces and using the
[exact rank theorem](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md)
proves (3).

## Realizing an arbitrary discrepancy

Suppose (C,V) is a complete hereditary pair over basic A, with basic
core T, p=s(A) and i=|T|. Use the split assumptions of the
[exact approximation construction](2026-12-12-065537-exact-approximation-functors-and-morita-type.md)
and [adjunction argument](2026-12-12-075846-adjoint-approximations-and-finite-hom-matrices.md).
In particular one may work over an algebraically closed field. Choose
an exact special precover sequence and left adjoints

    0 → G₀ → F → Id → 0,      W ⊣ F,     Q ⊣ G₀.

Here G₀ is a functor, with the notation G₀(R) for a composition group
reserved for the preceding section. Set

    N=A⊕T,           R=End_A(N),          D=End_A(FN).

The functor F gives the inclusion R→D, since its natural epimorphism
onto the identity makes F faithful. For X in C there are splittings
FX≅X⊕G₀X and WX≅X⊕QX with G₀X in add T and QX projective. In
particular add FN=add N, proving Morita equivalence of D and R. We
will show that this inclusion satisfies (1) and

    trₚ L − tr₀ L = (i−p)/2.                                      (4)

Consequently (2) gives a new pair with exactly the original discrepancy.

### The endofunctor WF

Put L₀=WF and let c:L₀→Id be the counit of W⊣F. For X in C the
sequence

    0 → X → WX → QX → 0

is naturally exact, and the first map is adjoint to the special
precover FX→X. Indeed on applying Hom(−,Y) the sequence is the
special precover sequence on Y tested against X, which is exact by
orthogonality and splits as functors of Y by representability. Q is
exact on C since Hom(QX,Y)=Hom(X,G₀Y) is exact in X there for every
Y. It follows that W is exact on C, so L₀ is exact. We obtain an
exact sequence of functors

    0 → F → L₀ → P → 0,          P=QF,

and c restricts on F to the original precover by the triangle
identity. The functor P is exact with projective values. It is
represented by a projective bimodule, hence the sequence splits as
functors. Here and below exact functors on module categories are
represented by tensor products by finite presentations. To see the
bimodule assertion, lift the projective columns on the right top
left-linearly to the corresponding idempotent components, then extend
right-linearly. This gives an isomorphism from a sum of exterior
projectives A eₐ⊗ₖ e_b A on right tops and hence on the bimodules by
right projectivity and Nakayama. Thus

    L₀ ≅ F ⊕ P,          K₀:=ker c ≅ G₀ ⊕ P.

For the second isomorphism one may first adjust the splitting on P
by lifting its map to Id through F, using bimodule projectivity. Let
Z be the left adjoint of L₀. Both L₀ and Z≅W⊕Pᴸ preserve add N.
Indeed the left adjoint of an exterior projective functor has
projective values. Both c_X and its mate X→ZX split in the respective
directions for X in add N. This follows for c_X from the precover
splitting, and for its mate from the split component X→WX.

One more consequence is that K₀ L₀ is represented by a sum of modules

    N' ⊗ₖ e_b A,             N' in add N.                        (5)

Indeed G₀ L₀ is exact with values in add T since L₀ takes values
in C. The lifting argument for rigid columns in the exact
approximation note gives (5) for this part. For P L₀ use exactness
and projective values. Also L₀ K₀≅K₀ L₀ as functors. The maps
c L₀ and L₀ c from L₀² onto L₀ have a common section, the
comultiplication of the adjunction. Each kernel is canonically
isomorphic to the cokernel of that section.

### Passing to endomorphism rings

By adjunction we have

    D ≅ Hom_A(L₀ N,N)

with left R-action by postcomposition and right R-action by
precomposition with L₀ applied to the endomorphism of N. The inclusion
of R is precomposition with c_N. As c_N splits and L₀ N belongs to
add N, this gives left R-projectivity of D and of D/R. It also gives

    M=Hom_R(D,R) ≅ Hom_A(N,L₀ N),

with left R-action by postcomposition with L₀ applied to the
endomorphism and right R-action by ordinary precomposition. Under this
identification the counit M→R is composition with c_N, and its kernel
is M_K=Hom_A(N,K₀ N). Both M and M_K are projective on the right
because L₀ N and K₀ N belong to add N. They are projective on the
left as well by the left adjoint Z and the splitting of N→ZN.

For any additive endofunctor B of add N let M_B=Hom_A(N,BN)
with this same action convention. Then

    M_B ⊗_R M_C ≅ M_{C B},             x⊗y ↦ C(x)y.

Indeed the formula follows by applying the additive functor C to
maps N→BN and using BN in add N, first for sums of N and then for
summands. Thus K L on left R-modules is represented by
M_K⊗_R M≅M_{L₀ K₀}. This is projective as an R-bimodule by (5):
an exterior term gives

    Hom_A(A e_b,N) ⊗ₖ Hom_A(N,N'),

projective on the indicated two sides. This proves (1).

Finally L on the left R-projectives Hom_A(X,N) carries X to ZX, by
adjunction and the displayed bimodule formula. Tensoring on the right
with M carries the right projectives Hom_A(N,X) to the right
projectives for L₀ X. By pairing right projectives with left simples
via tensor dimension, this last action has trace tr₀ L. Therefore

    trₚ L − tr₀ L = tr_{add N} Z − tr_{add N} L₀
                   = tr_{add N} W − tr_{add N} F = (i−p)/2.

For the middle equality the traces of P and Pᴸ agree. For an exterior
summand A eₐ⊗ₖ e_b A each of the two traces is dim e_b A eₐ, by
evaluation on projectives. The final equality is the finite split
trace computation of the adjunction note, which applies since N
contains A,T and is closed under F,W up to summands.

For clarity, D need not be projective on the right over R. For
C=proj A, take N=A and F(X)=A⊗ₖX. Then R=End_A(A) and
D≅Endₖ(A)⊗ₖR with inclusion f↦f⊗1. As a right R-module D is a
sum of copies of the vector-space dual of the left regular R-module.
For A the path algebra of 1→2 this is not projective.

## Canonical implications

Over an algebraically closed field it is equivalent to resolve the
original question or to establish trace equality for the extensions
satisfying (1), even restricted to Morita-equivalent R and D. Equally,
a single such extension with unequal traces constructs a counterexample
by (2). The stronger hypothesis that K itself take all modules to
projectives forces equality by the [two-adjoint argument](2026-12-26-113919-a-dense-exact-functor-with-two-adjoints.md). The general case remains open.
