# Finite syzygy closure does not preserve the graded projective corner

Date: 2026-10-24T02:31:59+09:00
Agent: /root/graded_realization (constructing proof); /root (integration)
Status: exact computational obstruction over F_2, extending to every field
of characteristic two by the base-change argument below; the general
conditional implication is proved/agent. Not independently audited or owner-checked.

This note assumes standard finite-dimensional algebra, projective resolutions,
and associated graded modules. It concerns a proposed extension of Chen–Guo's
argument, not a counterexample to the Cartan determinant conjecture.

## Result and construction

There is a 48-dimensional algebra A of global dimension four for which the
following finite category fails: take every indecomposable projective, every
simple, and every indecomposable direct summand of every simple syzygy. There
are eleven objects. The projective corner of its radical-graded endomorphism
algebra has graded Cartan determinant

```text
1 - t^4 + t^5.
```

Consequently that corner has infinite global dimension. In particular,
closure under all finite simple syzygies does not suffice to transport finite
projective resolutions through categorical radical grading.

A more local obstruction occurs in the cover of the first syzygy K_2 of S_2.
Its kernel is P_2 direct-sum K_1. No uniform shifts of the two intrinsic
categorical radical filtrations can make the corresponding graded cover
sequence exact. Thus merely recording the modules and their projective-cover
sequences does not supply the filtration compatibility required by this route.

## A sufficient finite criterion

Let A be a split basic finite-dimensional algebra, and let C=add M be a finite
full additive subcategory of mod A containing all projectives, all simples,
and all indecomposable summands in their minimal projective resolutions. Work
with left modules in this paragraph. Put

```text
Gamma = End_A(M)^op,    J = rad Gamma,
Lambda = gr_J Gamma,   B = e Lambda e,
```

where e is the sum of the idempotents for the projective A-modules. For
X in C put

```text
X# = e Lambda epsilon_X,
F^r X = direct-sum_i rad_C^r(P_i,X).
```

Via Hom_A(A,X)=X, F is the induced finite filtration on X, and X# is its
associated graded module over B. There are three automatic facts:

1. P_i# is the projective B epsilon_(P_i).
2. S_i# is a shift of the simple B-module at i: Hom_A(P_j,S_i) vanishes
   for j unequal to i and is one-dimensional for j=i.
3. C(B)=C(A), because the finite categorical radical filtration preserves
   the dimension of every Hom_A(P_i,P_j).

These statements need neither an abelian realization of proj Lambda nor
preservation of stable Hom spaces.

Here is the missing sufficient condition. For every nonprojective
indecomposable X occurring among the simple syzygies, write its minimal
projective-cover sequence as

```text
0 -> direct-sum_a Y_a -> direct-sum_b P_(j_b) -> X -> 0.
```

Suppose this sequence admits integer shifts of the intrinsic filtrations
on the displayed summands such that both maps are filtered and the resulting
filtered sequence is strict. Associated grading then gives

```text
0 -> direct-sum_a Y_a#<u_a>
  -> direct-sum_b P_(j_b)#<v_b> -> X# -> 0.          (1)
```

Induction on pd_A X gives pd_B X# <= pd_A X: every Y_a has strictly smaller
projective dimension, and projective Y_a already give projective B-modules.
Since the S_i# are shifts of all B-simples, B has finite global dimension.
It is positively graded with semisimple degree zero, so its graded Cartan
matrix is invertible over Z[t,t^-1]. Its determinant has constant term one
and hence equals one. Therefore det C(A)=1.

Even the Hilbert-vector identities implied by (1) suffice for the determinant
conclusion. Write h_X(t) for the vector of graded dimensions of X#. Recursively
substituting

```text
h_X = sum_b t^(v_b) h_(P_(j_b)) - sum_a t^(u_a) h_(Y_a)
```

through the finite syzygies expresses every shifted standard basis vector
h_(S_i) in the columns of C_B(t) over Z[t,t^-1]. Thus C_B(t) has a Laurent
polynomial inverse; constant term one again gives det C_B(t)=1. This weaker
necessary numerical condition already fails in the example below.

## Exact example and conventions

Take k=F_2 and

```text
R = k<x,y> / (x^2, y^3, yx-xy^2),
N = R direct-sum R/J(R)^3 direct-sum R/J(R)^2 direct-sum R/J(R).
```

R has dimension six and Loewy length four. Take A=End_R(N) in ordinary
function-composition notation, with N a right R-module, and use left
A-modules. The QPA implementation constructs A^op and works with right
modules over that handle; this is exactly the same module category. This
convention accounts for the transpose between its projective-row matrix
and the matrix used below.

The exact QPA simple projective dimensions are 1,2,3,4. The four projective
modules, in order P_0,...,P_3, have dimension vectors

```text
P_0 = (6,5,3,1),  P_1 = (5,5,3,1),
P_2 = (4,4,3,1),  P_3 = (2,2,2,1).
```

In addition to the four simples and these four projectives, take

```text
K_1 = Omega S_1 = (5,4,3,1),
K_2 = Omega S_2 = (4,4,2,1),
K_3 = Omega S_3 = (2,2,2,0).
```

All eleven modules are absolutely indecomposable and pairwise nonisomorphic.
The remaining syzygy identities are

```text
Omega S_0 = P_1,
Omega K_1 = P_1,
Omega K_2 = P_2 direct-sum K_1,
Omega K_3 = P_3 direct-sum K_2.                    (2)
```

Thus their additive closure is genuinely syzygy closed; no omitted higher
simple syzygies explain the failure. The endomorphism algebra Gamma has
dimension 174. QPA's complete presentation has no incomplete-relations flag.

The graded Cartan matrix of B=e gr_J(Gamma)e is

```text
[1+t^3+t^5+t^8+t^10+t^13, t^2+t^4+t^7+t^9+t^12,
 t^2+t^5+t^7+t^10,         t^4+t^7]

[t+t^5+t^6+t^10+t^11,     1+t^4+t^5+t^9+t^10,
 t^2+t^3+t^7+t^8,         t^4+t^5]

[t^3+2t^8,                t^2+2t^7,
 1+2t^5,                  t^2+t^3]

[t^5,                     t^4,
 t^2,                     1].
```

Its determinant is 1-t^4+t^5. Its specialization at t=1 is C(A), up to the
explicit QPA transpose convention, and has determinant one. A finite-global-
dimension positively graded algebra with semisimple degree zero has constant
graded Cartan determinant one, by the finite graded projective resolutions of
its simples. The displayed nonconstant polynomial therefore certifies
infinite global dimension of B, without any unbounded resolution computation.

The same obstruction holds over every field extension k/F_2. Indeed, all
endomorphism residue rings of the eleven modules are F_2, as certified above.
After scalar extension, their endomorphism algebras therefore have nilpotent
radical extended from F_2 and semisimple quotient k. They remain
indecomposable, and the chosen minimal resolutions remain minimal and exact.
For the full Gamma, its radical also extends because Gamma/rad Gamma is
F_2^11. Thus every radical-power Hom dimension, the grading, and the displayed
Cartan polynomial are unchanged. This extension argument is proved/agent;
the finite calculation supplying its input is verified-computationally over
F_2 only.

## Where the finite resolution first loses compatible shifts

Write c_i for column i of the displayed matrix, and h_1,h_2 for the Hilbert
vectors of K_1# and K_2#. QPA's same radical layers give

```text
h_1 = (t+t^3+t^6+t^8+t^11,
       t^3+t^4+t^8+t^9,
       t+2t^6,
       t^3)^T,

h_2 = (t+t^4+t^6+t^9,
       t+t^2+t^6+t^7,
       2t^4,
       t)^T.
```

Several preceding cover identities are compatible with shifts:

```text
c_0 - t c_1 = e_0,
c_1 - t h_1 = e_1,
t(c_0+c_2) - t^2 c_1 = h_1,
c_2 - t h_2 = e_2.                                (3)
```

These are Hilbert identities, not a claim here that the corresponding
principal-symbol sequences have been proved exact.

The projective cover of K_2 is P_0 direct-sum P_1 direct-sum P_3. Any graded
surjection from these same three projectives onto K_2# must place each of its
three generators in degree one: the degree-one terms at vertices 0,1,3
cannot be generated from a different vertex. If this cover transported
strictly, its graded kernel would consequently have Hilbert vector

```text
q = t(c_0+c_1+c_3)-h_2.
```

At vertices 2 and 3 this gives

```text
q_2 = 2t^3+2t^8+2t^9,
q_3 = t^5+t^6.                                    (4)
```

By (2), compatibility with the original indecomposable kernel summands would
require integers a,b such that q=t^a c_2+t^b h_1. Its degree-three coefficient
at vertex 2 forces a=3 and b=2: both summands must contribute their first
one-dimensional term there. But at vertex 3 those shifts yield

```text
t^3 (c_2)_3 + t^2 (h_1)_3 = 2t^5,
```

contradicting (4). This is an obstruction to the exact filtered sequence,
regardless of whether its first defect is nonstrict surjectivity of the cover
or failure of the induced kernel filtration to split into shifted intrinsic
summands. The computation does not distinguish those two mechanisms.

## Omitted image data and the limits of full closure

The complete presentation of Gamma has one radical-quiver self-loop at K_2
and one at K_3. In a separate bounded exact GF(2) probe, the radical
endomorphisms of K_2 have indecomposable image modules of dimension vectors
(1,1,0,0) and (2,1,0,0) outside add M. The one-dimensional radical of
End(K_3) has image L of dimension vector (1,0,1,0), also outside add M.
The scripts and exact vertex matrices are in ../../../experiments/cartan-determinant-proof/inspect_finite_syzygy_images.py and
../../../data/cartan-determinant-proof/finite-syzygy-graded-corner/image-obstruction.json. These small image modules do not occur in the
21-object simple-syzygy/simple-cosyzygy pilot either.

Adjoining L would force that particular K_3 self-map from radical degree one
into radical degree at least two: its factorization through its image has a
proper epimorphism followed by a proper monomorphism, both radical between
nonisomorphic indecomposables. This is a concrete missing factorization
which objectwise syzygy closure cannot see. It is not a proof that adjoining
these images makes the projective corner smooth, and no such assertion is
made here.

Full image closure is too strong for a finite generator-cogenerator category
in representation-infinite cases. If a full additive subcategory contains
A and D(A), and is closed under images of all maps between its objects, then
it contains every module X: choose A^r ->> X and X -> D(A)^s, and take the
image of their composite. Thus such closure equals mod A. Any successful
finite repair must select the needed factorizations rather than impose full
image closure. This elementary obstruction is proved/agent and has no field
restriction.

## Relation to Chen–Guo and next discriminator

Chen–Guo supplies two extra ingredients unavailable from finite syzygy
closure alone: strict two-sided tau-data sufficient for an abelian
realization, and stable Hom lengths recovering the nonprojective syzygies in
that realization. The present criterion avoids their full realization, but
replaces those ingredients by explicit filtered exactness. The counterexample
shows that this replacement is a new hypothesis, not a formal consequence of
having every finite syzygy present.

One cannot repair the argument by simply requiring a finite full additive
subcategory containing all simples to be extension closed: induction on a
composition series then makes it all of mod A. In representation-infinite
cases this is not a finite subcategory. Likewise, taking full ambient
infinite-radical factorization data would encounter the nonfinite-generation
obstruction recorded in Claim 55. Neither observation excludes a different
finite, selectively chosen exact diagram.

A concrete next discriminator is the enlarged category containing all
injectives and all indecomposable cosyzygies of simples as well as the eleven
objects above. The finite GF(2) pilot has 21 indecomposables and endomorphism
algebra dimension 933. This is the union of the simple syzygy and simple
cosyzygy families, not an assertion of closure under alternating syzygies
and cosyzygies on every object. Its exact object list is in ../../../data/cartan-determinant-proof/finite-syzygy-graded-corner/two-sided-pilot.json.
A single presentation pilot was stopped at 180 seconds under a 1.5 GiB
virtual-memory limit (exit code 124; last observed RSS about 222 MiB).
No complete presentation or corner determinant was produced. This resource
outcome is not mathematical evidence about the enlargement; its corner
determinant remains unknown. The disposition is in ../../../data/cartan-determinant-proof/finite-syzygy-graded-corner/two-sided-outcome.json. If it is still
nonconstant, two-sided simple resolution data also fail. If it is one, actual
strictness or corner global dimension remains to be established; a constant
graded Cartan determinant alone does not prove either.

## Reproduction and evidence

The [computation manifest](../../../results/cartan-determinant-proof/finite-syzygy-graded-corner.md)
records the exact commands, engine, field, module conventions, local outputs,
and verification outcomes. The complete certificate was constructed by
/root/graded_realization and the promoted verifier passed once more after its
output-directory integration. This was code and certificate verification,
not an independent mathematical proof audit.

The primary verifier uses qpa-rust 0.2.1 for algebra and module operations and
SymPy only for integer-polynomial matrix arithmetic. It recomputes the complete
endomorphism presentation; it does not trust a saved-presentation shortcut.
The GF(2) certificate checks all simple projective dimensions, the eleven
objects' absolute indecomposability, the actual syzygy isomorphisms, radical
layers, and the displayed polynomial identities.

The Q attempt completed its finite module checks but stopped during the
endomorphism presentation at its six-minute guard. No characteristic-zero
corner-singularity assertion follows. The two-sided GF(2) enlargement stopped
at its 180-second presentation guard; its corner determinant remains unknown.
These resource outcomes supply no mathematical exclusion.

## Canonical implications

Record the finite-syzygy obstruction and its strict-filtration criterion as a
reusable boundary on extending the representation-finite proof. The scalar
extension argument gives the obstruction over every characteristic-two field;
only the specified GF(2) witness was computed. Preserve selective missing
factorizations and the two-sided enlargement as possible next tests, without
asserting that either repairs strictness. Full image closure cannot make a
finite generator-cogenerator category in representation-infinite type. The
full CDC proof goal remains unresolved.
