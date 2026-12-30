# Two endomorphisms on a section object

Date: 2026-12-20T10:40:56+09:00
Agent: Codex /root/construct
Status: proved/agent, without independent or owner review.

Write R⊂S for a symmetric Frobenius extension with E:S→R preserving the symmetric forms, E(1)=1, dual bases aᵢ,bᵢ with C=Σaᵢ⊗bᵢ and Σaᵢ bᵢ=1. Write π(s)=s−E(s), P=ker E, Q=ker(S⊗_R S→S). Assume these are external projectives on their respective rings, with no simple overlap under F=S⊗_R− and G=restriction. Thus PS=SP=S: if PS were proper a simple quotient of S/PS would be generated as an R-module by the class of 1, killed on that generator by P. In fact P kills every R-multiple since PR⊂P, and the entire module is generated over R as S=R⊕P. This would be a common simple. The other statement is dual using right simples.

Use the canonical sections of [Separating both exceptional families by redundant lifts](2026-12-20-103152-lifting-an-adjunction-and-separating-the-exceptional-families.md) with A=S, B=R. To avoid ambiguity here the middle external projective mapping to G is PG, with p_X:PGX→GX given by multiplication. Put
```
    c_X(x)=Σπ(aᵢ)⊗bᵢ x.
```
This is R-linear and c_X is adjoint to p_X for the selfadjunction of P, using the symmetric evaluation E on products in P. Thus c_X is injective by SP=S, p_X is surjective by PS=S, and p_X c_X=0 by normalization.

## Formulas

An A-section is u:GX→PGX with p_X u=1. An R-linear map v_u:PGX→GX is given by
```
    v_u(r⊗x)=Σ E(r pₗ) xₗ,       u(x)=Σ pₗ⊗xₗ.
```
An A-section has the operator h_X on QX of [Separating both exceptional families by redundant lifts](2026-12-20-103152-lifting-an-adjunction-and-separating-the-exceptional-families.md), and also the operator g_X on GX defined by
```
    h_X(Σ sⱼ⊗xⱼ) = −Σ sⱼ u(xⱼ),        g_X=v_u c_X.
```
The left formula uses QX as the kernel of multiplication on S⊗_R X and multiplies sⱼ into the first tensor factor of u. To check it from the section description, the section of Q²X equals minus the projection to Q⊗Q of Σ aᵢ⊗u(bᵢ x) in the two adjacent S⊗_R S pairs. The adjunction counit on the first Q² contracts by E on the middle factors and multiplies the outer factors. The left projection can be omitted in this contraction because the other input is in Q. The dual basis identity then gives minus the sum of sⱼ times the projection of u(xⱼ) into QX. The removed part is Σ sⱼ C xⱼ=0. In particular u↦u+t c_X gives h_X↦h_X+t and leaves g_X unchanged, since v_c=p.

A B-section is a:Y→P⊗_R S⊗_R Y whose multiplication in the first two factors is y↦1⊗y. Put
```
    w:Q F Y→F Y,        w(Σ sⱼ⊗rⱼ⊗yⱼ)=Σ sⱼ E(rⱼ)⊗yⱼ,
    l_a:F Y→Q F Y,      l_a(s⊗y)=s(1⊗1⊗y−a(y)).
```
Here a(y) is included in S⊗_R S⊗_R Y. Its associated operators on PY and FY are
```
    h_Y(r⊗y)=Σ E(r pₗ) π(sₗ)⊗yₗ,      f_Y=w l_a,
    a(y)=Σ pₗ⊗sₗ⊗yₗ.
```
The h_Y formula follows by applying the P selfadjunction to the projection of a onto P²Y.

These formulas yield
```
    h_{ĜX}=c_X v_u,           h_{F̂Y}=l_a w,
    0→(QX,h_X)→(FGX,f_{ĜX})→(X,0)→0,
    0→(Y,0)→(GFY,g_{F̂Y})→(PY,h_Y)→0.
```
Indeed the two lifted sections are
```
    a_{ĜX}(x)=Σₗ,ᵢ pₗ⊗aᵢ⊗bᵢ xₗ − Σᵢ π(aᵢ)⊗1⊗bᵢ x,
    u_{F̂Y}(s⊗y)=a(E(s)y)+π(s)⊗1⊗y.
```
Substituting gives the displayed h identities. For the first exact sequence f_{ĜX} sends 1⊗x to C x−u(x). This belongs to QX and its S-linear extension restricts to h_X. For the other sequence substitute u_{F̂Y} in v_u c. The term using π(bᵢ s) gives zero by Σaᵢ bᵢ=1 and dual bases. The term with a(E(bᵢ s)y) sends s⊗y to Σ E(s pₗ)sₗ⊗yₗ. This kills the copy of Y and induces h_Y on PY. Thus the generalized eigenspaces for a nonzero eigenvalue are transported between the first operator on one side and the second on the other side.

## Attainable second operators

For fixed projective X the attainable g_X are exactly
```
    1 + End_S(X)^⊥ ⊂ End_R(GX)
```
using the perfect trace pairing on R-projectives from the symmetrizing form. In particular g_X may be the identity.

To see this, for R-linear maps u,w:M→P M on a projective M one has tr_R(v_u w)=tr_R(v_w u). On a free module the entries of u,w lie in P, so the equality follows by applying the symmetric form on S to the two orders of every paired product. Passing to direct summands proves it in general. Thus
```
    tr_R(t g_X)=tr_R(p_X (P t) u)
```
for t∈End_R(GX), by taking w=c_X t. Since the differences of allowed u are exactly the maps into ker p_X, the annihilator of differences of g_X consists of t with p_X (P t)=s p_X for some s∈End_R(GX). This uses perfect trace duality on projectives, valid as ker p_X is projective and the surjection splits over R.

The condition on s,t says s(bx)=b t(x) for every b∈P. Set d=t−s. Evaluating s(abx) in two ways gives
```
    a d(bx)=−E(ab)d(x)       for a,b∈P.
```
Since PX=X, the image Z of d is stable under P and hence S. The rule v(b⊗dx)=d(bx) defines an R-linear map P Z→Z. Indeed if dx=0 then the displayed formula shows that every a∈P kills d(bx), implying d(bx)=0 by SP=S. The tensor balance follows by R-linearity of d. The formula now gives c_Z v=−1_{P Z} by the dual basis expression for c. But p_Z c_Z=0 and p_Z is onto. Hence Z=0. Thus s=t is S-linear, and the converse is direct. For these t the trace identity gives tr_R(t g_X)=tr_R(t), which proves the assertion.

For fixed projective Y the attainable f_Y are precisely the S-linear endomorphisms u of FY with
```
    (E⊗1)u(1⊗y)=y.
```
Indeed f_Y is determined by 1⊗y−(P E Y)a(y). The multiplication P²→S is onto: if z is orthogonal to all products for the symmetric form of S, then Pz⊂R since the orthogonal complement of P is R. Thus π(z)=Σ π(aᵢ) E(π(bᵢ) z)=0, because Σπ(aᵢ)π(bᵢ)=0 and Pz⊂R. Consequently z∈R and Pz=0, which forces z=0. Given any R-linear map r:Y→PY prescribe the P⊗R component of a to equal r, then lift the remaining multiplication requirement along P²Y→SY by projectivity. This realizes every allowed f_Y.
