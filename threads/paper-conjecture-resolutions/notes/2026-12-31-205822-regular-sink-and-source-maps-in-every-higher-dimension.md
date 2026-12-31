Date: 2026-12-31T20:58:22+09:00
Agent: Codex, constructing subagent coxeter
Status: refuted by a symbolic counterexample. The constructions and
proofs are proved/agent, without independent audit or owner check.

# Regular modules with ordinary sink and source maps in every dimension at least two

## Statement and conventions

Conjecture 4.29 of Herschend–Iyama–Oppermann (HIO),
[*n-representation infinite algebras*, arXiv:1205.1272v1](https://arxiv.org/abs/1205.1272v1),
TeX lines 1275–1283, is false for **every** \(n\ge2\) over **every**
field of characteristic zero. Already for \(n=2\) there is an example
with nine simple modules. Its regular category has a direct summand
equivalent to the finite-dimensional modules over a radical-square-zero
oriented two-cycle. An ordinary almost split short exact sequence in
this summand gives both maps in the conjecture.

Use left modules and put \(T=\nu[-n]\), with \(\nu\) the derived
Nakayama functor. We verify global dimension \(n\) and that
\(T^{-i}\Lambda\) is a module for every \(i\ge0\), the definition
in HIO lines 198–199 and the equivalent criterion at 458–469.
Line 444 omits “projective” before “module \(P\)”. Read literally on
all modules it would fail even on \(D\Lambda\), whose image under
\(T^{-1}\) is \(\Lambda[n]\).

Write \(\mathcal P=\operatorname{add}\{T^{-i}\Lambda:i\ge0\}\)
and \(\mathcal I=\operatorname{add}\{T^iD\Lambda:i\ge0\}\).
By HIO Definition 4.13, a module \(X\) is regular if
\[
  \operatorname{Ext}^{>0}_\Lambda(\mathcal P,X)
  =\operatorname{Ext}^{>0}_\Lambda(X,\mathcal I)=0 .
\]
Write \(\mathcal R\) for this category. HIO Observation 4.14 and
Theorem 4.17 give
\[
 \mathcal C^0=\mathcal P\vee\mathcal R\vee\mathcal I,\qquad
 \operatorname{Hom}(\mathcal I,\mathcal R)
 =\operatorname{Hom}(\mathcal R,\mathcal P)=0 .
\]
These are the only structural results about regular modules we use.

## The algebra

Let \(k\) be the field, \(r=\lfloor n/2\rfloor\),
\(m=n+1\) and \(G=(\mathbb Z/3)^r\), with basis \(d_i\).
The elements of \(G\) index vertices, also called colors. Put
\(S=\prod_{v\in G} k e_v\), with the \(e_v\) primitive idempotents.

Define a graded algebra \(B\) with \(B_0=S\). Its \(m\) generators
over \(S\), all of degree one, are
\[
 z,\quad x_i,y_i\ (1\le i\le r),\quad
 t\ \text{if \(n\) is odd}.
\]
Assign them weights in \(G\) given by
\[
  w(z)=w(t)=0,\qquad w(x_i)=d_i,\qquad w(y_i)=-d_i .
\]
A generator \(u\) obeys \(u e_v=e_{v+w(u)}u\). Thus each generator
is the sum of one arrow out of each vertex. The generators commute
pairwise except for the relations
\[
 x_i y_i-y_i x_i=c_i z^2,\qquad
 c_i=\sum_{v_i\in D_i} e_v ,
\]
where the sum runs over all colors meeting the indicated condition and
\[
 D_i=
 \begin{cases}
 \{2\} &\text{if \(n\) is even and \(i=1\)},\\
 \{1,2\} &\text{otherwise}.
 \end{cases}
\]
In particular \(z\) is central.

Take \(\Lambda\) to be the algebra of the degree interval \([0,n]\).
Explicitly its vertices are \((j,v)\) in this interval times \(G\).
The component from \((a,v)\) to \((b,w)\) is \(e_w B_{b-a} e_v\),
zero for \(b<a\), with multiplication induced by \(B\).
Equivalently, its left modules are graded left \(B\)-modules supported
in \([0,n]\). Restriction to an interval always denotes the subquotient
retaining just these degrees. The algebra is finite-dimensional and
connected, since the \(z\)-arrows connect successive copies of each
vertex and the \(x_i\)-arrows connect their colors.

For clarity the smallest example has three levels, each with three
colors. Between successive levels \(z\) preserves color, \(x\) adds one
and \(y\) subtracts one modulo three. In the two-step paths \(z\)
commutes with both, and \(xy-yx=e_2z^2\). This presents the entire
algebra for \(n=2\).

## Graded calculations

Use the shift \(L\langle a\rangle_j=L_{j-a}\).
We give the homological details to verify the higher representation
hypothesis and control *all* regular modules of the example.

Ordered monomials in the variables, followed by one idempotent, are a
basis of \(B\). Indeed the algebra is the tensor product over \(k[z]\)
of the individual color-coordinate algebras, with \(t\) adjoined in
odd dimension. For one coordinate start with \(k[z]^3\), let \(\rho\)
cycle its three idempotents forward and adjoin \(x\) with
\(x a=\rho(a)x\). Next adjoin \(y\) with twisting automorphism
\(\rho^{-1}\) on the coefficients and \(x\mapsto x\), and twisted
derivation zero on coefficients and \(x\mapsto-cz^2\).
This respects \(xa=\rho(a)x\), since the two derived expressions both
equal \(-cz^2a\). The two skew polynomial extensions give exactly the
stated relations and basis.

Filter by assigning filtration degree zero to \(z,S\) and one to the
other generators. The associated graded has the same color rules with
*all* variables commuting. In particular it is noetherian on both sides,
being module finite over the central polynomial ring in \(z\), the
\(x_i^3,y_i^3\) and \(t\) when present. Lifting generators of associated
graded ideals proves left and right noetherianity of \(B\).

For the graded simple \(k_v\) in degree zero the left free-summand
resolution has term in degree \(p\)
\[
 \bigoplus_{|J|=p} B e_{v+w(J)}\langle p\rangle,\qquad 0\le p\le m,
\]
where \(J\) ranges over subsets of the generators and \(w(J)\) sums
their weights. Its differentials are linear. The right version uses
\(v-w(J)\). Moreover
\[
 \underline{\operatorname{Ext}}^p_B(k_v,B)=0\quad(p\ne m),
 \qquad
 \underline{\operatorname{Ext}}^m_B(k_v,B)
 \cong k_v^{\rm right}\langle -m\rangle .                 \tag{1}
\]
Here the degree \(-b\) part of graded Ext is degree-preserving Ext
into \(B\langle b\rangle\).

Here are details that justify these calculations under the deformation.
For the associated graded algebra the resolution is the ordinary
polynomial Koszul resolution with colors attached, using right
multiplication by the variables in the left resolution. After forgetting
colors each summand has precisely one copy of the monomial basis of the
polynomial ring. The dual complex similarly gives (1), since the total
weight of the variables is zero. Give the summand for \(J\) filtration
shift equal to the sum of the filtration degrees of its variables.
Lift the resolution one step at a time, starting with the augmentation.
For each strict filtered surjection onto the preceding kernel, the
associated graded kernel is exactly the next Koszul syzygy. Lift its
displayed generators, preserving internal degrees and idempotents,
and map the indicated summands onto this kernel. Surjectivity with
the given filtration follows by subtraction of leading symbols and
induction down the filtration. This makes the map strict, so induction
continues. The last kernel has zero associated graded. The dual
filtered complex has associated graded the dual Koszul complex,
and the filtrations are finite in each internal degree. This proves
(1) and its right analogue.

For a finite-dimensional graded left module \(F\) put
\[
 E(F)=\underline{\operatorname{Ext}}^m_B(F,B).
\]
By composition series and (1) all other Ext groups into \(B\) vanish.
The same applies on the right. Biduality of bounded resolutions by
finitely generated projectives therefore makes \(E\) an exact duality
on finite-dimensional graded modules, with inverse its right version.
Write \(D\) for degree-reversing vector space duality. Then \(DE\)
is an exact equivalence sending \(k_v\langle a\rangle\) to
\(k_v\langle a+m\rangle\). In particular it carries the category
supported in any finite interval to the one supported in its translate
by \(m\), preserving projective covers under this translation.

## The preprojectives and preinjectives

Write
\[
  P_v(a)=(B e_v\langle a\rangle)|_{[0,n]},\qquad
  I_v(b)=D\big((e_v B\langle-b\rangle)|_{[-n,0]}\big).
\]
For \(0\le a,b\le n\) these are the indecomposable projectives and
injectives. Restricting the linear resolutions just proved shows that
\(\operatorname{gl.dim}\Lambda=n\). Indeed the resolution of the
simple at level \(a\) stops at term \(n-a\), with nonzero final term
and all differentials radical.

For \(a<0\), we claim
\[
                    T P_v(a) \cong P_v(a+m).                 \tag{2}
\]
Put \(L=(B e_v\langle a\rangle)_{\ge0}\), with quotient
\(F=B e_v\langle a\rangle/L\) in degrees \([a,-1]\).
The minimal graded projective resolution of \(L\) has its term \(p\)
generated in degree \(p\), and stops by \(p=m-1\). To see this,
apply \(\operatorname{Tor}^B(S,-)\) to the sequence.
The term \(\operatorname{Tor}_{p+1}^B(S,F)\) has degrees at most \(p\)
by a composition series and the linear simple resolutions. It is zero
for \(p+1>m\). This bounds the generators from above, including \(p=0\)
since the ambient projective is generated in degree \(a<0\).
Minimality and generation of \(L\) in degree zero give the lower bound.

Consequently restriction of this resolution is a projective resolution
of \(P_v(a)\) in the interval. For \(0\le b\le n\), applying Hom to
\(P_w(b)\) computes exactly the degree-preserving graded Ext from \(L\)
to \(B e_w\langle b\rangle\), since every generator of the resolution
lies in the interval. The ambient projective \(B e_v\langle a\rangle\)
has no degree-preserving map to this target. The long exact sequence
and (1) thus give just one nonzero possible Ext degree, \(n=m-1\),
with group \(E(F)_{-b} e_w\). The comparison respects right
multiplications between these targets, so after dualizing the result
as a \(\Lambda\)-module is \((DE(F))|_{[0,n]}\).

Now \(F\) is the projective cover at the left endpoint \(a\), color
\(v\), in the category on \([a,-1]\). Its image under \(DE\) is the
corresponding cover on \([a+m,m-1]\). Restricting gives \(P_v(a+m)\),
proving (2) by the formula \(T=D\mathbf R\operatorname{Hom}_\Lambda(-,\Lambda)[-n]\).

Iterating (2) backwards proves \(n\)-representation infiniteness and
identifies \(\mathcal P=\operatorname{add}\{P_v(a):a\le n\}\).
Apply the same argument to the opposite algebra, reversing the interval
by \(j\mapsto n-j\). The right resolutions and duality above apply
unchanged, and the dual of the opposite inverse translation is \(T\).
Thus \(\mathcal I=\operatorname{add}\{I_v(b):b\ge0\}\).

## A direct summand of the regular category

We prove that the finite-dimensional modules over \(A=B/(z-1)\)
occur as a full, exact, Hom-orthogonal direct factor of \(\mathcal R\).

First send such a module \(V\) to the slice \(X(V)\) with \(V\)
at each level, \(z\) the identity and all other generators given by
the action on \(V\). This is exact and fully faithful. Its essential
image in the module category consists of the slices where all the
\(z\)-maps are invertible. Indeed one can identify the levels by
\(z\), and commutation with \(z\) makes every arrow matrix constant
across levels. There are at least three levels, so all the quadratic
relations are imposed.

Write \(\widehat V\) for the same construction on every integer level.
To prove regularity, use the calculation with \(L,F\) above. For
\(a<0\), Ext from \(P_v(a)\) to \(X(V)\) is degree-preserving graded
Ext from \(L\) to \(\widehat V\), by the same resolution comparison.
All graded Ext from \(F\) to \(\widehat V\) vanishes. Indeed a power
of the central \(z\) annihilates \(F\) and acts invertibly on
\(\widehat V\). Equivalently localize a graded projective resolution
at the powers of \(z\) before applying Hom into \(\widehat V\).
Thus the Ext calculation reduces to the free summand
\(B e_v\langle a\rangle\), leaving only Hom, naturally \(e_vV\).
For \(a\ge0\) in the slice this is immediate. The dual argument gives
the corresponding result for Ext from \(X(V)\) to \(I_v(b)\), so
\(X(V)\in\mathcal R\).

We next show why other regular modules cannot interfere with maps in
this subcategory. Given any \(X\in\mathcal R\), extend it functorially
to a locally finite graded module \(M=M(X)\) by
\[
 e_v M_j=
 \begin{cases}
  \operatorname{Hom}_\Lambda(P_v(j),X),&j\le n,\\
  D\operatorname{Hom}_\Lambda(X,I_v(j)),&j\ge0 .
 \end{cases}                                                     \tag{3}
\]
The definitions agree on the entire overlap by evaluation at the
vertex \((j,v)\). A generator from \(v\) to \(w\) acts by precomposition
with \(P_w(j+1)\to P_v(j)\) given by right multiplication.
In the second description use the dual of postcomposition with
\(I_w(j+1)\to I_v(j)\), induced by dualizing left multiplication
on right free summands. Both actions restrict to the action on \(X\).
The quadratic relations hold because each interval of three consecutive
degrees lies entirely in at least one of the two ranges. In particular
\(M(X)|_{[0,n]}=X\). The preceding calculation identifies
\(M(X(V))\) with \(\widehat V\). Explicitly, maps from free summands
to \(\widehat V\) restrict isomorphically on Hom in the first formula,
compatibly with right multiplication, and likewise in the dual formula.

The key facts for every integer \(j\) are
\[
             B_1 M_j=M_{j+1},\qquad
             \{u\in M_j:B_1 u=0\}=0 .                          \tag{4}
\]
For \(a<0\) restrict the linear resolution of \(k_v\langle a\rangle\)
to the interval. The simple restricts to zero, giving an exact complex
of objects in \(\mathcal P\) from \(P_v(a+m)\) to \(P_v(a)\).
Applying \(\operatorname{Hom}_\Lambda(-,X)\) preserves exactness since
all positive Ext from its terms vanishes. This follows also by breaking
the complex up from the right and using the long exact sequences.
Summing over the colors gives an exact complex
\[
  0\longrightarrow M_a\longrightarrow M_{a+1}^{\,m}
    \longrightarrow\cdots\longrightarrow M_{a+m}
    \longrightarrow0
\]
with linear entries. The first injection excludes vectors killed by
all degree-one elements in \(M_a\), and the last surjection gives
generation of \(M_{a+m}\). For \(b>n\) do the same with the graded
right simple in degree \(-b\), dualize its restricted resolution,
and apply \(D\operatorname{Hom}_\Lambda(X,-)\) to the resulting exact
complex in \(\mathcal I\). This gives the same conclusions at
\(b-m\) and \(b\). Together these ranges give (4).

Here is a useful consequence of (4). The submodule \(M_{\ge0}\) is
finitely generated. By noetherianity, its \(z\)-power torsion is
annihilated by a single power \(z^h\). This bound holds on the *whole*
of \(M\). If \(u\) is homogeneous torsion with \(z^hu\ne0\) in negative
degree, the second part of (4) provides a word \(w\) in the variables
of arbitrarily large chosen length with \(w z^h u\ne0\). Then \(wu\)
is torsion in nonnegative degree with \(z^h wu\ne0\), a contradiction.
The same reasoning applies to the graded right dual \(DM\), because
the two parts of (4) exchange under duality. Increase \(h\) to work
for both modules. We obtain
\[
   \ker z^h=\ker z^{2h},\qquad
   \operatorname{im} z^h=\operatorname{im}z^{2h}
\]
on \(M\), the latter equality by componentwise duality. Hence
\[
                 M=\ker z^h\ \oplus\ \operatorname{im}z^h.
\]
The second summand has \(z\) invertible. Both summands are graded
\(B\)-modules by centrality. Restrict to \([0,n]\). The two summands
remain regular by closure under summands, and the second is \(X(V)\)
for some \(V\). There are no maps either way between the first summand
and any \(X(W)\). Indeed any such map, composed with the inclusion or
projection of \(X\), extends functorially by (3), and maps between the
\(z\)-torsion and \(z\)-invertible parts of graded modules vanish.
More explicitly, the two restricted summands come from a decomposition
of \(M(X)\) whose projection is determined by its restriction. A graded
map zero on the slice vanishes in all higher degrees by generation in
(4), and in lower degrees by the second part of (4), by induction.
Thus applying (3) to the restricted projection gives that same graded
projection. This proves the asserted direct factor property.

## Ordinary almost split sequences

For any finite-dimensional \(A\)-module, taking traces of the
commutator equations gives \(\operatorname{tr}(c_i)=0\) for every
\(i\). Since each \(c_i\) is idempotent and the field has characteristic
zero, it acts by zero. The surviving colors have \(v_i=0\) except
that for even \(n\) the first coordinate may also equal one.

For even \(n\) the surviving vertices are therefore \(0,d_1\).
Only \(x_1\) from \(0\) to \(d_1\) and \(y_1\) back can act.
The relation \(x_1y_1=y_1x_1\) forces both composites to vanish
because they are supported at different vertices. Conversely every
module over this radical-square-zero two-cycle defines a module over
\(A\) by these formulas. Write \(S_0,S_1\) for its simples and \(Q_i\)
for the indecomposable projective with top \(S_i\). Then
\[
                   0\longrightarrow S_1\longrightarrow Q_0
                     \longrightarrow S_0\longrightarrow0       \tag{5}
\]
is almost split. Indeed the four listed modules exhaust the
indecomposables, by choosing at each vertex a complement of the image
inside the outgoing kernel and a complement of that kernel in the
whole space. Among maps to \(S_0\) from these indecomposables the only
nonzero non-retractions are scalar multiples of the displayed
projection. Dually the only nonzero non-sections out of \(S_1\)
are multiples of the inclusion.

For odd \(n\) only color zero survives, all \(x_i,y_i\) vanish and
\(t\) is arbitrary. The finite-dimensional category is that of
\(k[t]\). Its almost split sequence
\[
              0\longrightarrow k[t]/(t)\xrightarrow{1\mapsto t}
              k[t]/(t^2)\longrightarrow k[t]/(t)\longrightarrow0 \tag{6}
\]
follows immediately from the cyclic primary decomposition. In the
\(t\)-primary part any map to the simple from a block of length at
least two factors through the displayed projection, and dually for
maps out of the simple. The other primary parts have no maps to or
from it.

Transport (5) or (6) by \(X(-)\). The direct factor property proves
that the resulting sequence \(0\to Y\to C\to X\to0\) is almost
split in \(\mathcal R\). It gives ordinary sink and source maps even
in \(\mathcal C^0\). Indeed every map from \(\mathcal P\) to \(X\)
lifts through \(C\) by \(\operatorname{Ext}^1(\mathcal P,Y)=0\),
and every map from \(\mathcal I\) to \(X\) is zero. Dually every map
from \(Y\) to \(\mathcal I\) extends across \(C\), and every map
from \(Y\) to \(\mathcal P\) is zero. The trichotomy now gives the
required factorizations, and minimality is unchanged in the full
subcategory. This refutes Conjecture 4.29.

The examples also explain why extension closure cannot by itself
provide the higher extension realization envisaged in the September
obstruction. In even dimension the two-cycle factor has nonzero
Yoneda Ext in arbitrarily high degrees, whereas the ambient algebra
has global dimension \(n\). In odd dimension the \(k[t]\) factor is
hereditary. In particular the examples have nonempty regular category
and do not refute HIO Conjecture 6.9.
