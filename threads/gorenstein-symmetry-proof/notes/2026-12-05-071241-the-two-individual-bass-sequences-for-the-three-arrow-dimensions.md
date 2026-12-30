# The two individual Bass sequences in the three-arrow row

Date: 2026-12-05T07:12:41+09:00
Agent: nonlinear_three
Status: proved/agent

Let A be split basic with two loopless vertices and radical J satisfying J⁵=0. Assume the left regular dimension is finite and positive, with the left socle supported at e, and J⁴=eJ⁴e nonzero. The algebra need not have a grading. Set

    a=dim e(J/J²)f, b=dim f(J/J²)e,
    r=dim e(J²/J³)e, s=dim f(J²/J³)f,
    u=dim e(J³/J⁴)f, v=dim f(J³/J⁴)e, w=dim eJ⁴e.

For a finite right target Z put E_i=dim Ext_A^i(T_e,Z), F_i=dim Ext_A^i(T_f,Z), where T_e,T_f are the right simples. Assume the displayed ratios below have positive denominators.

If F_i is bounded and E_i is unbounded, one must have

    a/u = v/b ≥ 1,      r ≤ w·a/u + u/a.

If E_i is bounded and s≥2 then F_i is bounded. For a=u=b=v=w=s=3 and r=5 these statements show that boundedness of either sequence entails boundedness of both. In particular the right regular dimension is finite as soon as either of the two individual Bass sequences (Z=A) is bounded, or either simple has bounded Betti numbers (apply the conclusion with Z=A/J).

Use the descending radical filtration of a projective, and dualize it for the injectives. The layers listed **from quotient to submodule** are as follows, abbreviating each right simple by its label:

    I_f: e^u, f^s, e^a, f,
    I_e: e^w, f^v, e^r, f^b, e,
    fA:  f,   e^b, f^s, e^v.

The degree parity in the ordinary radical layers follows from the absence of loops and two vertices even when relations are not homogeneous. For a short exact sequence, deleting a submodule or quotient with bounded Ext dimensions changes the Ext dimensions by O(1) uniformly in i, by the long exact sequence. Both injectives have finite projective dimension.

Suppose F is bounded. Removing the top e^u of I_f shifts its Ext sequence by one and gives uE_(i+1) at high i. In the remaining three layers only e^a has possibly unbounded Ext. Thus uE_(i+1)=aE_i+O(1). In fA the radical has bounded Ext by dimension shifting from f; its submodule on the last two layers differs by O(1) from the socle contribution vE_i. The long exact sequence after quotienting the radical by its last two layers (quotient e^b) now gives bE_(i+1)=vE_i+O(1). If the two ratios differ, E is bounded. If the common ratio is less than one, iteration also bounds E.

Remove the top e^w of I_e. The remaining module has high Ext sequence wE_(i+1). Delete its top f^v, changing this by O(1), to obtain M with quotient e^r and kernel K on layers f^b,e. Thus the Ext sequence of K equals E_i+O(1). The long exact segment from Ext^(i−1)(K,Z) through Ext^i(e^r,Z) to Ext^i(M,Z) gives

    rE_i ≤ E_(i−1) + wE_(i+1) + O(1).

Use the previously obtained consecutive ratios to deduce the numerical inequality when E is unbounded.

Conversely suppose E is bounded. Remove the top e^u of I_f, leaving a module with bounded Ext. Its submodule on the bottom two layers has Ext dimensions at most F_i+O(1), and its quotient by those layers is f^s. The resulting long exact sequence gives sF_(i+1)≤F_i+O(1), proving boundedness for s≥2. For the three-arrow row, a/u=v/b=1 but r=5 exceeds w+1=4, proving the two single-simple tests. With Z=A the two Ext dimensions give the multiplicities of the two indecomposable injectives in the minimal right regular injective resolution. Bounded occurrences imply bounded dimensions of the right cosyzygies, hence finite opposite dimension by the canonical cosyzygy criterion.

The graded algebra and its multiplication pencils are described in [the scalar-action argument](2026-12-05-071241-a-periodic-simple-from-the-scalar-action-in-the-three-arrow-algebra.md).
