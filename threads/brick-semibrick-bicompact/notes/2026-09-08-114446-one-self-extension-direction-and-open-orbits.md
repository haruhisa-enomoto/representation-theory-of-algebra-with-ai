# One self-extension direction and an open orbit force finite extension type

Date: 2026-09-08T11:44:46+09:00
Agent: codex
Status: proved/agent

## Theorem

Let A be a finite-dimensional algebra over an algebraically closed field
k, and let B be a brick with an open orbit in its reduced representation
variety. If dim Ext^1_A(B,B)<=1, then W=Filt_A(B) has only finitely
many indecomposables up to isomorphism. In particular W is functorially
finite in mod A.

More precisely, let X be the representation scheme at the dimension of
B, let R be its local ring at B, and let I be the nilradical of R.
Choose an integer N>=1 with I^N=0. Every indecomposable in W has
W-length at most N, and there is at most one such indecomposable of
each length.

The scheme in this bound retains its nilpotents. Replacing it by the
reduced representation variety would give an incorrect bound whenever
B has obstructed self-extensions. The existence of N is automatic
because R is Noetherian.

## The uniserial ingredient

The full extension category W is a length abelian category with its
single simple object B. Its Ext^1 between B and itself agrees with
Ext^1_A(B,B), since W contains every such extension. Also End_A(B)=k.

We use the classification in Eivind Eriksen, *Iterated Extensions and
Uniserial Length Categories*, [arXiv:1804.03405v2](https://arxiv.org/abs/1804.03405v2).
The checked source is `references/items/arxiv/1804.03405v2/source/main.tex`:
the row-and-column Ext^1 criterion is at lines 484–493, uniqueness for
an admissible sequence at 570–586, and classification and uniseriality
at 753–784. In the one-simple case its hypotheses are exactly
End(B)=k and dim Ext^1(B,B)<=1. It says that every indecomposable
in W is uniserial and that at most one occurs at each length.
This ingredient has status proved/literature; the geometric length
bound below is the present agent argument.

Write E_n for the indecomposable of W-length n whenever it exists.
Existence at length n implies existence at all smaller lengths, by
taking its subobjects or quotients in W. Those subobjects and quotients
are themselves uniserial, so are the corresponding E_j. If Ext^1(B,B)=0,
W=add(B) and the theorem is immediate. We may therefore consider n>=2.

## A long uniserial object gives a flat deformation

Fix E_n. In this paragraph radical and socle refer to the length
category W, not to the ambient A-module structure. Both

    E_n/soc_W(E_n)    and    rad_W(E_n)

are isomorphic to E_(n-1). Choose an isomorphism between them and
compose the quotient, this isomorphism, and the inclusion to obtain
an A-endomorphism t:E_n -> E_n. It has kernel soc_W(E_n) and image
rad_W(E_n).

For every 0<=j<n, its restriction to rad_W^j(E_n) has simple kernel
and image of W-length n-j-1. Uniseriality therefore gives

    t(rad_W^j E_n)=rad_W^(j+1) E_n.

Thus t^n=0. If d=dim_k B, the kernel of t has dimension d whereas
E_n has dimension nd. The nilpotent operator t consequently has d
Jordan blocks, all of size n: their sizes are at most n and sum to nd.
Hence E_n is free of rank d over R_n=k[t]/(t^n). Its A-action
commutes with this R_n-action and reduces to B modulo t.

Choosing an R_n-basis lifting a fixed basis of B yields a morphism

    Spec R_n -> X

with closed point B. The same argument works vertexwise if X is the
usual fixed-dimension-vector representation scheme: the rank at vertex
i is dim_k B_i. Its restriction modulo t^2 has underlying A-module
E_n/t^2 E_n=E_2, a nonsplit self-extension of B. Therefore its tangent
vector at B is not tangent to the base-change orbit of B.

For clarity, the last assertion follows directly from the matrix
description. Changing the first-order basis by 1+t g changes the
first-order A-action by the coboundary a |-> g B(a)-B(a)g. A first-order
action in the orbit tangent is thus equivalent to the constant action,
whose underlying A-module is B direct-sum B. This would contradict
the indecomposability of E_2.

## The local nilradical bounds the deformation length

Because the orbit O of B is open in X_red, the reduced local ring
R/I is the local ring of O at B. The orbit is smooth: its stabilizer
is Aut_A(B)=k^*, or equivalently the matrix orbit map has the usual
smooth stabilizer. Thus its tangent space is exactly the orbit tangent
used above.

The local homomorphism phi:R -> R_n supplied by E_n has a tangent
vector outside T_B O. Since O has local ideal I in X, some f in I
must satisfy

    phi(f)=c t + terms divisible by t^2,       c!=0.

But f^N=0. If n>N, the coefficient of t^N in phi(f)^N is c^N!=0,
contradicting phi(f^N)=0. Consequently n<=N, as claimed. This
argument works in every characteristic and needs no compatible choice
of the modules E_n or of their endomorphisms t.

There are now at most N indecomposables in W. Their direct sum G
satisfies W=add(G), by Krull–Schmidt. Any add(G) in a finite module
category is functorially finite: bases of Hom(G,X) and Hom(X,G)
give right and left approximations for each X. This finishes the proof.

## Scope checks and canonical implications

For A=k[x]/(x^r) and its simple B, the local one-dimensional
representation scheme is Spec k[x]/(x^r). The bound gives N=r,
which is attained by the indecomposable A itself. Thus the argument
allows self-extensions at an open orbit and does not confuse openness
with rigidity.

The open brick of Claim 101 has two self-extension directions and an
infinite homogeneous extension category. Hence the hypothesis on
dim Ext^1 in this theorem cannot simply be omitted.

By Claim 100, the theorem applies to any canonical lower or upper
brick of a bicompact torsion class whose self-Ext dimension is at most
one. Its homogeneous wide category is then functorially finite, and
Claim 93 transfers bicompactness across the corresponding cover.
Conversely, a canonical label of a bicompact torsion class with a
non-functorially-finite homogeneous extension category must have
at least two self-extension directions.

This proves a local step, not any of the four full conjectures. Even
when every individual homogeneous category is finite, mixed extensions
between distinct canonical labels and the two sides of the HRS heart
still require control. No data files or computational certificates were
produced.
