# Tensor products create nonprojective reflexives

Date: 2026-10-02T17:01:24.841228+09:00
Agent: /root (Codex, delegated bounded research trial)
Status: proved/agent; not independently audited or owner-checked. No novelty claim.

## Question and scope

Does ref A=proj A survive tensor products over k? No. This cycle also
identifies the exact threshold for split finite-dimensional two-sided QF-3
algebras of finite global dimension. All modules below are finite right modules;
* denotes Hom into the regular algebra, not k-duality.
The question extends the structural-recognition opportunity in the current
ledger. It does not resume the parked universal OP or independent lattice
benchmark. No manuscript, owner direction or active process was changed.

## 1. External products do preserve reflexivity

For finite-dimensional k-algebras A,B and finite modules M,N there is a natural
isomorphism

    Hom_(A tensor B)(M tensor N,A tensor B)
      = Hom_A(M,A) tensor Hom_B(N,B).

For example take finite projective presentations of M and N: the Hom spaces
on the left are the simultaneous kernels of the two presentation maps, and
over a field their intersection is the tensor of the individual kernels.
Applying this on both sides identifies evaluation with ev_M tensor ev_N.
Consequently external products of reflexive modules are reflexive. Conversely,
if M,N are nonzero and their external product is reflexive, both factors are
reflexive: the tensor evaluation is a nonzero isomorphism, hence each evaluation
is injective and surjective (tensor over a field is exact and detects nonzero
spaces). External products of projectives are projective.

Thus when both factors are ref-rigid, every reflexive external product is
projective. Any nonprojective reflexive over their tensor product must involve
more than an external product of two modules. It cannot be a summand of a
finite sum of reflexive external products either.

## 2. An all-field cube family

Let H=k(1 -> 2), let A_d=H tensor ... tensor H (d factors), and let
S_d=S_1 tensor ... tensor S_1, where S_1 is the simple at vertex 1.
Vertices of A_d are subsets U of {1,...,d}; arrows add one element and every
square commutes. Paths multiply in traversal order. This is the incidence
algebra of the Boolean poset, has dimension 3^d, and its indecomposable
projective P_U has value k at V precisely when U is a subset of V.

The resolution 0 -> P_2 -> P_1 -> S_1 -> 0 over H is minimal.
Tensoring these two-term resolutions gives the minimal projective resolution
of S_d, with

    C_r = direct sum_(|U|=r) P_U,    0 <= r <= d.

The differential removes one element with the usual alternating sign; all
components are radical maps. Exactness follows by tensoring exact augmented
complexes over k. This also works in characteristic two.
For any simple at U the same construction on the remaining d-|U| coordinates
gives projective dimension d-|U|. Thus gl.dim A_d=d, and pd S_d=d.

The dual of the H resolution has Hom_H(S_1,H)=0 and a one-dimensional
Ext^1_H(S_1,H): explicitly Hom(P_1,H)=H e_1=k e_1, and
Hom(P_2,H)=H e_2=k e_2 + k a; the dual map sends e_1 to a.
The tensor-Hom identification above and exact Kunneth decomposition of
finite complexes over a field therefore give

    Ext^i_(A_d)(S_d,A_d)=0 for i != d,
    dim_k Ext^d_(A_d)(S_d,A_d)=1.

For d>=3, put X_d=Omega^2 S_d. The first two Ext groups vanish, so X_d
is reflexive by the direct dual-presentation argument in
[the Ext-test proof](2026-09-13-170407-ext-tests-and-extension-closure.md#reflexives-as-second-syzygies-of-modules-in-e₂a).
This uses the canonical evaluation, not only an abstract double-dual
isomorphism. Minimality gives pd X_d=d-2, so X_d is nonprojective.

At vertex V with |V|=j>=2, X_d has dimension j-1; it vanishes at j=0,1.
Indeed C_1(V)=k^j and its map to C_0(V)=k is the nonzero sum map,
whose kernel has dimension j-1. Hence

    dim_k X_d = sum_(j=2)^d binomial(d,j)(j-1)
              = (d-2) 2^(d-1)+1.

For d=3 this is a five-dimensional module supported on the three rank-two
vertices (dimension one each) and the terminal vertex (dimension two).
It has the explicit minimal presentation

    0 -> P_{123} -> P_{12}+P_{13}+P_{23} -> X_3 -> 0,

where the first map has components the terminal-arrow maps with alternating
signs. This gives a reproducible field-independent witness, including
characteristic two. For d=1,2, global dimension at most two forces ref-rigidity.
Thus A_d is ref-rigid exactly for d<=2 (also d=0 if A_0=k).
Taking A=H and B=H tensor H refutes closure under binary tensor products.
Both factors are connected, split and of finite global dimension.

## 3. Exact threshold within a broad structural class

Suppose A_1,...,A_t are nonzero split finite-dimensional k-algebras of finite
global dimension, and the injective envelopes of their regular modules on
both sides are projective (two-sided QF-3). Then

    ref(tensor_i A_i)=proj(tensor_i A_i)
       iff sum_i gl.dim A_i <= 2.

Here is the reduction to the recorded first-injective criterion, claim 19.
For two split algebras, rad(A tensor B)=rad A tensor B + A tensor rad B.
For finite right modules M,N this implies
soc(M tensor N)=soc M tensor soc N: annihilation by the two radical
summands imposes the two separate socle conditions, whose intersection over
k is the tensor of their kernels. Tensor products of finite injectives are
injective, since k-duality turns them into external products of projectives.
The embeddings A -> I(A), B -> I(B) contain the respective socles, so their
tensor contains the entire socle of I(A) tensor I(B). It is essential, hence
I(A tensor B)=I(A) tensor I(B). This is projective. The same proof applies on
the left, and induction proves that the tensor algebra is two-sided QF-3.

Its global dimension is the sum of those of the factors. To see this without
assuming a formula, all simples of a split tensor algebra are tensor products
of simples. Tensor their minimal projective resolutions. Differentials stay
radical and the last nonzero term is the tensor of the last nonzero terms,
so their projective dimensions add. Taking the maximum over simple choices
gives the claimed global dimension. Claim 19 now proves the threshold.
This threshold is a consequence of established homological mechanisms; its
novelty is unassessed. Splitness and finite global dimension are essential
stated scope restrictions, not claims about general fields or infinite values.

## 4. Exact finite corroboration

Backend preflight passed:

    uv run python tools/research_preflight.py --profile qpa

The source-faithful qpa-rust 0.1.0 engine and Python 3.12.11 computed exactly
d=2,3 over GF(2) and GF(3). The four deterministic cases verify algebra
dimensions 9 and 27, pd S_d=d, dim X_d=1 and 5, and pd X_d=0 and 1.
For d=3 all Ext^1(S_d,P) and Ext^2(S_d,P) vanish for every indecomposable
projective P. Ext^2 is computed as Ext^1(Omega S_d,P). For d=2 the unique
nonzero Ext^2 entry is one-dimensional at the terminal projective, as expected.
The observed d=3 dimension vector in integer-subset vertex order is
[0,0,0,1,0,1,1,2]. The script asserts the stated invariants and exits nonzero
on failure. It does not computationally check canonical evaluation;
reflexivity uses the explicit proof above. These are finite corroborations,
not an independent audit or the source of the all-field theorem.

Regeneration from repository root:

    uv run python experiments/reflexive-categories/tensor_cube_trial.py > data/reflexive-categories/2026-10-02-tensor-cube-trial.json

Program: experiments/reflexive-categories/tensor_cube_trial.py.
Local untracked output: data/reflexive-categories/2026-10-02-tensor-cube-trial.json.
Runtime: under one second for the four cases after preflight. No randomness,
new dependencies, process changes or external resources were used.

## 5. Remaining question and resumable handoff

The cycle closes the tensor-closure question by an explicit family and explains
its mechanism. It does not classify all reflexives of A_d and does not settle
any previously open universal recognition conjecture. No literature priority
check or independent proof audit was commissioned, consistent with steering.

A focused continuation is: if A,B are ref-rigid and at least one lies outside
the first-injective-bound class, which additional hypotheses prevent the
mixed modules detected here? In particular, investigate the tensor product
of two commutative radical-square-zero local algebras with radical dimensions
at least two. Both factors are ref-rigid by the recorded branching/BNSI
criteria; the cube argument does not decide their tensor product. Do not
assume tensor closure of BNSI or infer rigidity from external products alone.
Start with the structural Ext/projectivity criterion, then use QPA for a
bounded diagnostic only if a concrete candidate module is obtained.
No further campaign is started by this suggestion.

## Canonical implications

Add the tensor threshold and cube obstruction as claim 79; record the
structural boundary in the ledger. Preserve all earlier statuses and
owner directions. This is a bounded trial checkpoint, not a new durable thread.
