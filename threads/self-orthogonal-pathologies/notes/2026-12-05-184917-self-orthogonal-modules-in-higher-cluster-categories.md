# Self-orthogonal modules in higher cluster categories

Date: 2026-12-05T18:49:17+09:00
Agent: Codex (three_preprojective, constructing agent)
Status: proved/agent, without independent audit or owner check

Let A be a finite-dimensional algebra of finite global dimension d over a field. Put D=Dᵇ(mod A), write S for its Serre functor, and put Fₘ=S⁻¹[m]. Right modules and cohomological shifts are used. Let π denote the projection to the additive orbit or, in the Hom-finite examples below, its triangulated hull. An m-rigid family here means that all ordered shifted morphism spaces in degrees 1 through m−1 vanish. Some authors call this (m−1)-rigidity. For every pair of objects in the image one has

    Hom(πX,πY[i]) = ⊕_{r∈ℤ} Hom_D(X,FₘʳY[i]).

This calculation also holds in the hull, because the additive orbit embeds fully faithfully. Serre duality identifies the dual of the summand at r with the summand for (Y,X,m−i) at −r−1. Keller, *On triangulated orbit categories*, arXiv:math/0503240v4, source lines 489–521, 673–713, 838–847. For the identification with the cluster category of the smooth dg Calabi–Yau completion, see Hanihara–Iyama, *Silting correspondences and Calabi–Yau dg algebras*, arXiv:2508.12836v2, correspondence.tex lines 843–857, 919–948. All examples here are split over their ground fields, so the finite-global-dimension algebras are smooth. The purely orbital calculation needs no separability assumption. [Keller](https://arxiv.org/abs/math/0503240v4) · [Hanihara–Iyama](https://arxiv.org/abs/2508.12836v2)

## A bound on the nonzero orbit summands

Suppose m>d, pd X≤p and id Y≤q. For every r≥1,

    Fₘʳ Y ∈ D^{≤q−m−(r−1)(m−d)}.

Indeed S⁻¹Y=RHom_A(DA,Y) has no cohomology above q, and S⁻¹ sends D^{≤b} into D^{≤b+d} by truncation. Applying Hom from a projective resolution of X concentrated in degrees −p through 0 gives

    Hom_D(X,FₘʳY[i]) = 0  if  i+m−q+(r−1)(m−d)>p.

Thus for any family with projective dimensions at most p and injective dimensions at most q, if m≥p+q then the complete answer for 0<i<m is

    Hom(πX,πY[i]) ≅ Extⁱ_A(X,Y) ⊕ D Ext^{m−i}_A(Y,X).

The r=0 and r=−1 summands are precisely the two shown. All r≥1 vanish by the bound and all r≤−2 by its Serre dual. In particular ordinary self-orthogonality gives m-rigidity.

The projection preserves distinct indecomposables under these hypotheses. In degree zero, all negative summands vanish since m>d, and the summands at r≥2 vanish by the strict inequality m>d. For m>p+q all ordinary Hom spaces are unchanged. At m=p+q the only possible extra Hom space has r=1. The projection onto the r=0 morphisms is a functor on this subcategory and its kernel has square zero. Hence it reflects isomorphisms and the endomorphism ring of each lifted indecomposable is local. More precisely, the possible extra space is Extᵖ_A(X,Extᑫ_A(DA,Y)). Truncating FₘY at its top degree −p gives this equality because all lower cohomology contributes beyond pd X.

For d=3, m=5 and p=q=3 the same estimate gives a useful exact borderline. An ordinary self-orthogonal family has zero morphisms in shifts 1 through 4 after projection if and only if

    Hom_A(Ext³_A(DA,Y), D Ext³_A(X,A))=0

for all ordered pairs X,Y. The r=1 term can only occur for i=1, where it is Ext³_A(X,Ext³_A(DA,Y)) by top truncation. All r≥2 vanish and Serre duality accounts for the possible i=4 group at r=−2. For pd X≤3 and any module Z, the dual of Ext³_A(X,Z) is Hom_D(Z,SX[−3]); the target has cohomology in degrees 0 through 3 and its degree-zero part is D Ext³_A(X,A). This gives exactly the displayed criterion.

## Sharpness in global dimension three, even for classical tilting modules

Let H=k(1→2→3) and A=H⊗H⊗H. Use representations in this orientation, taking the opposite path-algebra convention if needed. Denote the interval on a,…,b by I[a,b], let Sᵢ=I[i,i] and Pᵢ=I[i,3]. The tensor resolutions of vertex simples give gl.dim A≤3. The nonzero group Ext³_A(S₁⊗S₁⊗S₁,S₂⊗S₂⊗S₂) proves equality. All statements work over every field.

The H-module U=S₁⊕S₃⊕P₁ is classical tilting. In the resolution 0→P₂→P₁→S₁→0, maps to P₁ extend across the inclusion, and Hom(P₂,S₃)=Hom(P₂,S₁)=0. The other two summands are projective. The resolution also puts the missing P₂ in thick(U).

Fix m∈{3,4,5}, and put h=m−2. Form the classical A-tilting module

    T_h=U^{⊗h}⊗H^{⊗(3−h)}.

Its self-orthogonality follows from the tensor-product Hom complexes. Its summands generate all external products of projectives because their individual factors do so, successively applying the exact derived external product in each variable. Consider its summands

    X=S₁^{⊗h}⊗P₂^{⊗(3−h)},    Y=S₃^{⊗h}⊗P₂^{⊗(3−h)}.

The derived Serre functor for A acts on an external product by the factorwise Serre functors. For H put J=S_H⁻¹[1]. Directly, J(S₃)=S₂ and J(P₂)=I[1,2]. For instance use 0→S₃→I[1,3]→I[1,2]→0 and 0→P₂→I[1,3]→I[1,1]→0, and apply S_H⁻¹ to the injectives. On the first coresolution the resulting injection of P₃ into P₂ has cokernel S₂. On the second the injection of P₃ into P₁ has cokernel I[1,2]. The shift in J puts both cokernels in degree zero.

Thus F₃Y=S₂^{⊗h}⊗I[1,2]^{⊗(3−h)}. Each S₁-to-S₂ factor contributes exactly one copy of k in degree one, and each P₂-to-I[1,2] factor contributes k in degree zero. In particular

    Hom_D(X,FₘY[1]) = Extʰ_A(X,F₃Y) = k.

This direct summand of the orbit Hom makes πT_h fail degree-one rigidity. Taking h=1 gives failure already for a tilting module of projective dimension one. Taking h=3 makes the 5-rigidity criterion above fail in its unique possible positive orbit term.

The hulls in all three examples are Hom-finite. For m=3 one may use the interval calculation J I[a,b]=I[a−1,b−1] if a>1, and J I[1,b]=I[b,3][1]. The first formula follows from the minimal injective coresolution 0→I[a,b]→I[1,b]→I[1,a−1]→0. Successive application gives J⁴I[a,b]=I[a,b][2]. Thus F₃⁴P≅P[6] on each tensor projective. This implies finite orbit support on A and all its shifts, hence on their thick closure in both variables. It also gives nilpotence of the tensor functor with Ext³_A(DA,A): its fourth tensor power over A is H⁰(F₃⁴A)=0 because F₃ is right t-exact. For m>3 the bound m>d gives Hom-finiteness directly and Extᵐ_A(DA,A)=0. Guo, *Cluster tilting objects in generalized higher cluster categories*, arXiv:1005.3564v2, source lines 1521–1544 and 1663–1686, gives the canonical cluster-tilting object under these hypotheses. [Guo](https://arxiv.org/abs/1005.3564v2)

### A single exceptional module can fail the first reduction step

Let C be the path algebra on 1→2→3 and a further arrow 1→3. Put V=S₂ and let W have vector (1,0,1), with the direct arrow acting by the identity. For J_C=S_C⁻¹[1] one has J_C V=W and J_C W=V. Indeed the respective minimal injective coresolutions have terms I₂→I₁ and I₃→I₂. Applying the inverse Serre functor and shifting gives the cokernels of the inclusions P₂→P₁ along the first arrow and P₃→P₂ along the second. These are W and V. The resolution 0→P₃→P₂→V→0 gives Hom(V,V)=k, Ext¹(V,V)=0, Hom(V,W)=0, and Ext¹(V,W)=k.

With m=3,4,5 and h=m−2, put

    A_h=C^{⊗h}⊗H^{⊗(3−h)},      M=V^{⊗h}⊗P₂^{⊗(3−h)}.

Each A_h has global dimension three by the simple tensor resolutions. The module M has endomorphism algebra k and vanishing positive self-extensions. The same factorwise calculations as above give Hom_D(M,FₘM[i])=k precisely when i=1, and zero for all other i. Furthermore J_H²P₂=P₂[1], while J_C²V=V, so Fₘ²M≅M[h+1]. For each integer j the even orbit translate Fₘ^{2j}M=M[j(h+1)] contributes to ordinary orbit endomorphisms only at j=0. The odd translate Fₘ^{2j+1}M=Fₘ M[j(h+1)] contributes in degree zero only if j(h+1)=1, which is impossible. It follows that End(πM)=k, so πM remains indecomposable. In degree one precisely the term r=1 contributes. Thus πM already fails rigidity when the input consists of a single exceptional indecomposable. It cannot serve as the initial rigid object for Calabi–Yau reduction.

For h≥2 Hom-finiteness follows from m>3. For h=1,m=3 the fourth iterate F₃⁴A₁ is the tensor product of J_C⁴C∈D^{≤0} with H[2] twice, hence lies in D^{≤−4}. The fourth tensor power of Ext³_{A₁}(DA₁,A₁) is zero, as above, and Guo's criterion gives Hom-finiteness.

At m=2 the issue arises even for A itself over every algebra of exact global dimension three: the r=1 contribution to Hom(πA,πA[1]) is Ext³_A(DA,A)≠0. In any exact finite global dimension d>0 one has pd_A DA=d. Otherwise an embedding of any M into an injective I with cokernel N would give pd M≤max(pd I,pd N−1)≤d−1. A minimal projective resolution of the right module DA in degree d ends in a nonzero projective. After applying Hom_A(−,A) the preceding differential misses the top of its dual projective because the differential is radical. Hence Extᵈ_A(DA,A)≠0.

Hom-finiteness in dimension three is also a genuine restriction independent of the preceding finite examples. Let K be the two-arrow Kronecker path algebra and take A=K^{⊗3}, which has global dimension three by the simple resolutions. For a projective P at its sink, let V_j=τ_K^{−j}P. All V_j are nonzero ordinary indecomposable preprojectives for all j≥0. This elementary Kronecker fact also follows from the polynomial models (k[s,t]_{a−1}, k[s,t]_a) with arrows multiplication by s,t. Their mesh sequences go from the model with a to two copies of the model with a+1 and then to the model with a+2. In particular F₃ʲ(P^{⊗3})=V_j^{⊗3} remains a nonzero module. Thus Hom(A,F₃ʲ A)≠0 for all j≥0, and the endomorphism space of πA is infinite-dimensional.

## Why the higher-dimensional rigidity does not by itself give a count

Let B be the fixed split complex algebra of global dimension four and L_j (j≥2) the infinite self-orthogonal family from the thread's disk construction. Its members have pd=id=3. For every m≥6 the argument above takes them to a family of infinitely many distinct indecomposables in the Hom-finite m-Calabi–Yau category Cₘ(B), and all shifted morphisms vanish in degrees 1,…,m−1. The endomorphism algebra of the canonical cluster-tilting object πB is B, either by the orbit bounds for the projectives or Guo's tensor algebra formula and Extᵐ_B(DB,B)=0. This object therefore has exactly n(B) indecomposable types. Thus even finite m-rigid families in these categories can be arbitrarily larger than the canonical cluster-tilting object. This conclusion uses the recorded disk theorem at its existing agent evidence level. [Disk theorem and its dependencies](2026-12-05-164951-simultaneous-projective-and-injective-dimension-three-in-the-disk-family.md)

There is a precise intrinsic difference between the canonical objects in global dimensions three and four. For any m>d>0 the least positive j for which Hom(πA,πA[−j])≠0 equals m−d. For r≥1 one has Fₘʳ A∈D^{≤−r(m−d)}. At r=1,j=m−d, its value is Extᵈ_A(DA,A)≠0. The r=0 term vanishes for every j>0, and all r≤−1 terms vanish by duality to the corresponding nonnegative terms at m+j, since A is projective. In particular the first negative self-map in C₆ is at degree −3 for global dimension three and at −2 for the disk example. A theorem using this additional vanishing is not excluded by the rank counterexample.

The natural projection thus fails to take even ordinary tilting modules to rigid objects for m=3,4,5. For m≥6 it preserves rigidity and the summand count, but the count relative to the canonical object fails in general in the same Calabi–Yau dimensions. Neither result decides SOP-001 for global dimension three.
