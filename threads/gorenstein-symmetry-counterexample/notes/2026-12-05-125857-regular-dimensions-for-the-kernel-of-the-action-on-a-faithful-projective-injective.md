# The return module given by the kernel of the action on a faithful projective-injective

Date: 2026-12-05T12:58:57+09:00
Agent: Codex
Status: proved/agent

Let L be a finite-dimensional split basic algebra over k, t a primitive idempotent, and P_t=tL. Suppose P_t is faithful and P_t≅D(Lt) as a right L-module, where D denotes the field dual. Put s=dimₖ tLt. Write X=DL, P=D(tL)⊗ₖtL, and take π:P→X to be the bimodule map (φ⊗v)(a)=φ(va). It is onto since its dual is the faithful action L→Endₖ(tL). Let W=ker π. Form the finite-dimensional ordinary algebra

    A = [ L   DL ]
        [ W    L ]

with the indicated bimodule actions and with both off-diagonal products zero. Then its left and right regular injective dimensions have the following common value:

- If s=1, their value is one.
- If s=2 and L has one simple type, their value is zero. If s=2 and L has more than one simple type, their value is one.
- If s>2, both are infinite.

The [faithful projective-injective construction](2026-12-05-125857-primitive-injective-dimensions-and-faithful-projectives-of-the-scalar-input.md) realizes s=2 over a rational algebra in which a different primitive is an omitted simple and its associated right injective has infinite projective dimension. Thus the two-copy replacement can genuinely give both finite regular dimensions even on input with this obstruction. In this construction W has no requirement of embedding in the return space of a branching completion.

## Comparing the evaluations after passing to a kernel

There is a more general formula. Suppose 0→W→P→DL→0 is any exact sequence of L-bimodules for which P is left injective and right projective. At a primitive x, let Y_x=D(Lx). The cone of the natural derived action

    ε_x : D(Wx)⊗ᴸ_L W → Y_x

is isomorphic in the right singularity category to D(Px)⊗_L DL. In particular the cone is perfect if and only if this last module is perfect. This statement concerns the actual action map.

Here are the maps. Resolving D(Wx) gives the two-term right-projective complex Q=[xL→D(Px)] in degrees −1 and zero. The differential is the dual of P x→(DL)x. Tensor the short exact sequence with Q. The middle complex Q⊗P is right-perfect. The connecting map (Q⊗DL)[−1]→Q⊗W is therefore invertible after passing to the singularity category. Its composite with ε_x is, up to sign, the natural projection (Q⊗DL)[−1]→xL⊗DL=Y_x. To see this at the level of complexes, evaluation D(Px)⊗P→Y_x extends evaluation on D(Px)⊗W. On xL⊗P, evaluation after the differential equals multiplication xL⊗P→xL⊗DL; both send u⊗p to the functional a↦u(π(p)a), identifying xL=D((DL)x). These two identities give the composite with the connecting map, including its degree-zero component. The cone of the projection is D(Px)⊗DL, by the two-term triangle. This proves the formula.

## The two endomorphism rings of DW

For the stated P_t, P is projective and injective on both sides and canonically identifies with DP as a bimodule by the trace pairing on Endₖ(tL). Write T=DW. The dual of π gives an exact sequence of bimodules

    0 → L → P → T → 0.

Therefore T has projective dimension at most one on either side and has no positive self-extensions on either side. For degree one, apply Hom(T,−) to the sequence, using Ext¹(T,P)=Ext²(T,L)=0. Write C_xy=dim xLy and n_x=dim tLx=dim xLt, where the latter equality follows from P_t≅D(Lt). On the right the summand xT has presentation by xL→P_t^{n_x}. In particular tL→tP≅P_t^s splits since P_t is right injective, so tT≅P_t^{s−1}. The same arguments on the left give Tt≅(Lt)^{s−1}. If s≥2, P on each side belongs to the additive closure of T. Since L embeds in P, T is faithful on both sides.

For s≥2, the left action L→End_right-L(T) is thus injective. Right self-orthogonality makes the dimension of each Hom between its summands the Euler characteristic of their projective presentations. The pairing between yL and xL is C_xy. Expanding on the two rows n_y[tL]−[yL] and n_x[tL]−[xL] gives

    dim Hom_right-L(yT,xT) = C_xy + (s−2)n_x n_y.

At s=2 the injective action map is therefore an isomorphism. The right action likewise gives Lᵒᵖ≅End_left-L(T). In general, for every x with s≥2, the map Lx→Hom_right-L(xT,T) is injective. It dualizes to the surjection

    D(Wx)⊗_L W → D(Lx).

Here D(Wx)=xT and higher Tor vanishes because its dual is Ext^{>0}_right-L(xT,T)=0. At s=2 this surjection is an isomorphism, by the endomorphism calculation. The corresponding left assertions follow by the same argument applied to the right action.

## Projective dimensions of the injectives of A

Let e,p denote the first and second copies of L. The right injectives D(Ap_x) are the projectives e_x A: the pairing is evaluation on the diagonal and on DL, and the two zero off-diagonal products give the compatible actions. The remaining injective D(Ae_x) has components (D(Lx),D(Wx)), with its p-to-e action the preceding evaluation and its e-to-p action zero.

At s=2 induction from p identifies this injective with xT⊗_L pA. Its two components are the evaluated e-component and xT at p. The projective presentation of xT induces a projective resolution, since Tor₁(xT,W)=0. This gives the bound one. For x=t, xT=P_t is projective, so this injective is projective. For x≠t, the injection xL→P_t^{n_x} cannot split since xL is an indecomposable projective of a different type. Thus xT is not projective. The indecomposable D(Ae_x) cannot be a projective from p, because its restriction to p would then be L-projective. A projective from e is already paired with an injective from p; the e and p simples are distinct since both crossing products vanish. This gives the asserted exact value on the right injectives. On the left the components switch under duality, and the same proof with Tt and the right action gives the same bound and exactness.

For s>2 consider x=t. The projective epimorphism

    (p_t A)^{s−1} → D(Ae_t)

is the identity at p using tT=P_t^{s−1}. At e it is the surjective evaluation onto Y_t≅P_t. Since tW≅P_t^{s−1} (take the dual of Tt), the e-domain is P_t^{(s−1)²}. The kernel as a right L-module splits off this domain because Y_t is projective, and hence is a sum of (s−1)²−1 copies of P_t. Its only support is e. For the right module i_e P_t inflated at e, the projective e_t A has kernel i_p(tDL)≅i_p P_t. In turn p_tA→i_p P_t has kernel i_e(tW)≅(i_e P_t)^{s−1}. Both are projective covers, since the crossing components belong to the radical. Thus Ω²(i_e P_t)≅(i_e P_t)^{s−1} has infinite projective dimension, as does D(Ae_t). The argument for left modules starts at the p-labeled injective and uses the left version of the same surjective evaluation, with Tt and Wt. This proves both infinities.

Finally, if s=1 and x≠t, products (tLx)(xLt) belong to t(rad L)t=0. An isomorphism tL≅D(Lt) is given by a nondegenerate pairing (u,v)↦λ(uv) for some λ on tLt. Thus tLx=0, contradicting faithfulness if such an x exists. Hence L=k. The return W is zero and A is the path algebra of the quiver with two vertices and one arrow; both regular dimensions are one.
