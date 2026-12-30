# Euler products by submodules with partial sections

Date: 2026-12-29T18:27:01+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

The [Euler product for a path algebra](2026-12-29-182701-finite-euler-products-for-finitely-presented-modules-over-path-algebras.md) has a useful version
for the section construction of [Claims 88–90](../CLAIMS.md).
Here $A,B$ are split basic symmetric over $\mathbb C$, without
semisimple blocks. Use normalized biadjoint $F:B\to A$, $G:A\to B$
as there, with $GF=1\oplus P$, $FG=1\oplus Q$. Use an external
projective $E$ mapping onto $G$ by $p$, with kernel $U$. Denote the
section rings by $R,S$ and the lift and exceptional embeddings by
$\widehat G,\widehat F,\widehat Q,\widehat P$. The finite left
$R$-modules are pairs $(X,u)$ with $u:GX\to EX$ splitting $p_X$.
Underlying modules are projective, and sequences are exact on the
underlying modules. The rings are Morita equivalent to path algebras.
Use their path coordinates, given by projective multiplicities of
the underlying modules. Denote by $P_x$ the sum of ordinary
$A$-projectives of column $x$ and by $s(L)$ the socle column of $L$.
Use $A$ vertex simples $S_i$ and $B$ vertex simples $T_j$.

## Partial sections

A partial section consists of an ordinary $A$-module $L$, a projective
$B$-submodule $N\subseteq GL$, and a map $a:N\to EL$ lifting its
inclusion. Call $D\subseteq L$ admissible if
$$
 a(N\cap GD)\subseteq ED.
$$
Use the induced partial data on submodules and quotients. We require
that all $N\cap GD$ for admissible $D$ are projective. Since they are
then injective as well, the condition persists on the induced
intervals. Indeed the subobjects for the restricted or quotient
datum are just the corresponding intervals of admissible submodules,
by the intersection condition and exactness of $G,E$.


Let $W_L$ denote the representing module for the linear conditions
on ordinary maps to a section
$$
 l:L\to X,\qquad u\,G l|_N=E l\,a.                              \tag{1}
$$
Then $W_L$ is finitely presented and its polynomial is
$$
 Z_{W_L}(t)=
 \int_{L=L_0\supsetneq\cdots\supsetneq L_r}
    (-1)^r\,t^{\sum_{i=0}^{r-1}s(L_i/L_{i+1})}\,d\chi.          \tag{2}
$$
All terms are admissible, including any final term. The length-zero
chain contributes one. In particular, for $N=0$ the answer is
$(1-t)^{\dim L}$ in ordinary composition coordinates. The exponents
on the individual flags need not be additive on their refinements.

## Presentations and kernels

Write $T_0$ for the left adjoint of $U$, and $J(L)$ for the induced
module $R\otimes_A L$ in the original section model. These modules
are finitely generated projectives, exact in $L$. Indeed they represent
$\operatorname{Hom}_A(L,X)$, exact in all sections as the underlying
modules are projective-injective and exact sequences split over $A$.
Exactness in $L$ follows by testing against all sections in the
representable formula. In the quiver model the projective coordinates
of $J(L)$ are $\dim L$, by testing on the vertex simples with
underlying modules $P_{e_i}$.

The difference in (1) takes values in $U X$, so $W_L$ has a presentation
$$
 0\to J(T_0 N)\to J(L)\to W_L\to0.                           \tag{3}
$$
First consider the full datum obtained from a section $(X,u)$ with
$N=GX$. Its representing module is the section itself. The first
map in (3) is injective, since the cokernel on applying Hom to any
section is the usual $\operatorname{Ext}^1$ from $(X,u)$. This assertion
uses the off-diagonal block of a section on an extension split over $A$,
as in Claim 89. More explicitly, the image of the presentation map
is projective by heredity, so its kernel splits off the source. The
off-diagonal calculation on finite targets, or the same calculation
on all targets, identifies the cokernel in Hom with the extension
group, forcing this kernel to be zero. For finite targets the comparison
is one of dimensions, and a nonzero finitely generated projective
is detected by some vertex simple.


For the partial datum embed $L$ into its injective envelope
$P_s$, $s=s(L)$. Extend $a$ to a section on this envelope by taking
any splitting and extending the difference on $N$, which is a
direct summand of $GP_s$. This embeds the first two terms in (3)
into those of the full presentation, proving the remaining injectivity.
In particular
$$
 w(L)=[W_L],\qquad
 w(L)_i=\dim\operatorname{Hom}_A(L,P_{e_i})-
         \dim\operatorname{Hom}_B(N,U P_{e_i})
$$
is additive on admissible intervals. Each admissible $D$ therefore
gives an exact sequence of representing modules with submodule
$W_D$ and quotient $W_{L/D}$ by the presentation diagram.

Use the arrow matrix $h$ of the path model as in the Euler product
note. For a section quotient $W_L\to X$ of vertex dimension $x$,
the corresponding map $l$ has admissible kernel $D$ by (1).
Conversely (1) for a map killing $D$ is exactly the partial condition
for the map out of $L/D$. The kernel $K$ of the quotient has form
$$
 K\simeq W_D\oplus\text{a free module on }w(L/D)+(h-1)x
             \ \text{generators by vertex}.                  \tag{4}
$$
Indeed the presentation of $W_{L/D}$ embeds termwise in that of the
full section. Its map to $X$ is onto. Taking the cokernel of the map
of presentations shows that the kernel of $W_{L/D}\to X$ is projective,
as in the Euler product note. Its class gives the claimed multiplicities.
In particular $\lambda=w(L)+(h-1)s$ is nonnegative by using the
extension to $P_s$ above. That map generates the section since any
section subobject containing $L$ contains an injective envelope.


## Quotients with injective map on the datum

Use the series $H,H_i$ and the variables $z,t$ from the Euler product
note. The Euler series of the quotients in (4) with $D=0$ is
$$
 H_L^{\rm inj}(z)=z^s H^{\lambda}.                           \tag{5}
$$
To prove this we first work with the compactly supported
Hodge–Deligne polynomial and set $q$ equal to the product of its two
variables. We use additivity, multiplicativity for piecewise trivial
fibrations, affine-line value $q$ and specialization to Euler
characteristic at $(1,1)$. See Baraglia and Hekmati,
[Arithmetic of singular character varieties and their E-polynomials](https://arxiv.org/abs/1602.06996v1),
the three properties just after the definition. All divisions below
take place before specialization.

Put $\langle x,y\rangle=x^t(1-h^t)y$, the Euler form
$$
 \dim\operatorname{Hom}_A(P_x,P_y)
    -\dim\operatorname{Hom}_B(GP_x,U P_y)
$$
by the same off-diagonal calculation. For a column $x$ let
$\mathcal A_L(x)$ be the polynomial of all pairs consisting of a
section on $P_x$ and an embedding $l$ as in (1), divided by the
polynomial of $\operatorname{Aut}_A(P_x)$. Write $\mathcal A_0$
for the case of zero datum. The series $H_L^{\rm inj}$ counts
just the generating pairs after division. More precisely, write
$H_L^\circ(x)$ for the Hodge–Deligne polynomial of their quotient
variety. This is framed quiver generation, so stabilizers are trivial
and the division is valid. One may choose a basis by path words on
the framing, and choose the normalized projective generators of
the section by Claim 89, all piecewise algebraically.

Every embedding lies in one orbit. Its stabilizer on $P_{s+v}$
has dimension
$\dim\operatorname{End}_A(P_{s+v})-\dim\operatorname{Hom}_A(L,P_{s+v})$
and is a split unipotent group extended by the vertex general linear
groups of vector $v$, in the sense of having those groups as its
reductive quotient. Indeed one fixes the injective-hull socle pointwise
and all endomorphisms killing $L$ form a linear space. In a decomposition
into this hull and $P_v$, the diagonal block on $P_v$ must be invertible
and its other blocks are affine choices subject only to fixing $L$.
Sections extending (1) form an affine space of dimension
$\dim\operatorname{Hom}_B(GP_{s+v}/N,U P_{s+v})$.


Thus for $c=w(L)^t s-\langle s,s\rangle$ we have
$$
 \mathcal A_L(s+v)
   = q^{c-\langle v,s\rangle} q^{\lambda^t v}\mathcal A_0(v).
$$
In fact $\mathcal A_0(v)=q^{-\langle v,v\rangle+v^t v}/
[\operatorname{GL}(v)]$ using the polynomial for the vertex groups,
and the formula results from expanding the two dimensions above.

Stratifying by the generated section gives
$$
 \mathcal A_L(s+v)=\sum_{u+r=v}
      H_L^\circ(s+u)\mathcal A_0(r) q^{-\langle r,s+u\rangle}.
$$
The underlying submodule and quotient are projective and the
off-diagonal section has translation space
$\operatorname{Hom}_B(GP_r,U P_{s+u})$. The off-diagonal base changes
have space $\operatorname{Hom}_A(P_r,P_{s+u})$. This gives the power
of $q$ even when the entire pair has stabilizers, since we count
all pairs before dividing. All orbit and splitting choices in the
calculation can be made on constructible strata by choosing bases
in socles and tops and solving linear equations for the lifts.

Divide by $q^{c-\langle v,s\rangle}$. The recursion is now that for
a free vertex framing of vector $\lambda$, with
$q^{-c+\langle u,s\rangle} H_L^\circ(s+u)$ in the generating term
at $u$. Indeed a free framing gives the factor $q^{\lambda^t v}$
before imposing generation, and stratification by the generated
subrepresentation gives the same Euler form. As the recursion has
leading coefficient one it identifies these terms. Specializing
the equality of generating terms gives (5).


## The chain formula

For any $D\subseteq L$ admissible the quotient term with ordinary
kernel $D$ is (5) for $L/D$. Consequently
$$
 H_{W_L}(z)/H^{w(L)}
    =\int_{D\ {\rm admissible}} t^{s(L/D)}(1-t)^{w(D)}\,d\chi(D).
$$
Use $Z_L^{=D}$ for the series with Möbius weights restricted to
ordinary kernel $D$. By (4) the same inversion as for (5) of the
Euler product note gives
$$
 (1-t)^{w(L)}
   =\int_{D\ {\rm admissible}} Z_L^{=D}(t)\,
             H_{W_D}(z)/H^{w(D)}\,d\chi(D).
$$
The kernel of the first integral on the poset of admissible
submodules is $T(L,D)=t^{s(L/D)}$. Its inverse in Euler convolution
is the finite alternating chain sum. Substitution of the inverse
$T^{-1}(L,D)$ for $Z_L^{=D}$ in the second integral therefore gives
the identity. This is the unique solution since for $D\ne0$ the
series already comes from $L/D$ and the term for $D=0$ has coefficient
one. Summing proves (2). All the presentations, Hom spaces and
kernels here depend constructibly on the ordinary flag data, by
stratification for rank, so the substitutions use ordinary Euler
integration over finite flag varieties or constructible subsets.


## Maps from an exceptional module

Take the separated construction with $b:GF\to E F$ from Claim 88,
with the redundant component $(\gamma F)(P\eta_B)\pi_P$ for a
split bimodule embedding $\gamma:PG\to E$ landing in a zero slot.
Use the normalized counits and units. Assume that $G\pi_Q\cdot\eta_B G$
is monic, as for the disjoint pair in Claim 106 with the roles reversed.
For a finite $B$-module $V$, take
$$
 L=F V,\qquad N=P V,\qquad a=b_V i_{P,V}.
$$
Then (1) has the functorial description
$$
 \operatorname{Hom}_R(W_L,(X,u))=
 \operatorname{Hom}_S(\widehat P V,\widehat G(X,u)).             \tag{6}
$$
In fact a morphism $r$ on the right induces
$\pi_Q F r:F P V\to Q X$ after applying $\widehat F$ and projecting.
By the identification $\widehat F\widehat P=\widehat Q F$
in Claim 88 and fullness of $\widehat Q$, this map is
$Q l\cdot\pi_Q F\cdot F i_P$ for a unique $l:F V\to X$.
Naturality gives $\pi_Q F(r-G l\, i_P)=0$, hence
$r=G l\,i_P$ by the monic assumption and the unit $\eta_B$.
Conversely for this $r$ the condition of commuting with the sections
is exactly (1). Indeed insert the sections of Claim 88
$$
 E\eta_A u-b_{GX}G\eta_A,\qquad
 (E F i_P)a_P=(E\eta_A F\, b-b_{GF}G\eta_A F)i_P
$$
for $\widehat G$ and $\widehat P$ respectively. The terms with $b$
on the larger modules cancel by naturality, leaving (1) after applying
the monomorphism $E\eta_A$. This proves (6).


Here $D\subset F V$ is admissible exactly when there exists $V'\subset V$
with
$$
 F V'\subset D,\qquad
 G(D/FV')\longrightarrow V/V'\quad\text{monic}                 \tag{7}
$$
using the counit. In fact let $V'=\eta_B^{-1}(G D)$ inside $V$.
Then $F V'\subset D$ by adjunction. For admissible $D$, the redundant
component implies
$$
 (P\eta_B)(P V\cap GD)\subseteq P G D,\qquad
 P V\cap GD\subseteq P V'
$$
by the retraction of $\gamma$ and exactness of $P$. Equality follows
from $F V'\subset D$. It is equivalent to the indicated monicity by
passing to the quotient using $GF=1\oplus P$. Conversely (7) forces
$P V\cap GD=P V'$, which suffices by naturality of $b$. This proves
also the projectivity hypothesis on every admissible subobject.

For a simple section $X$ let $\widehat P T_X$ be the largest exceptional
subobject of $\widehat G X$. Then (2) and (6) give a polynomial
$\Psi_V(t)$ computed solely by (7) and socles of the successive factors,
with
$$
 \Psi_V(t)=\prod_{x\ne0}(1-t^x)^{
 \int_{X\ {\rm simple},\ \dim X=x}
       \dim\operatorname{Hom}_B(V,T_X)\,d\chi(X)}.             \tag{8}
$$
In particular these polynomials are independent of the extra slots
and the choice of lifts under the stated assumptions. They are
multiplicative for direct sums of $V$ by (8).


For $V=T_j$ simple, if no $G S_i$ is simple, the only admissible terms
are zero and $F T_j$. Indeed a nonzero $G D$ contains some $G S_i$.
Thus
$$
 \Psi_{T_j}(t)=1-t^{s(F T_j)},\qquad
 \int_{X\ {\rm simple},\ \dim X=x}
     [\operatorname{soc} T_X:T_j]\,d\chi(X)
       ={\bf1}_{x=s(F T_j)}.                                 \tag{9}
$$
Here the uniqueness of exponents follows by comparing the smallest
total degree of a difference. To restrict (9) to nonexceptional
simples subtract
$$
 \sum_{i:\ \dim\widehat Q S_i=x} [\operatorname{soc}G S_i:T_j]
$$
since $\widehat G\widehat Q=\widehat P G$.

With sufficiently many external summands of the equivalence, all
$G S_i$ have greater length than any indecomposable $B$-projective.
For each such projective $V$, (7) then gives **only** the terms
$D=F V'$. Thus in the first moment formula (6) of the Euler product
note the denominators can be computed using flags in the ordinary
$B$-projectives and the weights
$$
 s(F(V'/V''))_i=\dim\operatorname{Hom}_B(G S_i,V'/V'').
$$
No bound on the Loewy lengths or the numbers of vertices is involved.
This gives (9) and the polynomial first moment formulas but does
not justify interchanging the full row and column sums.
