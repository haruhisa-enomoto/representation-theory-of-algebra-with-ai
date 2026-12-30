# Audit and repair of the holonomic Weyl exclusion

Date: 2026-11-12T03:38:11+09:00
Agent: OpenAI Codex, Asai audit session
Status: original formal-solution lemma refuted; main theorem repaired at
proved/agent level; repair not independently re-audited or owner-checked

This audits Pi's [holonomic exclusion](2026-11-12-033114-holonomic-weyl-common-orthogonals-are-excluded.md),
commit `89a1302b1`. The main theorem survives with the Fourier and
ordinary-point repairs below. The original proof does not pass unchanged.
The specific Airy candidate fails as asserted, but the purported obstruction
for every seven-dimensional configuration is not proved by the given argument.
General Asai and Asai for all pairs over the Weyl-plane algebra remain open.

## 1. Two defects in the formal-solution lemma

Work first with left modules over D=k<t,d>/(dt-td-1), where k is algebraically
closed of characteristic zero. The nonzero holonomic module Delta=D/Dt is
k[d] as a vector space, with d acting by multiplication and t by minus
differentiation. Its cyclic vector v satisfies tv=0. A homomorphism
Delta->k[[t-c]] must send v to an element killed by multiplication by t.
That multiplication is injective for every c (and invertible for c!=0), so
all such homomorphisms are zero. Delta is holonomic: its Bernstein filtration
has dimension n+1 in degree n. Thus Lemma 1 is false as stated.

In this example k(t) tensor Delta=0. The original proof silently treats this
localization as nonzero. Even when the localization is nonzero, the claimed
k(t)-linear map into k[[t-c]] is incorrectly typed: k[[t-c]] is not a
k(t)-vector space since t-c is not invertible. One must first map into the
Laurent-series field and then show that the original module maps into its
power-series subring. Merely choosing c!=0 does not handle all denominators.

## 2. Fourier reduction to positive generic rank

For any nonzero holonomic left D-module L, either
V=k(t) tensor L is nonzero, or a Fourier twist of L has this property.
Here holonomic means finitely generated of Bernstein dimension one; in
particular its filtered growth is linear. Fourier transformations preserve
that filtration and holonomicity.

If V=0, each vector of L is killed by a nonzero polynomial in t. Choose a
nonzero vector u. The nonzero finite-dimensional k[t]-module k[t]u has an
eigenvector v with (t-a)v=0 for some a in k. The relation gives

```text
(t-a)d^n v = -n d^(n-1)v,
(t-a)^n d^n v = (-1)^n n! v.
```

It follows that the vectors d^n v are linearly independent: apply the highest
power of t-a to a putative relation. Thus k[d]v is free of rank one.
Twisting the action by t->d, d->-t makes the new k[t]-localization nonzero.

Both Fourier automorphisms extend to the Weyl-plane algebra B. In the
right-module convention of the chain-lemma note one of them sends the arrows
(x_0,x_1,x_2) to (x_0,-x_2,x_1), preserving the relations. It fixes the three
vertex simples and permutes the point modules Q_p. Transport the entire
bicompact torsion pair and j(L) through this equivalence. Bicompactness,
common Hom-orthogonality, the simple placements, and the assumption that all
Q_p lie in F are preserved. No assertion that the original pair is invariant
under twisting is required. Therefore it suffices to prove the theorem when
L has nonzero k[t]-generic rank.

The left/right passage is made using the anti-involution t->t, d->-d.
It sends a left module to a right module on the same vector space and
preserves homomorphisms. For a formal-series target the right actions are
f.t=tf and f.d=-f'. With x_0=1, x_1=d, x_2=t this gives exactly the B-module
convention of the earlier chain-lemma note.

## 3. Correct ordinary-point formal solutions

Assume V=k(t) tensor L is nonzero. It is finite-dimensional over k(t).
Indeed, for each of finitely many D-generators u of L there is a nonzero
operator P annihilating u: otherwise D would embed in L, contradicting the
quadratic growth of D and linear growth of L. In normal form
P=sum p_i(t)d^i, its leading coefficient is invertible over k(t), so it
bounds the span of derivatives of u there. An order-zero relation simply
kills u in the localization. Applying this to all generators proves finiteness.

The d-action defines a connection on V. Choose a basis and write
d e_j=sum_i C_ij(t)e_i. Also express a finite set of D-generators of L in
this basis. Choose c avoiding the finitely many poles of all those rational
coefficients and of C. For s=t-c, the system

```text
y'_j = sum_i C_ij(t)y_i
```

has a formal power-series solution with any prescribed initial vector, by
coefficient recursion in characteristic zero. Choose a nonzero initial vector.
Sending e_j to y_j defines a nonzero horizontal k(t)-linear map
V->k((s)); the rational-function field embeds in k((s)) by Laurent expansion.
The chosen generators of L map into k[[s]], and that subring is closed under
t and d. Hence the restriction is a D-homomorphism L->k[[s]]. It is nonzero,
since the localization of L spans V. This proves the corrected formal-solution
assertion for positive generic rank. Section 2 supplies that rank after a
permitted simultaneous twist.

## 4. Jet argument and its point kernels

Let F_c=k[[s]], s=t-c, viewed as a right D-module as above, and let I be the
nonzero image of L in F_c. For f in I of order r, its r-th derivative is a
unit series in I. Multiplying that series by suitable polynomials in s shows
that I surjects onto every finite jet F_c/s^n F_c. All such operations preserve
I. This also proves the jet-density lemma without an inductive lifting gap.

For n>=2 put

```text
U_n=(s^n F_c, s^(n-1) F_c, s^(n-2) F_c),
X^n=j(F_c)/U_n.
```

These are B-submodules and quotients: differentiation lowers order by at most
one, and the identity and multiplication by t do not lower it. The maps
j(L)->X^n are surjective at all three vertices by jet density.
The transition kernel X^(n+1)->X^n has dimensions (1,1,1). Its x_0 and x_2
maps vanish, and its x_1 maps are the nonzero scalars -n and -(n-1).
Rescaling the one-dimensional vertex spaces identifies it with Q_(1:0).
The scalars need not be equal, contrary to the original wording. The kernels
of j(L)->X^n themselves are not point modules; their successive quotients are.
The inverse limit of the X^n is j(F_c), with the indicated arrow actions.

If W=j(L) is a common orthogonal of M,N, every finite quotient X of W lies
in T. To justify this without supposing F(N)=Sub N, its torsion-free quotient
Y belongs to F(N)=Filt(Sub N). Every nonzero such Y has a nonzero map to N:
project onto the last nonzero filtration factor and then a nonzero coordinate
of its embedding into N^r. A surjection W->Y would contradict Hom(W,N)=0.

Thus every X^n is a nonzero object of T=T(M), and Hom(M,X^n) is nonzero.
Because the transition kernels belong to F, the transition maps on these Hom
spaces are injective. Embed all of them in Hom(M,X^2). Their nonzero images
form a descending sequence of finite-dimensional subspaces, which stabilizes
nontrivially. Therefore

```text
Hom(M,lim X^n)=lim Hom(M,X^n) != 0.
```

This verifies the descending-chain step used from Claim 28.

## 5. Checking the point-detection input needed for the contradiction

The required input is the qualitative part of
[point detection](../../brick-semibrick-bicompact/notes/2026-11-11-044918-point-detection-and-polynomial-cutoffs-for-weyl-pairs.md),
Sections 1--2; the later cutoff symmetry argument and quantitative bounds are
not needed. Here is the dependency check.

Write H=k<h,x,y>/(xy-yx-h^2,hx-xh,hy-yh), with all generators of degree one.
Every finite X in T is generated at vertex 0: its quotient by the submodule
generated there is supported on vertices 1,2, hence belongs to F by its simple
factors, as well as to T. Let Z_X be the graded induced H-module with the
relations of X in degrees one and two. It has the stated adjunction to the
three-degree window functor.

Since all Q_p lie in F, Hom(X,Q_p)=0 for all p. Evaluating the presentation
of E=Z_X/hZ_X over k[x,y] at p shows its relation matrix has full row rank at
every point of P^1. The maximal minors annihilate E and have no common
projective zero. Thus E is supported only at the origin and is finite-dimensional.
This uses the homogeneous Nullstellensatz, over the stipulated algebraically
closed field. Lifts of a homogeneous basis of E generate Z_X over k[h], by
induction on degree.

Over k(h), the finite-dimensional localization of Z_X would have operators
with commutator h^2 times the identity. Taking traces in characteristic zero
forces that localization to vanish. Hence Z_X is k[h]-torsion and is
finite-dimensional over k. Localizing this finite-dimensional module at h
and applying the same trace argument to x/h,y/h gives zero, so h acts
nilpotently on Z_X.

For any right D-module F_c, its Laurent homogenization has underlying graded
space F_c tensor k[h,h^(-1)], with x acting as h d and y as h t. It is an
H-module with h invertible and with window j(F_c). The adjunction therefore
implies Hom_B(X,j(F_c))=0: any graded map out of the h-nilpotent Z_X into
this module vanishes. Taking X=M contradicts Section 4. This proves the
claimed holonomic exclusion with all its original hypotheses.

## 6. Airy claims: specific obstruction valid, blanket obstruction unproved

In the left Airy module let e_i=t^i y_0, f_i=t^i y_1, where
d y_0=y_1 and d y_1=t y_0. Directly applying
O_2=span(1,d,t,d^2,dt,t^2) gives

```text
O_2 U = span(e_0,f_0,e_1,f_1,e_2,f_2,e_3),
O_2 span(y_0,y_1) = span(e_0,f_0,e_1,f_1,e_2,f_2),
U=span(y_0,t y_0,(d+t)y_0).
```

The Airy module is free over k[t] on y_0,y_1, so the indicated vectors are
independent. Thus the specific 7-versus-6 obstruction is correct. In left
module notation the action is O_2 U; the original UO_2 notation must be
interpreted after the corresponding right-module conversion.

The subsequent general argument is invalid: a map from a six-dimensional
space onto a smaller space can certainly be surjective. In fact there is a
two-dimensional pencil of maps k^6->k^5 all of whose nonzero members are
surjective: the matrix with a on its five diagonal entries and b on its five
superdiagonal entries. For a!=0 its first five columns have determinant a^5;
for a=0,b!=0 its last five columns have determinant b^5.
The determinant obstruction for square pencils therefore does not apply to
the smaller-dimensional targets allowed in the proof. This does not construct
a Weyl hyperplane configuration; it invalidates the claimed general
obstruction. No universal seven-dimensional exclusion is retained as proved.

## Canonical implications and provenance

Claim 36 keeps its theorem statement with a repaired proof at proved/agent
level. The repairs in Sections 2--5 are by this auditing agent and have not
received a separate independent audit or owner check. Pi's original argument
is preserved with an explicit correction notice. The false unqualified
formal-solution lemma and unsupported general Airy obstruction must not be
reused. The specific Airy candidate's failure remains valid.

Only non-holonomic Weyl modules remain possible common orthogonals under the
specified simple-placement and point-module assumptions. No exclusion for
other placements or proof of general Asai follows. No data files or software
computations were produced; all displayed checks are symbolic proofs.
