# The finite-injective corner retains the positive degree

Date: 2026-09-10T15:22:37+09:00
Agent: /root/fresh_arc_route; the actual corner duality was independently proposed by /root
Status: proved/agent; independently checked by the lead and the companion agents named in the evidence below
Scope: basic finite-dimensional algebras over an arbitrary field satisfying the full Auslander condition; no termination theorem

## 1. The precise reduction being tested

Use finite left A-modules and suppose the actual minimal injective resolution of A has pd I^q(A)<=q in every degree. Let T be the basic sum of all finite-pd injective types. HI94 identifies this with the injective types occurring in that resolution and gives finite d=pd_A T. Choose an idempotent e, a sum of primitive representatives, such that

    T=D(eA),       Gamma=eAe,       N={}_Gamma eA_A.

Basicness is a normalization here; no assumption that the simple division rings equal k is used.

The exact corner operation has the following consequences:

1. Restriction X->eX is fully faithful on the finite-pd A-modules, and its derived functor is fully faithful from per(A) into D^b(Gamma-mod).
2. N is a self-orthogonal generator, End_Gamma(N)=A^op, and eT=D Gamma. In particular N satisfies the full ARC condition over Gamma.
3. There are natural, action-preserving isomorphisms

       Ext_Gamma^q(D Gamma,N)=Ext_A^q(T,A)     (q>=0).       (1)

   Both sides are Gamma-A bimodules. When d>0, their degree-d group is nonzero and their groups above d vanish.
4. N is a cogenerator exactly when d=0. If d>0, the generator-cogenerator N direct_sum D Gamma has nonzero self-Ext in degree d. Thus adjoining the injective cogenerator does not supply the self-orthogonality needed for an infinite-dominant-dimension construction.
5. If the original regular resolution does not terminate, e is proper, Gamma is strictly smaller than A, and N has a nonprojective indecomposable ARC summand. Its projective dimension over Gamma is infinite.

The smaller-algebra witness is an instance of the already known universal GNC--ARC mechanism (HI4/64); it is not a new universal implication or a resolution. The discriminator here is (1): the old finite parameter survives unchanged as an actual reverse Ext group. Finite pd over the smaller corner is not a consequence of finite pd_A T.

## 2. The actual corner functor and both actions

The bimodule D(eA) is left A and right Gamma, with

    (a phi gamma)(x)=phi(gamma x a).

There are natural identifications, for every finite left A-module X,

    Hom_A(X,T)=D(eX)=Hom_Gamma(eX,D Gamma).                 (2)

The first Hom has right Gamma-action through its target T. Also eT=D Gamma as Gamma-bimodules.

Every finite-pd module Y has an exact two-term injective copresentation

    0 -> Y -> T_0 -> T_1,       T_i in add(T),              (3)

by HI94. The corner functor is exact. Apply Hom_A(X,-) to (3), and compare it with Hom_Gamma(eX,-) applied to its image. The natural identifications (2), and their summand versions for T_i, identify the two kernels. Therefore

    Hom_A(X,Y) -> Hom_Gamma(eX,eY)                         (4)

is an isomorphism for every X whenever Y has (3). In particular this holds for both X,Y of finite pd. It respects composition, so it gives actual full faithfulness, not a dimension equality. With X=Y=A it yields

    End_Gamma(N)=End_A(_A A)=A^op,

where A acts on N=eA by its actual right multiplication.

Apply e to the entire regular injective resolution of A. Each injective term lies in add(T), hence its image lies in add(D Gamma) and is an injective Gamma-module. We obtain an actual injective resolution

    0 -> N -> eI^0 -> eI^1 -> ... .                        (5)

Equation (4) identifies Hom_Gamma(N,eI^*) with Hom_A(A,I^*). The latter has no positive cohomology. Thus Ext_Gamma^{>0}(N,N)=0.

The exact derived restriction functor sends A to N. It preserves the Hom groups between A and all its shifts: degree zero by (4), positive degrees by the preceding vanishing, and negative degrees because both are modules. Taking finite cones, finite sums, shifts and retracts in source and target proves full faithfulness on per(A). This does not say that its image lies in per(Gamma); N may have infinite Gamma-projective dimension.

Finally N=eA contains eAe=Gamma as a left Gamma direct summand, using eA=eAe direct_sum eA(1-e). Hence N is a generator and its self-orthogonality includes Ext_Gamma^{>0}(N,Gamma)=0.

## 3. The finite degree survives exactly

The modules T and A belong to per(A), and their images are D Gamma and N. Derived full faithfulness therefore gives (1) in every degree. Its naturality in both variables retains the target right A-action and the source-induced left Gamma-action. Explicitly, on a degree-zero map f from T to A, the source action is

    (gamma f)(t)=f(t gamma),

and the target action is (f a)(t)=f(t)a. The corner comparison preserves these two actions. No abstract identification of the underlying vector spaces is substituted for the natural map.

The same result can be checked using actual finite resolutions. Restrict a minimal A-projective resolution of T:

    0 -> P_d -> ... -> P_0 -> T -> 0.

Its exact image is

    0 -> eP_d -> ... -> eP_0 -> D Gamma -> 0,              (6)

with every eP_i in add(N). Since N is self-orthogonal, (6) is an acyclic resolution for computing Hom into N and all of its higher derived functors. Equation (4) identifies its Hom complex with Hom_A(P_*,A), again giving (1).

If d>0, a last nonzero term P_d in a minimal finite projective resolution gives Ext_A^d(T,A)!=0. Indeed the dual differential into Hom_A(P_d,A) has image in its right radical, so its cokernel has nonzero top. All higher Ext vanish by pd_A T=d. Therefore

    Ext_Gamma^d(D Gamma,N)!=0,
    Ext_Gamma^q(D Gamma,N)=0             (q>d).             (7)

This exhibits where the finite projective dimension went. It did not become projectivity of N: it became the length of the finite add(N)-resolution (6), with a nonzero top Ext against N.

To characterize the cogenerator condition, note that N is a cogenerator exactly when D Gamma belongs to add(N). Both D Gamma=eT and N=eA come from finite-pd A-modules. Full faithfulness (4) lifts and reflects the required splittings, so

    D Gamma in add(N)  iff  T in add(A)  iff  d=0.          (8)

For d>0 put G=N direct_sum D Gamma. All its positive self-Ext groups vanish except the possible summand Ext_Gamma^q(D Gamma,N), because N is self-orthogonal and D Gamma is an injective target. Equation (7) makes this summand nonzero at degree d. Thus the usual attempt to obtain a self-orthogonal generator-cogenerator fails at an explicit actual group. At d=0 the original A already has an entirely projective injective resolution; this is precisely the Nakayama stratum, not a proof of its termination.

## 4. Properness gives an actual smaller ARC witness

If e=1, all indecomposable injectives have finite pd. Then pd_A DA is finite, so id(A_A) is finite. Finite right injective dimension bounds right finitistic dimension; the Auslander-stratum equivalence in [HI claim 55](../CLAIMS.md) then gives termination of the regular left injective resolution. Thus nontermination forces e proper.

Since A is basic, the proper corner Gamma has fewer simple types than A and strictly smaller k-dimension. If N were projective over Gamma, it would be a projective generator, and End_Gamma(N)=A^op would be Morita equivalent to Gamma^op. The two algebras would have the same number of simple types, a contradiction. Hence N has a nonprojective indecomposable summand X. Self-orthogonality and Gamma in add(N) give

    Ext_Gamma^{>0}(X,X direct_sum Gamma)=0.

Such an X cannot have finite positive projective dimension: the final minimal projective differential would give nonzero top regular Ext, contradicting this vanishing. It is therefore an actual infinite-pd ARC witness over the smaller algebra.

Nothing above proves the Auslander condition for Gamma, or finite projective dimension of X or N over Gamma. Induction on algebra dimension would need one of those new hypotheses, not just the decrease in dimension. The universal ARC implication is already represented in HI4/64 and is not claimed as a new resolution here.

## 5. The late tilting equivalence loses injectivity

For n>d with C_n nonzero, take the actual canonical tilting module

    V=T direct_sum C_n,
    E=End_A(V),
    F=RHom_A(V,-):D^b(A-mod)->D^b(mod-E).

Repeated summands are harmless; keeping actual C_n makes its coresolution literal. Put P=F(T)=Hom_A(V,T), a projective RIGHT E-module.

The original injective resolution of V begins

    0 -> T direct_sum C_n -> T direct_sum I^n
      -> I^(n+1) -> I^(n+2) -> ... .                        (9)

Every later C_j, j>=n, lies in V-perp: dimension shifting into the actual regular resolution gives

    Ext_A^q(V,C_j)=Ext_A^(q+j)(V,A)=0       (q>0).

Thus F sends (9) to an actual exact coresolution of the regular right E-module E by modules in add(P). Applying Hom_E(-,P) leaves it exact: under the equivalence this is the exact Hom_A(-,T) sequence, with T injective. This is a genuine projective Wakamatsu coresolution retaining the regular initial object. Its connection to the ARC branch is already covered by HI103; it is not an additional termination argument.

The exact injectivity test for its terms explains the obstruction. Write an indecomposable T-summand as I_i=nu_A(Ae_i), where nu_A is the derived Nakayama equivalence from per(A) to K^b(inj A). The tilting equivalence transports nu_A(V_j) to the indecomposable injective E-modules. Therefore

    F(I_i) is E-injective
      iff Ae_i belongs to add(V)
      iff Ae_i belongs to add(T).                          (10)

For the last step, every nonzero summand X of C_n has projective dimension n. Pulling the essential-envelope sequence 0->C_(n-1)->I^(n-1)->C_n->0 back along X gives a nonsplit extension; a splitting would embed X disjoint from the essential submodule C_(n-1). Dimension shifting yields Ext_A^n(X,A)!=0, while pd X<=n by HI94. Thus no such summand is projective when n>0. The criterion follows from full faithfulness of nu_A, so it retains the actual source projective label e_i rather than merely counting summands.

If every F(I_i) were injective, their distinct corresponding projectives Ae_i would all lie in add(T). There are exactly as many such projectives as summands of the basic T. They would exhaust those summands, making T projective. Consequently, if d>0, at least one term type in add(P) is noninjective. The regular coresolution constructed above is then not an injective coresolution. This does not prove that E cannot have some different projective-injective coresolution; it proves that this proposed conversion has lost its load-bearing injectivity premise.

There is also no established transfer of the full Auslander condition to E. Its other indecomposable injectives correspond to the actual complexes nu_A(C_{n,j}). They have H^(-n)=D Ext_A^n(C_{n,j},A)!=0; they are not the original injective modules of A. Their projective dimensions and their occurrence in E's regular injective resolution require a further argument.

## 6. Scope of the obstruction

The input is the full HI94 finite-pd category and its actual canonical stage minima. The tests preserve all of those hypotheses. They show that two plausible reductions do not remove the parameter:

- The corner eAe gives an ARC generator with exact reverse Ext in degree d and no known finite pd over that corner.
- The canonical tilting equivalence makes T projective but does not retain its injectivity when d>0.

No generic tilting-interval counterexample, arbitrary module cut or unrelated bimodule model is being used here. There is no proof that the original resolution terminates, and no constructed counterexample to AGC. The natural corner comparison, both module actions, the top Ext and the tilting injectivity criterion were independently checked by /root/fresh_gsc_route. The lead checked the full argument.

## Canonical implications

HI claim 125 records the action-preserving corner Ext comparison. Neither
corner restriction nor the canonical tilting equivalence removes the
positive degree d. A proof by descent must add a new property of the
smaller corner or control its ARC generator. No unrestricted conjecture
is resolved here, and no publication-novelty claim is made.
