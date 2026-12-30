# Finite finitistic dimensions of two shorter return subalgebras

Date: 2026-10-19T14:16:27+09:00
Agent: /root

Status: `proved/agent`, with exact rational QPA certificates for the finite
structural calculations. This is the constructing agent's argument; it has
not been independently audited or owner-checked.

All modules below are finite-dimensional right modules over k=Q. The two
subalgebras of dimensions 61 and 139 that survived the
[shorter-window screen](2026-10-19-133938-combined-reductions-and-corner-base-obstructions.md)
have little finitistic dimensions exactly 2 and 3, respectively. Thus these
algebras cannot supply the requested counterexample, with any module family.
The 177-dimensional survivor is not classified here.

## The algebras and their common quotient

Start with the right-module presentation of the audited 336-dimensional
algebra. Take its initial interval quotient on vertices 0,...,n-1, for
n=3 or 4. Inside this quotient retain all downward arrows and only the
two return arrows u_(n-2), v_(n-2). Denote the generated subalgebra by B_n.
The QPA verifier constructs its faithful image on the regular module of the
interval quotient; this distinguishes taking a subalgebra from setting the
omitted arrows to zero. It obtains

```text
dim B_3 = 61,                 dim B_4 = 139,

Cartan(B_3) =                Cartan(B_4) =
  1  0  0                     1  0  0  0
 15 11  2                     5  1  0  0
 14 15  3                    26 25 11  2
                             20 30 15  3.
```

Rows are dimension vectors of indecomposable right projectives. Removing
the first n-2 vertices, one sink at a time, gives the same algebra C of
dimension 31. The verifier checks both directions of the equality of the
two resulting presentations after renaming arrows.

Here is a direct presentation of C. Its vertices are 0,1; its downward
arrows E,F,H,t,s go from 1 to 0, and u,v go from 0 to 1. Products are
written in traversal order. Impose

```text
Eu = Fv = 0,
Hu = tu,       Hv = -tv,
Ev = 2tu,      Fu = 2tv,
su = 2tu,      sv = 2tv,
a x b = 0  for a,b in {u,v} and x in {E,F,H,t,s}.
```

Let Gamma be the path subalgebra on the five downward arrows, and let
J=(u,v). Then C=Gamma+J, J²=0, dim Gamma=7, dim J=24. A basis consists of
the two idempotents; the seven arrows; the ten paths ux,vx and the two
paths tu,tv; and the ten paths tux,tvx, with x downward. The Hilbert
function is (2,7,12,10). In particular Gamma is hereditary.

Write P_i=e_i C. Let S be the Gamma-simple at vertex 0, and Q the
Gamma-projective at vertex 1, inflated to C by setting u=v=0. Thus
dim Q=(5,1). The displayed basis gives

```text
P_0 restricted to Gamma = S + Q²,
P_1 restricted to Gamma = Q³,
rad P_0 restricted to Gamma = Q²,
rad P_1 restricted to Gamma = S⁵ + Q².
```

Here and below sums denote direct sums. The natural projective cover
P_1 -> Q has kernel e_1 J, which is Q² as a C-module: its upper basis
is tu,tv, its downward images are independent, and J kills it. Hence
Omega_C Q = Q² and Q has infinite projective dimension.

## Every finite projective dimension over C is at most one

Let X be a first minimal syzygy of any C-module. It embeds into the
radical of a projective. Since those radicals restrict to projective
Gamma-modules and Gamma is hereditary, X restricted to Gamma is projective.
Write it as S^p + Q^q. Choose coordinates

```text
X_1 = W,                 dim W=q,
X_0 = T + (W tensor k^5), dim T=p,
```

where each downward arrow embeds W into its corresponding summand of
W tensor k^5.

The return arrows kill the five downward images. Indeed, if P contains X,
then

```text
X (rad Gamma) J is contained in
P (rad C) (rad Gamma) J = 0,
```

because rad C=rad Gamma+J, (rad Gamma)²=0, and J(rad Gamma)J=0.
Consequently u,v on X are specified by two maps U,V:T -> W. Put
r=dim(im U + im V), so r<=2p and r<=q.

A minimal projective cover of X is

```text
P_0^p + P_1^(q-r) -> X.
```

Choose its generators at vertex 0 to map to a basis of T, and those at
vertex 1 to map to a complement of im U+im V in W. Restriction to Gamma
is a surjection of projectives and splits. Its kernel K is therefore
Gamma-projective. At vertex 1 its dimension is

```text
a = 2p + 3(q-r) - q = (2p-r) + 2(q-r).
```

The source and target have the same multiplicity p of S, so the remaining
dimension at vertex 0 is exactly 5a. Hence K restricted to Gamma is Q^a.
Moreover, K_1 lies in the J-part of the projective source: reducing its
image modulo im U+im V shows that all coefficients of the top generators
of P_1^(q-r) vanish. The other upper basis elements already lie in J.
Since K is generated over Gamma by K_1, it follows that K lies in the
J-part of the source. Thus KJ=0, and K is Q^a as a C-module.

If a>0, K has infinite projective dimension. If a=0, then K=0 and X is
projective. Therefore a first syzygy of finite projective dimension must
be projective. This proves findim C<=1.

For sharpness, the map P_0 -> P_1 sending e_0 to s is injective. In the
displayed bases it sends u,v to 2tu,2tv and ux,vx to 2tux,2tvx; together
with s these are independent. Its cokernel has dimension vector (4,1),
so cannot be projective, and has projective dimension one. Hence

```text
findim C = 1.
```

## Adding the sinks and obtaining the exact bounds

We use an elementary bound. Suppose e is a sink in a basic bound quiver
algebra B, so eB=ke, and put f=1-e and D=fBf. Restriction M -> Mf is
exact and takes B-projectives to D-projectives (or zero). If Mf is
projective, choose a sum P of the projectives e_i B with i different
from e and a map P -> M whose restriction is an isomorphism onto Mf.
Such a map is obtained by lifting projective generators. Its kernel
and cokernel are supported at e and hence projective. The cokernel
splits off M, while the image has a projective resolution of length at
most one. Thus pd_B M<=1 in this case.

For general M with pd_D Mf=d finite, restrict the first d steps of a
B-projective resolution. The d-th syzygy restricts to a projective
D-module, so the preceding argument gives pd_B M<=d+1. In particular

```text
findim B <= findim D + 1
```

whenever the right side is finite: a finite-pd B-module has finite-pd
restriction. Applying this once to B_3 and twice to B_4 gives upper
bounds 2 and 3.

For the matching lower bounds take the truncated exterior base modules
N_0 with vertex spaces Lambda^(n-1-i)(sl_2+Qt)*. The arrows E,F,H,t act
by exterior multiplication and s by the Chevalley differential; returns
act by zero. The exact minimal syzygy vectors are

```text
B_3: (6,4,1) -> (8,11,2) -> (7,0,0),
B_4: (4,6,4,1) -> (16,24,11,2) -> (10,1,0,0) -> (1,0,0,0).
```

Only the last module in each row is projective. These give pd N_0=2,3
and establish findim B_3=2, findim B_4=3.

## Computational evidence

The [verification manifest](../../../results/openai-homological-counterexample-audit/short-return-finitistic-dimensions.md)
records the exact invocation and finite scope. The verifier reconstructs
both faithful subalgebras from the original 336-dimensional presentation,
checks the common core and its projective restrictions, verifies J²=0
and Omega Q in add Q, and computes the sharpness modules. The argument
above, rather than a finite resolution sample, supplies the all-module bounds.

## Canonical implications

Remove the 61- and 139-dimensional algebras from the list of unclassified
shorter survivors. The 177-dimensional algebra and the other unclassified
return subalgebras remain available. The smallest established little-FDC
counterexample in this campaign remains dimension 336.
