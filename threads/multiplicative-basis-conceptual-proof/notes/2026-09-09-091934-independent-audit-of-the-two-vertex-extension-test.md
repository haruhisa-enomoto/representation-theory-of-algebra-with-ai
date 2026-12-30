Date: 2026-09-09T09:19:34+09:00
Agent: Codex; audit by independent subagent extension_criterion_audit

Original audit date: 2026-09-09T09:11:19+09:00
Agent: Codex, independent subagent extension_criterion_audit

# Audit of the two-vertex extension test

The construction passes. No mathematical correction is required. The algebra has dimension 11 and is distributive; the endpoints have lengths 10 and 2; U is indecomposable; Ext^1_B(V,U) is two-dimensional; and both endpoint radicals act trivially. The conditional criterion therefore gives the stated exact faithful representation embedding and affine families of length 12n in every characteristic.

I checked `triangular-extension-test.md` directly, using the conditional extension theorem audited in `extension-criterion-audit.md`. The argument below assumes ordinary finite-dimensional module theory and projective resolutions. No representation-type classification or computation is an input. Minimal representation infinity and universal detection are not conclusions of this audit.

## 1. Algebra, conventions, and distributivity

With multiplication in path order, a right module assigns X to vertex 1 and Y to vertex 2. Multiplication by beta gives f:X→Y. The commuting relation says f is R-linear for R=k[t]/(t^4), and the final bridge relation says f(t^3X)=0. Conversely these conditions give all representations of the displayed presentation.

The algebra is the triangular algebra with diagonal entries R,R and bridge bimodule L_3=R/(t^3), with its two R-actions induced by multiplication. Thus its dimension is 4+4+3=11. This description also proves that no additional relation collapses one of the asserted corner basis vectors.

Each of the three nonzero corner bimodules is a single cyclic uniserial R-module. Hence its bimodule submodules form a chain. For any two-sided ideal I, multiplication by the primitive idempotents gives the direct-sum decomposition I=⊕ e_i I e_j. Sums and intersections of ideals are computed separately in these corner components. The ideal lattice therefore embeds as a sublattice of the product of the three chains, which is distributive. This verifies the stated corner argument without a classification theorem.

The full triangular algebra with bridge R has dimension 12. Its bridge subspace kt^3 is a two-sided ideal, and quotienting by it gives B. Inflation along that quotient is exact and fully faithful. Thus the construction also supplies the claimed modules and families for the full triangular algebra over R.

## 2. Restriction on Hom vanishing

The argument at candidate lines 33–41 is correct. If all four vertex spaces are nonzero and f is not onto, a nonzero map coker f→Y' gives a nonzero morphism (0,b). If g is not injective, a nonzero map X→ker g gives a nonzero morphism (a,0). Such maps exist because every nonzero finite R-module has a simple quotient and a simple submodule, and R has only one simple module.

In the remaining case f is onto and g is injective, choose a nonzero h:Y→X'. Then a=hf and b=gh satisfy bf=ga. Both are nonzero, by surjectivity of f and injectivity of g. Hence Hom_B(U,V) cannot vanish when both modules have nonzero spaces at both vertices.

For nonzero endpoints, one-sided vanishing Hom_B(U,V)=0 therefore forces at least one endpoint to be supported at a single vertex. It does not force a simple endpoint.

## 3. The quotient and the complete endomorphism calculation

In X=L_4 a⊕L_2 b, the vectors c=t^2a+tb and tc=t^3a are independent and t^2c=0. Thus K=Rc is L_2. In Y=X/K, the relations are t^3a=0 and tb=−t^2a. Setting d=b+ta gives td=0. The four independent vectors a,ta,t^2a,d identify Y with L_3 a⊕L_1 d. In particular the quotient f kills t^3X, as B requires.

The displayed general endomorphism of X is exhaustive: p is arbitrary modulo t^4 and q,r,s are arbitrary modulo t^2. The image of b in the L_4 summand must belong to t^2L_4, explaining its coefficient t^2r. Direct substitution gives

T(c)=p_0 t^2a+(p_1+r_0)t^3a+s_0 tb.

It lies in K precisely when p_0=s_0. Checking the cyclic generator c suffices for preservation of K. Since f is onto, every endomorphism of U is uniquely determined by such a T, and every such T induces an endomorphism of U. Thus End_B(U) has dimension 4+2+2+2−1=9; no endomorphisms have been omitted.

For an independent locality check, the induced map on X/tX, in the ordered basis a,b, is

[[p_0,0],[q_0,s_0]].

When p_0=s_0=lambda, this is invertible exactly when lambda is nonzero. By Nakayama, the corresponding map of X is then invertible. Since it preserves the finite-dimensional submodule K, it maps K onto itself, so its inverse also preserves K. It is consequently invertible in End_B(U). Conversely an invertible endomorphism of U must induce an invertible map on X/tX. Hence the nonunits are exactly the kernel of the scalar algebra map T↦p_0=s_0. This kernel is an ideal, proving that End_B(U) is local with radical p_0=s_0=0 and residue field k. In particular U is indecomposable.

Substituting b=d−ta and using td=t^3a=0 gives exactly

T_Y(a)=(p_0+(p_1−q_0)t+(p_2−q_1)t^2)a+q_0d,

T_Y(d)=(r_0−s_1+p_1−q_0)t^2a+p_0d.

There is no missing term or sign condition. These are identities in every characteristic.

The lengths of U and V are 6+4=10 and 2. V=(0→L_2) is indecomposable with endomorphism algebra R/(t^2). A morphism U→V has second component b:Y→L_2 satisfying bf=0, so surjectivity of f gives Hom_B(U,V)=0.

This orthogonality is one-sided. In the reverse direction Hom_B(V,U)=Hom_R(L_2,Y), which has dimension 2+1=3. The criterion only requires the verified one-sided vanishing. Its resulting functor is not full, also as follows from the non-brick endomorphism rings.

## 4. Ext and the two endpoint radicals

The right projective at vertex 2 is (0→R). Thus the exact periodic resolution of L_2 over R, whose positive differentials are all multiplication by t^2, becomes a projective resolution of V over B. Applying Hom_B(−,U) gives the complex obtained by applying Hom_R(−,Y). This identifies the extension groups naturally in both variables, including their endpoint actions.

On Y=L_3 a⊕L_1 d,

ker(t^2)=span_k(ta,t^2a,d),

t^2Y=span_k(t^2a).

Consequently E=Ext^1_B(V,U)=span_k([ta],[d]) has dimension two. The quotient endomorphism formulas give

T_Y(ta)=p_0 ta+(p_1−q_0)t^2a,

T_Y(d)=(r_0−s_1+p_1−q_0)t^2a+p_0d.

Both extension classes are therefore multiplied by p_0. In particular the full radical of End_B(U), including every off-diagonal parameter, annihilates E.

The radical of End_B(V)=k[t]/(t^2) is generated by t. Multiplication by t is a chain lift on the periodic resolution because it commutes with all differentials t^2. Precomposition on Hom is multiplication by t on Y. It sends ta to t^2a, which lies in the denominator, and sends d to zero. Thus E rad End_B(V)=0 as well. The quotient required by the criterion is exactly the whole two-dimensional E.

The general theorem now gives an exact faithful representation embedding rep K_2→mod B. Its k[t] subfamily has composition length n(10+2)=12n, and the block construction is affine in the Jordan parameter. Pairwise nonisomorphism and indecomposability follow from the audited representation-embedding argument, so B is representation-infinite.

## 5. Comparison with the simple endpoint

For S_2=(0→L_1), the first two positive differentials of the supported projective resolution are t and t^3. Therefore

Ext^1_B(S_2,U)=ker(t^3:Y→Y)/tY=Y/tY

has basis [a],[d]. The same quotient endomorphism formulas give the action

[a]↦p_0[a]+q_0[d],  [d]↦p_0[d].

For radical endomorphisms p_0=0, every image lies in k[d]. The endomorphism of X given by a↦b and b↦0 preserves K and has q_0=1 and p_0=s_0=0, so this radical image is nonzero and equals k[d]. The source simple has endomorphism ring k and zero radical. It follows that the quotient by the two endpoint radicals is exactly one-dimensional.

Thus the same U fails the two-dimensional quotient condition with V=S_2 and satisfies it with V=(0→L_2). This proves the claimed relevance of the length-two endpoint for this construction. It makes no assertion about other simple-endpoint pairs for B.

## Disposition

No repair is required. For terminology alone, “one-sided Hom vanishing” would make the direction explicit where the candidate says “Hom-orthogonal pair.” All required calculations are valid in characteristic two as well as in other characteristics. This is a positive diagnostic case and a direct proof of representation infinity for B, with no minimality or universal-detection conclusion.

Only this scratch audit report was created. No candidate, canonical file, or data/ output was changed or produced.

Durable proof: [2026-09-09-091934-a-two-vertex-extension-test-with-nonsimple-endpoints.md](2026-09-09-091934-a-two-vertex-extension-test-with-nonsimple-endpoints.md). The candidate received the optional terminology and citation refinements described above; the mathematical argument is unchanged.
