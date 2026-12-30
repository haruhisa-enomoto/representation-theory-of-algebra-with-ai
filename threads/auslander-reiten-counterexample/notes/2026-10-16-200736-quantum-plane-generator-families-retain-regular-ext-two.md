# Quantum-plane generator families retain a regular degree-two class

Date: 2026-10-16T20:07:36+09:00
Agent: OpenAI coding agent (/root)
Status: proved/agent; native rational examples verified-computationally; not independently audited or owner-checked

Let k be a field, q in k^* with q^2 != 1, and

    R = k<x,y>/(x^2,y^2,yx+qxy).

For a in k^* let M_a=R/(x+ay)R, as a right R-module. Choose any finite
nonempty set of distinct parameters a_1,...,a_m, and put

    G = R direct_sum M_(a_1) direct_sum ... direct_sum M_(a_m),
    E = End_R(G).

Endomorphisms multiply by composition, so P_U=Hom_R(U,G) is a left
E-projective for U in add(G). Let S_a be the simple top of P_(M_a).

**Theorem.** For every chosen a,

    dim Ext^2_E(S_a,P_(M_a)) = 1.                            (1)

The corresponding assertion holds on the right side of E as well.
In particular none of these marked simples has regular-target Ext
supported solely in a degree greater than two, whether or not E is
Gorenstein or the simple has positive self-extensions.

This excludes higher pure marked seeds from arbitrary finite selections
of the two-dimensional modules M_a, including selections across different
q-orbits. It does not exclude other generator summands, a marked regular
vertex, or other ARC mechanisms over these algebras.

The ordinary dimension is (m+1)(m+4). For q=2 and consecutive parameters
1,2,...,2^(m-1), the cases m=2,...,7 therefore have dimensions
18,28,40,54,70,88. A native QPA calculation
checks (1) for all 54 marked simples on the two sides of these six
examples. The uniform theorem is proved below, not inferred from that
finite calculation.

## 1. Hom and Ext between the two-dimensional modules

The basis (1,y) of M_a has actions

    1*x=-ay,      1*y=y,      y*x=y*y=0.

A homomorphism M_a -> M_b sends 1 to c_0+c_1 y with
c_0(a-b)=0. Consequently

    dim Hom_R(M_a,M_b) = 2 if a=b, and 1 otherwise.            (2)

Write w_a=x+ay. The identity w_a w_(qa)=0 and the two-dimensional
right ideal w_a R give exact sequences

    0 -> M_(qa) -> R -> M_a -> 0,
    0 -> M_a -> R -> M_(a/q) -> 0.                           (3)

The injection in the second sequence sends 1 to w_(a/q). The algebra
R is Frobenius: the coefficient of xy gives a nondegenerate associative
pairing. Thus every map from M_a to a projective extends across this
injection, and maps M_a -> M_b factoring through projectives are exactly
the restrictions of maps R -> M_b.

For a map R -> M_b sending 1 to c_0+c_1 y, restriction sends the cyclic
generator of M_a to c_0(a/q-b)y. Its rank in the Hom space is one unless
b=a/q, when it is zero. Using q!=1 in (2), this gives

    dim stableHom_R(M_a,M_b) = 1 if b=a or b=a/q,
                              0 otherwise.

The first sequence in (3) then gives

    dim Ext^1_R(M_a,M_b) = 1 if b=a or b=qa,
                          0 otherwise.                     (4)

Every radical endomorphism of M_a factors through R: End(M_a) has a
one-dimensional radical, equal to the one-dimensional projective-factor
space just computed.

Now consider any radical map h:M_a -> M_b with b among the selected
parameters. Its action by pushout on Ext^1_R(M_a,M_a) is zero:

- For b=a, h factors through a projective.
- For b!=a and b!=a/q, every such h factors through a projective.
- For b=a/q, the target Ext^1_R(M_a,M_b) is zero by (4), since q^2!=1.

Maps into R also give zero, since R is injective. Hence every component
of a radical left add(G)-approximation of M_a kills this self-extension
class.

## 2. Passage to the marked simple

Choose a radical left add(G)-approximation f:M_a -> G_1, and write
C_1=coker f. The map f is injective: an embedding of M_a into its
injective envelope, which belongs to add(R), factors through f.
Applying Hom_R(-,G) gives

    0 -> Hom_R(C_1,G) -> P_(G_1) -> P_(M_a) -> S_a -> 0.

The image at P_(M_a) is its radical by the approximation property.
Because G contains the injective cogenerator R, Hom_R(-,G) is fully
faithful. The two projective terms in this sequence therefore identify

    Ext^2_E(S_a,P_(M_a))
      = coker[Hom_R(M_a,G_1) -> Hom_R(M_a,C_1)]
      = ker[Ext^1_R(M_a,M_a) -> Ext^1_R(M_a,G_1)].             (5)

The second equality is the long exact sequence of (3)'s analogue
0 -> M_a -> G_1 -> C_1 -> 0. Section 1 shows that the map in the kernel
is zero, while its source is one-dimensional by (4). This proves (1).

This argument is the radical-approximation mechanism from the
[single-summand obstruction](2026-10-13-083749-endomorphism-seed-obstructions.md),
applied here to arbitrarily many nonprojective summands. The explicit
Hom and Ext supports are what ensure that the added summands cannot
remove the degree-two class.

For the right-sided assertion, duality identifies E^op with
End_(R^op)(DG). The opposite algebra is R_(q^-1), and, after reversing
the dual basis, D M_a is again the two-dimensional module with parameter
a. Also DR is a regular R^op-module because R is Frobenius. Apply the
same argument with q replaced by q^-1. Its hypotheses are unchanged.

## 3. Dimension and finite checks

The Hom dimensions involving R are dim End(R)=4 and
dim Hom(R,M_a)=dim Hom(M_a,R)=2. Equation (2) therefore gives

    dim E = 4 + 4m + 2m + m(m-1) = (m+1)(m+4).

The [finite manifest](../../../results/auslander-reiten-counterexample/arc-quantum-plane-generators.md)
specifies the six rational examples, native endomorphism-algebra
presentations and the 54 degree-two checks. Those checks support the
construction conventions; the uniform argument covers arbitrary finite
parameter sets and every field satisfying q in k^*, q^2!=1.

## Canonical implications

Finite enlargements by these two-dimensional quantum-plane modules
do not eliminate regular Ext² by adding marked pure-seed generators. This closes a generator
family beyond the earlier single-added-summand theorem. Other generator
modules remain available, and no ARC dimension reduction is established.
