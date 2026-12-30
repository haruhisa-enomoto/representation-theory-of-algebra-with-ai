# A Boolean support-(\tau)-tilting reformulation

I do not yet have a complete proof of OP. The latest reduction is rigorous, rank-independent, and more rigid than the preceding active-defect formulation: the relevant defects are canonical second syzygies of coordinate quotients of the Auslander algebra. No choice of a “bad monomorphism” or “active composition factor” is needed.

Let

[
G=\bigoplus_{X\in\operatorname{ind}(\operatorname{mod}A)}X,
\qquad
\Gamma=\operatorname{End}_A(G)^{\operatorname{op}},
\qquad
\mathsf X=\operatorname{ind}(\operatorname{mod}A),
]

and write (n=|\mathsf X|). For (E\subseteq\mathsf X), put

[
e_E=\sum_{X\in E}e_X,\qquad
I_E=\Gamma e_E\Gamma,\qquad
B_E=\Gamma/I_E.
]

We continue to use right (\Gamma)-modules for the quotient side.

As established earlier,

[
E\text{ quotient-closed}
\iff
(I_E)*\Gamma\text{ is projective}
\iff
\operatorname{pd}*\Gamma B_E\leq1,
\tag{1}
]

and

[
E\text{ submodule-closed}
\iff
{}*\Gamma I_E\text{ is projective}
\iff
\operatorname{pd}*{\Gamma^{\operatorname{op}}}B_E\leq1.
\tag{2}
]

The new point is that every (B_E), whether or not (E) is closed, belongs to one uniform Boolean family of support-(\tau)-tilting modules.

---

## 1. Every coordinate quotient is support-(\tau)-tilting

### Proposition 1

For every (E\subseteq\mathsf X),

[
\boxed{(B_E,e_E\Gamma)}
]

is a basic support-(\tau)-tilting pair over (\Gamma).

### Proof

Let (I=I_E) and (B=B_E). Every module in (\operatorname{Fac}B) is naturally a (B)-module and is therefore annihilated by (I).

If (N) is a (B)-module, then

[
\operatorname{Hom}_\Gamma(I,N)=0.
\tag{3}
]

Indeed, (I^2=I). If (f:I\to N) and (x\in I), write

[
x=\sum_r y_rz_r,\qquad y_r,z_r\in I.
]

Then

[
f(x)=\sum_r f(y_rz_r)
=\sum_r f(y_r)z_r
=0,
]

because (NI=0).

Apply (\operatorname{Hom}_\Gamma(-,N)) to

[
0\longrightarrow I
\longrightarrow\Gamma
\longrightarrow B
\longrightarrow0.
]

Using (3), we get

[
\operatorname{Ext}^1_\Gamma(B,N)=0.
]

Hence

[
\operatorname{Ext}^1_\Gamma(B,\operatorname{Fac}B)=0,
]

so (B) is (\tau)-rigid. Also,

[
\operatorname{Hom}_\Gamma(e_E\Gamma,B_E)=0
]

because (B_Ee_E=0).

Finally, (B_E) has one indecomposable regular summand for every vertex in (\mathsf X\setminus E), while (e_E\Gamma) has one indecomposable summand for every vertex in (E). Therefore

[
|B_E|+|e_E\Gamma|=n.
]

Thus ((B_E,e_E\Gamma)) is support-(\tau)-tilting. ∎

So all (2^n) subsets of (\mathsf X) form a distinguished Boolean family inside the support-(\tau)-tilting theory of (\Gamma).

OP does not ask which coordinate pairs are support-(\tau)-tilting—they all are. It asks at which Boolean vertices the canonical projective presentations are monomorphisms on the right, and at which they are monomorphisms on the left.

---

# 2. The canonical right and left defects

Choose a minimal projective presentation

[
P_1^R(E)
\xrightarrow{,d_E^R,}
P_0^R(E)
\twoheadrightarrow
B_E
\longrightarrow0
\tag{4}
]

of (B_E) as a right (\Gamma)-module, and put

[
K_E^R=\ker d_E^R=\Omega_\Gamma^2(B_E).
\tag{5}
]

Since

[
\operatorname{gl.dim}\Gamma\leq2,
]

the module (K_E^R) is projective.

Similarly, let

[
P_1^L(E)
\xrightarrow{,d_E^L,}
P_0^L(E)
\twoheadrightarrow
{}_\Gamma B_E
\longrightarrow0
\tag{6}
]

be a minimal left projective presentation, and put

[
K_E^L=\ker d_E^L
=\Omega_{\Gamma^{\operatorname{op}}}^2({}_\Gamma B_E).
\tag{7}
]

Again, (K_E^L) is projective.

### Theorem 2

For every (E\subseteq\mathsf X),

[
\boxed{
E\text{ quotient-closed}
\iff
K_E^R=0
\iff
d_E^R\text{ is monic},
}
\tag{8}
]

while

[
\boxed{
E\text{ submodule-closed}
\iff
K_E^L=0
\iff
d_E^L\text{ is monic}.
}
\tag{9}
]

### Proof

From

[
0\longrightarrow I_E
\longrightarrow\Gamma
\longrightarrow B_E
\longrightarrow0
]

we have

[
(I_E)*\Gamma\text{ projective}
\iff
\operatorname{pd}*\Gamma B_E\leq1.
]

The latter is equivalent to the minimal presentation differential (d_E^R) being injective, or equivalently to (\Omega^2_\Gamma B_E=0). The left statement is identical. ∎

Consequently,

[
\boxed{
R_Q(A,q)
========

\sum_{\substack{E\subseteq\mathsf X\K_E^R=0}}
q^{|E|},
}
\tag{10}
]

and

[
\boxed{
R_S(A,q)
========

\sum_{\substack{E\subseteq\mathsf X\K_E^L=0}}
q^{|E|}.
}
\tag{11}
]

This is the cleanest all-rank formulation reached so far:

> Among the Boolean coordinate support-(\tau)-tilting pairs of an Auslander algebra, the right and left second-syzygy defects should vanish with the same Hamming-weight distribution.

Strictly speaking, “monic coordinate silting” is the exact condition here. Calling the full support-(\tau)-tilting complex a tilting complex may require an additional negative-Hom check, so monicity is the safer and precise formulation.

---

# 3. The defects are explicit (\operatorname{Ext}^2)-vectors

Let (S_X^R) be the simple right (\Gamma)-module at (X). Since the resolution (4) is minimal and (K_E^R) is projective,

[
K_E^R
\cong
\bigoplus_{X\in\mathsf X}
(e_X\Gamma)^{,m_X^R(E)},
\tag{12}
]

where

[
\boxed{
m_X^R(E)
========

\dim_k
\operatorname{Ext}^2_\Gamma(B_E,S_X^R).
}
\tag{13}
]

Dually,

[
K_E^L
\cong
\bigoplus_{X\in\mathsf X}
(\Gamma e_X)^{,m_X^L(E)},
\tag{14}
]

where

[
\boxed{
m_X^L(E)
========

\dim_k
\operatorname{Ext}^2_{\Gamma^{\operatorname{op}}}
({}_\Gamma B_E,S_X^L).
}
\tag{15}
]

Thus OP is equivalent to

[
\sum_{\substack{E\subseteq\mathsf X\
m_X^R(E)=0\ \forall X}}
q^{|E|}
=======

\sum_{\substack{E\subseteq\mathsf X\
m_X^L(E)=0\ \forall X}}
q^{|E|}.
\tag{16}
]

This sharpens the earlier socle-colon formulation. A failure is no longer represented by an arbitrary bad quotient, bad monomorphism, or chosen active defect. It is represented canonically by a summand of the projective module

[
\Omega^2 B_E.
]

---

# 4. A canonical signed expansion

Put

[
D_E^R
=====

# \operatorname{top}K_E^R

K_E^R/K_E^R\operatorname{rad}\Gamma,
\tag{17}
]

and define (D_E^L) dually.

Because the field is algebraically closed,

[
\dim_kD_E^R=\sum_Xm_X^R(E),
\qquad
\dim_kD_E^L=\sum_Xm_X^L(E).
]

For any finite-dimensional vector space (V),

[
\sum_{r\geq0}(-1)^r\dim_k\Lambda^rV
===================================

# (1-1)^{\dim V}

\begin{cases}
1,&V=0,\
0,&V\neq0.
\end{cases}
\tag{18}
]

Therefore:

### Theorem 3

For every (i),

[
\boxed{
a_i^Q
=====

\sum_{\substack{E\subseteq\mathsf X\|E|=i}}
\ \sum_{r\geq0}
(-1)^r\dim_k\Lambda^rD_E^R,
}
\tag{19}
]

and

[
\boxed{
a_i^S
=====

\sum_{\substack{E\subseteq\mathsf X\|E|=i}}
\ \sum_{r\geq0}
(-1)^r\dim_k\Lambda^rD_E^L.
}
\tag{20}
]

Equivalently, define the Hamming-graded supervector spaces

[
\mathscr K_Q
============

\bigoplus_{E\subseteq\mathsf X}
q^{|E|}\Lambda^\bullet D_E^R,
\tag{21}
]

and

[
\mathscr K_S
============

\bigoplus_{E\subseteq\mathsf X}
q^{|E|}\Lambda^\bullet D_E^L.
\tag{22}
]

Then

[
\boxed{
R_Q(A,q)=\operatorname{sdim}_q\mathscr K_Q,
\qquad
R_S(A,q)=\operatorname{sdim}_q\mathscr K_S.
}
\tag{23}
]

This supplies the correct signed object. The previous marked-violation complexes depended on choices of quotients, monomorphisms and active composition factors. The present defects are minimal, canonical and functorial up to isomorphism.

---

# 5. The remaining theorem in its sharpest form

The full conjecture would follow from the following statement.

## Boolean defect reciprocity

For every Auslander algebra (\Gamma), the right and left Boolean defect supervectors satisfy

[
\boxed{
\operatorname{sdim}*q
\bigoplus_E q^{|E|}
\Lambda^\bullet
\operatorname{top}\Omega*\Gamma^2(B_E)
======================================

\operatorname{sdim}*q
\bigoplus_E q^{|E|}
\Lambda^\bullet
\operatorname{top}\Omega*{\Gamma^{\operatorname{op}}}^2(B_E).
}
\tag{24}
]

Weak OP is the specialization obtained after forgetting the Hamming grading.

The useful part of this formulation is not merely that it is equivalent to OP. It identifies the exact complexes on which the cancellation must act:

1. The vertices are the (2^n) coordinate quotients (B_E).
2. The Hamming grading is (|E|).
3. The only marked objects are the simple summands of the canonical projective defects (\Omega^2B_E).
4. The Boolean edge (E\subset E\cup{X}) is induced by the canonical quotient
   [
   B_E\twoheadrightarrow B_{E\cup{X}}.
   ]
5. Every square face of the Boolean cube is a commuting square of quotient algebras.

Thus the desired cancellation should be obtained by minimalizing the projective resolutions over this one Boolean diagram, not by choosing arbitrary AR paths.

---

# 6. Why ordinary transpose is still insufficient

Dualizing (4) gives

[
(P_0^R(E))^*
\xrightarrow{(d_E^R)^*}
(P_1^R(E))^*.
\tag{25}
]

If (d_E^R) is monic, its transpose has cokernel

[
\operatorname{Tr}B_E.
]

But the left defect relevant to OP is

[
\Omega_{\Gamma^{\operatorname{op}}}^2(B_F)
]

for some coordinate quotient (B_F), not (\operatorname{Tr}B_E).

In general, (\operatorname{Tr}B_E) is not a coordinate quotient. Moreover, ordinary support-(\tau)-tilting dagger changes the size statistic from

[
|E|
]

to the number of projective summands of (B_E). This is exactly why ordinary transpose may prove neither the coefficientwise statement nor even a direct coordinate bijection.

So the missing operation remains

[
\text{transpose}
\quad+\quad
\text{minimal coordinate mutation}.
]

The improvement is that the mutation is now governed by the projective defect modules (K_E^R,K_E^L), rather than by noncanonical violation sets.

---

# 7. The local problem that would finish the proof

The Boolean diagram suggests a precise discrete-Morse formulation.

Choose radical-compatible minimal presentations at every vertex (E). Along an edge

[
E\longrightarrow E\cup{X},
]

compare the two presentations by a mapping cone and remove all contractible projective summands.

A sufficient local theorem is:

## Boolean square lemma

For every square

[
\begin{matrix}
E&\subset&E\cup{X}\
\cap&&\cap\
E\cup{Y}&\subset&E\cup{X,Y},
\end{matrix}
]

minimalization in the two possible orders produces canonically isomorphic reduced projective defects, and transposition reverses the two minimalizations.

In addition, every nonzero surplus summand must be paired with an odd exterior generator in (D_E^R) or (D_E^L).

If this holds, then:

* disjoint pivots commute;
* overlapping pivots satisfy the Boolean square diamond;
* the radical filtration gives termination;
* transposition gives the inverse matching;
* every matching remains in the same Hamming layer (|E|).

The resulting algebraic Morse matching would cancel every term of

[
\mathscr K_Q-\mathscr K_S
]

in opposite parity, proving (24), hence OP.

At corank two, this square lemma is the AR-mesh rotation already proved. At corank three, it is the path–fork plus shortcut-triangle cancellation already proved. The difference is that the statement now makes sense at arbitrary rank without classifying larger configurations.

---

# 8. What is complete and what remains open in this attack

The following part is now rigorous:

[
\boxed{
\begin{aligned}
E\text{ quotient-closed}
&\iff
\Omega_\Gamma^2(B_E)=0,\
E\text{ submodule-closed}
&\iff
\Omega_{\Gamma^{\operatorname{op}}}^2(B_E)=0,
\end{aligned}}
]

inside one Boolean family of coordinate support-(\tau)-tilting pairs.

The coefficient polynomials are exactly the exterior Euler characteristics (19)–(23). This gives a canonical rank-independent signed formulation and removes the ambiguity in choosing active defects.

What I have not proved is the Boolean square lemma for arbitrary overlapping projective-defect blocks. In particular, I do not yet have a valid full proof of OP. The unresolved issue is still coordinate minimalization: after transposing and taking a Schur complement, one must prove that the resulting reduced block is realized by the adjacent coordinate quotients in the Boolean diagram. The linear Schur-complement identity is automatic; its realization by actual projective resolutions over (\Gamma) is the substantive step.

The most promising next object is therefore not the corank-four classification and not a long-pivot graph. It is the universal Boolean diagram

[
E\longmapsto\Gamma/\Gamma e_E\Gamma
]

together with its right and left minimal projective resolutions. A proof of transpose-compatible minimalization on its two-dimensional faces would propagate to the entire cube and settle all coefficients simultaneously.
