# Width and Auslander auxiliary obstructions

Date: 2026-10-07T11:41:50+09:00
Agent: /root
Status: proved/agent

This note tests two replacements for the ordinary line. Hereditary
auxiliary algebras fail a cohomological-width test when the coefficient
module is a right projective generator. The five-dimensional Auslander
algebra of the dual numbers has the required width, but a separate
calculation excludes it over the source's three-vertex base even when
the coefficient module is only right projective.

All tensor products and Hom functors on complexes are derived unless
an ordinary module map is displayed. Use the notation of the
[general return-module test](2026-10-07-112040-return-module-test-for-replacement-simulators.md):
E=B tensor C, T=B tensor W, Q=T tensor_E O, and
R=(B times E) semidirect (O direct_sum T).

## Width forced by the right evaluation map

Assume Q is not tensor nilpotent and O, after forgetting its left
action, is a projective generator as a right B-module. Put

```text
S_C(W)=W tensor_C DC,       V_j=Q^j tensor_B DB.
```

Suppose id(R_R)<infinity. Then W is exceptional, and for all sufficiently
large j the evaluation test gives

```text
Q^(j+1) tensor_B DO = V_j tensor_k S_C(W).                    (1)
```

Since DB belongs to add(DO) as a left B-module, it follows that

```text
V_(j+1) belongs to add(V_j tensor_k S_C(W)).                  (2)
```

Let the cohomology of S_C(W) be supported in [p,q]. Choose a so that
(1) holds for j>=a, and choose [l,u] containing the cohomology of V_a.
Every V_j is nonzero: otherwise Q^j kills the generator DB and is zero.
The Kunneth formula and (2) give, for every j>=a,

```text
H^*(V_j) is supported in [l+(j-a)p, u+(j-a)q].               (3)
```

For a fixed finite left B-module M, take a finite injective coresolution
of length d. Applying Q^j to its terms and using (3) shows that Q^j M
is supported in

```text
[l+(j-a)p, u+(j-a)q+d].                                    (4)
```

In particular, if the cohomology width of Q^j M grows as t*j, then
t<=q-p is necessary for finite right regular injective dimension.

For the selection family there is a fixed nonterminating object: take
the one-dimensional trivial representation Y_infinity of the source
group. Its central idempotent acts as one, and its pullback along the
automorphism is unchanged. Thus H(Y_infinity)=Y_infinity. For a
selection double in degrees 0,-t, the extreme-cohomology induction
gives width t*j on its j-th iterate. A global shift of Q does not
change width. Hence every replacement with projective-generator O
must satisfy

```text
width(W tensor_C DC) >= t.                                 (5)
```

If C is hereditary, an exceptional module W is indecomposable. When W
is projective, S_C(W) is an injective module in degree zero. Otherwise
Hom_C(W,C)=0: the image of a map W->C is a submodule of a projective,
hence projective, so a nonzero such map would split off a projective
summand of W. Since pd W<=1, S_C(W) is then concentrated in degree -1.
Its width is zero in either case, contradicting (5) for every t>0.
This excludes every hereditary auxiliary algebra, including all
Kronecker algebras, under the stated generator hypothesis.

## The first auxiliary algebra with nonzero width

Now let C be given, in composition order from right to left, by

```text
0 --a--> 1 --b--> 0,             a b=0.
```

Its basis is e_0,e_1,a,b,ba. Write E_i=e_i C, let W be the simple
right module at vertex 0, and put J_i=D(Ce_i). The two projectives
have dimension vectors (2,1) and (1,1). There are exact sequences

```text
0 -> E_1 --b--> E_0 -> W -> 0,
0 -> E_1 --b--> E_0 --ba--> E_0 -> J_1 -> 0.                 (6)
```

The other vertex simple has projective dimension two, so gldim C=2.
The first sequence shows End_C(W)=k and Ext_C^{>0}(W,W)=0. Applying
the Nakayama functor to it gives

```text
S_C(W) = [J_1 -> J_0] in degrees -1,0,
H^(-1)(S_C(W))=S_1,           H^0(S_C(W))=J_1.              (7)
```

These identities follow directly from multiplication by b on the
projectives. In particular the width is one. It is a genuine two-degree
complex: the Serre functor preserves exceptionality, so it cannot split
as the sum of the two nonzero cohomology modules.

An (E,B)-bimodule O is a pair of B-bimodules O_0,O_1 with maps

```text
a:O_0->O_1,          b:O_1->O_0,          a b=0.
```

By (6), Q is the two-term complex [O_1 --b--> O_0]. Thus this
auxiliary algebra adds a reverse map to a two-term realization without
changing that realization's tensor functor. The reverse map is allowed
to be nonzero in the exclusion below.

## Exclusion over the source's three-vertex base

Let B,M(Y),H be the frozen OpenAI selection data. Assume O_0 and O_1
are projective as right B-modules, and that Phi=Q tensor_B - satisfies

```text
H^i(Phi(M(Y))) = M(H(Y)) for i=-1,0, and zero otherwise.      (8)
```

Then id(R_R)=infinity. The exact unbounded terminating orbits also
give id(_R R)=infinity by the same inflated-module bar argument as
for the original simulator. This statement does not require that O
be a right projective generator.

Suppose, to the contrary, that the right dimension is finite. We first
extract an additional annihilated object from (1). The Serre functor of
C sends E_1 to J_1, so

```text
RHom_C(J_1,S_C(W)) = RHom_C(E_1,W) = 0.
```

Apply RHom_C(J_1,-) on the right C-action in (1). It commutes with
left B-tensor, since J_1 has a bounded finite projective resolution.
Tensor-Hom duality yields, for some N>=1,

```text
Phi^N D L = 0,              L=J_1 tensor_C O.                (9)
```

The second sequence in (6) computes L as

```text
[ O_1 --b--> O_0 --ba--> O_0 ] in degrees -2,-1,0.           (10)
```

Minimize [O_1->O_0] as a complex of right B-projectives. Write

```text
O_1=V direct_sum P_-,      O_0=V direct_sum P_+,
b=diag(1_V,d),             P=[P_- --d--> P_+],
```

where d is radical. These decompositions need not respect the other,
left B-action; they are used to identify right-module summands in L.
Since Phi(M(Y_1))=0, the map d tensor M(Y_1) is an isomorphism.
The source B is directed 0->1->2. Consequently P_- has no e_2B
summand and P_+ has no e_0B summand: those summands would survive in
the kernel or cokernel after tensoring with the sincere M(Y_1).

The relation a b=0 now gives

```text
a = [[0,h],[0,v]],              h d=v d=0.
```

A right B-map v:P_+->P_- can only use the common projective type
e_1B, and is a scalar matrix on that type. The equality
(v tensor M(Y_1))(d tensor M(Y_1))=0 therefore forces v=0.
Substitute this into (10) and cancel its contractible V terms. As a
right B-complex, L has the direct summand P_+ in degree zero; its
remaining summand is [P_- --d--> P_+ --h--> V]. Thus (9) implies

```text
Phi^N(D P_+)=0.                                             (11)
```

We finish using the two-term mechanism proved in the
[adjacent-degree exclusion](2026-10-07-102926-one-degree-double-cannot-repair-the-three-vertex-base.md).
For completeness, the cases needed here are as follows.

* P_+ cannot contain both e_1B and e_2B. Killing their dual injectives
  makes Phi^N factor through a rank-one exceptional quotient D^b(k),
  which bounds every finite terminating orbit by 2N. This contradicts
  the selection family.
* If P_+ uses only e_1B, minimality and the isomorphism on M(Y_1)
  leave P=[U tensor e_0B -> V' tensor e_1B]. The left B-action can
  be transported strictly to this complex: its endomorphism complex
  has no negative-degree terms, so all higher transferred actions
  vanish. The invertible evaluation gives U^d isomorphic to (V')^d,
  hence U isomorphic to V'. Writing the differential in the r>=2
  arrow basis gives a split row U^r->U and
  Phi(I_1)=U^(r-1)[1]. Equation (11) would then make a power of Phi
  zero on U, and hence on its entire image, a contradiction.
* If P_+ uses only e_2B, (11) kills I_2. Every M(Y) embeds in a sum
  of I_2, while Phi has global amplitude [-1,0]. Applying Phi^N to
  this embedding forces H^(-N)(Phi^N M(Y))=0. The same group is
  M(H^N(Y)), which is nonzero for Y=Y_(N+1), a contradiction.

An empty P_+ would force P_-=0 by its evaluation on M(Y_1), also
impossible. This exhausts the possibilities and proves the exclusion.

## Canonical implications

The right-projective coefficient route now excludes hereditary
auxiliaries when the coefficients generate, and the displayed
Auslander auxiliary over the three-vertex base without the generator
assumption. Nonprojective coefficient modules are outside these
arguments: their derived B-tensors cannot be replaced by an ordinary
two-term complex of projectives, and DO need not be an injective
cogenerator. Claim 8's evaluation criterion still applies to them.
