Date: 2026-09-08T08:28:04+09:00
Agent: Codex; bounded independent audit by /root/audit_two_object_return
Status: proved/agent; the full characteristic-two basis theorem remains open

# Ordinary loops on character support give integral partial lifts

## 1. Hypothesis and conclusion

Let A0=kP be the categorical companion of a basic representation-finite
algebra over an algebraically closed field. Use its normed homogeneous ray
basis and left-to-right composition. Fix a positive primitive ray-weight
character chi. Set Y={b:c_b=chi}, write
R_b=k[q_b]/(q_b^N_b), and take the full corner A_Y=e_Y A0 e_Y.
Assume

```text
q_b is an ordinary quiver loop of A_Y for every b in Y.       (H)
```

Local lengths two are allowed. The hypothesis concerns the full support
corner, not just a selected subset of its vertices.

The structural and integral-presentation assertions hold in every
characteristic. All cohomological conclusions, the bound on the number of
detecting roots, and the basis conclusion assume that the original field
has characteristic two.

We prove that the nonzero-product Leibniz equation group G_chi is free
abelian. In characteristic two this gives zero-pair indicator coverage.
The actual integral derivation presentation H_chi has torsion precisely
one Z/2 for each root with an external nondeep return and an active
zero insertion. In characteristic two there is at most one such root,
and the existing three-object return-chain detector detects its ordinary
Hochschild class. In particular no obstruction remains if every N_b=2.

If (H) holds for every residual character of the companion of an original
representation-finite algebra in characteristic two, that algebra has the
full normed multiplicative-basis conclusion. This is a sufficient class,
not an assertion that (H) holds for every companion.

We use the exact product-mask and labelled-graph presentation from
[the labelled-graph theorem](2026-09-08-070622-two-sided-coefficients-and-labelled-graph-lifting.md).
A chi-shiftable nonidentity ray is L, R, or B according as only its left,
only its right, or both endpoint chi-actions survive. These B rays are
not a subalgebra. A whole ray is the top generator of its whole Hom
bimodule. Write [r] for its coefficient variable, so a weight-chi
cochain sends r to [r] r^+.

## 2. The forest and its two-sided paths

The radical-square-zero separated-graph argument in Section 8 of
[the primitive-return and forest theorem](2026-09-07-202807-primitive-returns-cyclic-corners-and-forest-reduction.md)
applies to any representation-finite basic algebra with an ordinary loop
at every vertex. Thus the nonloop arrows of A_Y form an oriented forest,
with no parallel or opposite pair.

Sections 2–3 of
[the selected forest-corner theorem](2026-09-07-210501-endpoint-and-ray-normalization-in-forest-corners.md)
apply to this forest without their earlier selected-high-root restriction.
Here is why local length two causes no problem. Every loop has the same
positive categorical degree. The two active boundary products in the
forbidden L-before-R path survive the ordinary radical cube because an
alternative longer path inserts at least two loops. The quotient and
its explicit Q_n module family use square-zero loop operators; neither
requires a surviving square q_b^2. Hence the same argument prohibits a
directed forest path with an L-only arrow before an R-only arrow.
Moving loops along the intervening B arrows then proves the same normal
form: a whole cross Hom of length at least two is the bare forest path
between its endpoints. If it is B, every arrow in that path is B.

For every b with N_b>=3, its cyclic return corner S_b is {b}.
Indeed every other vertex of S_b has character chi and factors q_b
inside A_Y, contradicting (H). Thus all cross Homs incident to such b
are external for the chain and nondeep-return theorems below.

## 3. Removing the two-sided arrow coefficients

For integers h_b, the degree-chi inner derivation

```text
D_h=[sum_(b in Y) h_b q_b,-]
```

has coefficient h_b-h_c on a B cross ray b→c, zero on local powers,
h_b on an L ray starting at b, and -h_c on an R ray ending at c.
It is an actual derivation of the full companion over the integers.

The B ordinary nonloop arrows form a subforest. Tree integration therefore
chooses the h_b, as integral linear combinations of these arrow variables,
so that subtracting D_h kills all those coefficients. Keep their original
values as free parameters. This is an invertible integral change of
presentation: D_h satisfies every product equation, and the remaining
normalized variables have the B ordinary nonloop coefficients zero.
It works for G_chi and H_chi alike. Loops q_b have not been gauged away.

Every whole B cross ray f is its bare all-B path, so its normalized
coefficient is zero. The direct B product equations give

```text
[q_b^j]=j z_b,          z_b=[q_b], 1<=j<=N_b-2;
[q_b^i f]=i z_b                                  (1)
```

whenever the indicated ray is chi-shiftable. A variable z_b exists only
for N_b>=3. For i=0 the second formula means zero and needs no z_b.
If a B Hom b→c has length at least three, comparison of q_b f=f q_c
gives z_b=z_c. Its bare forest path has every arrow of length at least
three, since q_b^2 f survives and can slide across that path.
Consequently all these equalities are generated by the long B ordinary
edges, and their quotient is a free lattice Lambda on the connected components
of that subforest, with isolated high vertices retained.

These exhaust the direct B relations. Products of whole B paths are
whole or zero, and proper powers add depths. Whenever a positive power
coefficient must move across a B factor, the successor of the output
being nonzero forces that factor to have length at least three; its
required z-equality is therefore among those just imposed. No relation
involves a nonexistent z_b at local length two.

## 4. Depths in products involving one-sided maps

A one-sided chi-shiftable ray controlled by b has the form q_b^i u
(type L) or u q_b^i (type R), with u whole of the same type. Call
i its depth. The bound in Section 2 of
[the one-sided Hom length bound](2026-09-08-072754-partial-integral-lifts-with-only-local-two-sided-rays.md)
makes i=0 when N_b>=4. It is also zero when N_b=2, whereas at
N_b=3 it can be zero or one. Section 4 of
[the external-chain and return-transport theorem](2026-09-08-074847-external-hom-chains-and-local-two-sided-obstructions.md)
proves that every zero-labelled same-type edge preserves depth, without
assuming that the B rays are local.

We need two further whole-product facts. All comparisons used here are
the external whole-Hom chains of Section 2 of that note; (H) makes
their externality automatic at high roots.

First, let f:b→c be whole and B, b≠c, and let s:c→y be whole
and L. If fs is chi-shiftable, it is whole. Otherwise write
fs=q_b^j u with j>=1 and u whole and L. The one-sided bound
forces N_b=3 and j=1. Compare f,u in the outgoing chain at b.
If f a=u, characters give ell(s)=ell(a)+chi. Here a is nonidentity,
since otherwise u=f would have incompatible types. Endpoint chains and
primitivity make s=a^+, contrary to its being whole. If u a=f,
then u(as)=q_b u; the local nonidentity ray as has character chi
and is therefore q_y. This makes u two-sided, a contradiction.
The dual fact holds for a whole R map followed by a whole B cross map.

Second, let r:b→y be whole and L and s:y→c whole and R, with
b≠c and rs chi-shiftable and B. Its output is whole. If instead
rs=q_b^j f for whole B f and j>=1, compare r,f at b.
Since q_b^(j+1)f≠0, this is a high root. If r a=f, then
rs=q_b^j f=f q_c^j=r(a q_c^j). The nonzero rays s and
a q_c^j have the same endpoints and character, so they coincide.
This makes s a proper endpoint layer, contrary to its being whole.
If f a=r, then

```text
f(as)=q_b^j f=f q_c^j,             as=q_c^j.        (2)
```

The last equality also follows directly from its character and endpoints:
as is a nonzero local ray of character j chi. Moreover q_c^(j+1)≠0.
Since s is R-only, y lies outside S_c={c}. Extract a whole generator
a_0 by writing a=q_c^h a_0; this is possible since q_c a≠0.
Then a_0 s=q_c^(j-h), with 1<=j-h and q_c^(j-h+1)≠0.
The exponent cannot be zero, because maps through y≠c cannot multiply
to the identity. Thus c has an external nondeep return. The theorem in
[the external two-sided exclusion theorem](2026-09-08-080150-nondeep-return-bases-have-no-external-two-sided-homs.md)
forbids its incident external B Hom f, a contradiction.

For proper inputs in either whole-product fact, their endpoint powers
move through the B factors and add. The output depth is the sum of
the input depths. Removing those powers leaves a chi-shiftable whole
base product, so the whole-product facts apply. A positive depth with
shiftable output forces every B factor across which that depth is moved
to have length at least three. In an L,R product with B output,
positive total depth forces the output B Hom itself to have length at
least three. Thus the equalities of z variables needed to move these
depths are exactly those in Section 3.

There is one different kind of B output: a local power from an L,R
product at b. Its inputs are external one-sided rays. A shiftable output
q_b is impossible, since q_b^2≠0 and primitive factorization would make
the two Homs bitransit. This excludes such products at N_b=3 as well
as N_b=2. At N_b>=4 the one-sided bound makes the inputs whole;
the [nondeep-return theorem](2026-09-08-055523-nondeep-return-chains-and-a-three-object-detector.md), Sections 1–3, then forces N_b=4 and output q_b^2.
Call b critical when it has any such external nondeep return.
By the exclusion theorem and S_b={b}, no B cross ray is incident
to a critical root. Its z_b consequently has no long-edge identification
with another root either.

## 5. Every remaining nonzero-product label is a potential difference

After Section 3, the direct B lattice Lambda is free. In the labelled
graph put c_r=[r] on L rays and c_r=-[r] on R rays.
At every noncritical controlling root b choose potentials

```text
p_L=i z_b,             p_R=-i z_b                 (3)
```

on depth-i rays. At local length two these mean zero. At a critical
root, all one-sided rays are whole and we instead choose

```text
p_L=2 z_b,             p_R=0.                     (4)
```

We check the exhaustive nonzero-product table of the labelled-graph theorem.
Zero-labelled same-type edges preserve the root and depth, so their
potential difference is zero. For B,L→L and R,B→R products with cross
B factor, Section 4 gives depth addition; the resulting potential
difference is respectively [B] or -[B], by (1). If one of the
depths is positive, the long-edge equalities justify the change of root
in (3). If all depths are zero, every relevant potential and label
is zero. Critical roots cannot occur on these edges.
Local B factors give the same formulas at one root; a surviving such
edge requires a proper shiftable one-sided output and hence N_b=3.

For an L,R→B product with nonlocal output, the edge is from its
R input to its L input and has label [B]. Section 4 says that
the output depth is the sum of the two input depths. Formula (3)
therefore gives that label as the potential difference, using the
long-edge equality when the sum is positive. Such an edge cannot
touch a critical root. Finally a local B output is q_b^2 at a
critical root; its label 2z_b is precisely (4)'s difference.

Every graph label is therefore its target potential minus its source
potential in the free lattice Lambda. Subtracting these potentials removes
all labels. Integral spanning-forest elimination in the graph yields

```text
G_chi ≅ Z^(B ordinary nonloop arrows)
          ⊕ Lambda ⊕ Z^(nonzero-product graph components).  (5)
```

All summands in (5) are free, so its full two-primary torsion image is
zero. In characteristic two the [exact coverage theorem](2026-09-08-052404-the-exact-obstruction-to-zero-product-coverage.md),
Sections 2–5, therefore gives zero-pair indicator coverage of HH^2(A_F2)_chi.

## 6. Actual derivations and the detecting root

For H_chi add the active zero-pair edges. Each such pair consists of
whole R and L rays controlled by its middle root, by the [first-insertion
theorem](2026-09-08-044232-two-local-diagrams-bound-opposite-endpoint-controls.md), Section 5. At a noncritical root both potentials are zero, so these edges
still have zero label after the change of variables. They cannot create
torsion.

A critical root has no incident B cross ray. All its graph edges and
its z variable are consequently separated from the other controlling
roots. The external chain identifies its whole L variables to c_L and
its whole R variables to c_R. Its return relation is c_L-c_R=2z_b;
an active zero pair adds c_L-c_R=0. With the latter there is exactly
one Z/2 summand, and without it the presentation is free. Thus

```text
Tor H_chi = (Z/2)^(O_chi),
O_chi={b: b has an external nondeep return and an active zero insertion}.
                                                               (6)
```

Now assume the original field has characteristic two. The [integral
Bockstein theorem](2026-09-08-024021-positive-obstructions-are-bocksteins-of-derivations.md), Section 6, gives dim_F2 HH^2(A_F2)_chi=|O_chi|.
The residual-character calculation bounds this by one. The return
transport theorem then supplies the existing detector on at most three
objects for the unique root when it exists. In particular all local
lengths two, or absence of external nondeep returns, gives vanishing.

## 7. Basis consequence and dependency scope

If (H) holds for every residual character of the companion of an
original representation-finite algebra in characteristic two, (5) gives
indicator coverage at all those characters. The already constructed
[independent affine zero-product families](2026-09-08-045217-affine-zero-product-families-and-primitive-critical-characters.md), Sections 2–3 and 5, reach every marking, and their
binary fibres have normed ray bases. Transport to the original algebra
preserves primitive identities and adaptation to every ordinary radical
power; the matrix-unit construction preserves the original nonbasic sizes.
This argument is about the original representation-finite algebra, not
arbitrary unrealized filtered forms.

The forest and forbidden path proof reuse the explicit separated-cycle
and Q_n families. The depth argument retains the external-chain star,
one-sided length-bound tree, nondeep-return diagrams, and exclusion crown,
with their previously recorded dependency costs. The new normalization
is integral tree integration and potential subtraction. No old contour
catalogue, standardness theorem, multiplicative-basis theorem, or computation
is imported. No new literature source is used.

The general problem still permits q_b in rad(A_Y)^2, for example in a
nontrivial cyclic return corner. Such character supports are outside (H).
The theorem must not be applied after deleting vertices without proving
extension to the missing products. General indicator coverage and the full
characteristic-two basis theorem remain open.

## 8. Audit and canonical implications

The bounded independent audit checked the extension of the forest path
proof to local length two, the integral inner-derivation gauge, completeness
of the direct B relations, both whole-product lemmas and proper-depth
reduction, the exhaustive graph potentials, and the isolated-root torsion
formula. The exact-text check found no mathematical gap. Its requested
characteristic restriction on cohomology, the root count, and the basis
conclusions has been made explicit. The promotion check also verified the
combined scope of claim 41 and corrected three proof-section locators.
This is a bounded audit of the new
proof with the declared earlier results; it is not a fresh audit of the
entire characteristic-two program.

Two-sided cross maps are now allowed in a further full-algebra coverage
theorem: the supporting generators must remain ordinary loops in their
full support corner. The previous local-only result remains independently
applicable without this hypothesis. The remaining general problem includes
factorizable supporting generators and nontrivial cyclic return corners.
