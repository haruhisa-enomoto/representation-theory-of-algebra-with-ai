Date: 2026-09-08T13:18:35+09:00
Agent: Codex; bounded independent audit by /root/audit_two_object_return
Status: proved/agent; general indicator coverage remains open

# Complementary paths force endpoint nondeep returns

## 1. The strengthened whole-input theorem

Let A0=kP be an actual categorical companion over an algebraically closed
field of any characteristic. Fix a positive primitive ray-weight character
chi, with local generators q_x of that character and nilpotence indices
N_x. Use left-to-right composition and the endpoint-action types L,R,B.
A whole ray generates its entire endpoint Hom bimodule.

Suppose whole rays r:x→y of type L and s:y→z of type R
have nonzero, proper, chi-shiftable product. Then at least one endpoint
has an external nondeep return through y: its whole outgoing and
incoming generators e,l satisfy q e l≠0.

The [whole-product theorem](2026-09-08-123852-proper-whole-products-and-cyclic-return-corners.md)
already makes the output B and places x,z in the same high
cyclic return corner S, with y outside S. Consequently the
[nondeep-corner theorem](2026-09-08-090715-nondeep-returns-bound-their-whole-cyclic-corners.md)
applies to that S: every vertex has local length three or four,
and every exterior Hom whose chi-action at its endpoint in S survives
has dimension two.

If x=z, the product is q_x² and N_x=4. If x≠z, write

```text
rs=q_x^j f=f q_z^j,
```

where f is the whole internal generator. Then j is one or two.
At depth one at least one endpoint has length four, and every
length-four endpoint has a nondeep return through y. At depth two
both endpoint lengths are four and at least one endpoint has such
a return. Thus the depth-one case with both endpoint lengths three,
left open by the earlier depth bound, cannot occur.

The proof below treats every j≥1 with one complementary internal path.
It does not use the earlier depth-bound argument or its original spine.
It neither supplies an active zero insertion nor proves indicator coverage.

## 2. Whole closing maps under the contrary assumption

The local case is already in the whole-product theorem, so assume x≠z.
Let g:z→x be the whole complementary internal ray. The
[primitive-return theorem](2026-09-07-202807-primitive-returns-cyclic-corners-and-forest-reduction.md),
Sections 3–5, gives

```text
f g=q_x,       g f=q_z,
max(N_x,N_z)-1 ≤ dim A0(z,x).
```

The surviving successor q_x^(j+1)f implies N_x,N_z≥j+2≥3. In particular
g f g=q_z g≠0. Suppose neither endpoint has an external nondeep
return through y. The closing maps satisfy

```text
r(sg)=q_x^(j+1)≠0,       (gr)s=q_z^(j+1)≠0.        (1)
```

We show sg is whole; the argument for gr is dual. If it
had a proper x-endpoint layer, sg=h q_x^a with h whole and a≥1,
then cancellation would give

```text
r h=q_x^(j+1-a),       q_x r h≠0.
```

The exponent must be positive, since a product through y cannot be
an identity. Its next power survives because j+2-a≤j+1<N_x. This
would be an external nondeep return through y, contrary to assumption.

It remains to exclude a proper layer from the y endpoint. The
whole Hom of r is cyclic at x: primitivity makes a generating
y action together with its surviving x action two-sided, contrary to L.
If N_x≥4, the
[universal one-sided bound](2026-09-08-090715-nondeep-returns-bound-their-whole-cyclic-corners.md),
Section 2, makes that Hom two-dimensional. Every nonzero outside radical
action on it would then be the first x action, of weight chi,
again making r B. Hence the y radical annihilates r and cannot
supply a proper layer of sg in the nonzero product (1).

If N_x=3, then j=1. Suppose instead sg=q_y^a h, a≥1, with
h whole. Here q_y denotes the outside local generator, whose character
may differ from chi. The nonzero r q_y must have the form q_x^d r.
Here d≥2: d=1 would give c_y=chi and make r B. Thus

```text
r(sg)=q_x^(ad)(rh)=q_x²,       ad≥2.
```

The nonzero local return rh would have weight (2-ad)chi≤0, impossible
for a product through the distinct object y. This excludes the remaining
proper endpoint layer. Endpoint generation exhausts the possibilities, so sg
and, dually, gr are whole.

There can also be no factorization r=f a. It would give
as=q_z^j with surviving q_z^(j+1). Whole-segment extraction from r,
proved in Section 4 of
[the simple-path theorem](2026-09-08-062049-square-zero-loop-ideals-and-simple-path-equations.md),
makes a whole; the product masks make it L. This would be
an external nondeep return at z. Dually s=b f would give one
at x. These exclusions hold for every j≥1.

## 3. Excluding a small local ray at the outside vertex

In the full corner on x,y,z, the rays r,s,f are ordinary
arrows. The only possible nonlocal factorization of r would be through z,
which Section 2 excludes; local radical factors give proper layers. The
argument for s is dual. A factorization of f through y has
whole input generators r,s and therefore has output at least as deep
as rs=q_x^j f. It cannot equal f. Local radical factors cannot
produce its whole layer either.

Suppose the local ring at y contained a ray of weight j chi.
Its radical generator would have weight m chi for an integer 1≤m≤j,
by primitivity. This generator is an ordinary loop of the three-object
corner. Every return through x starts with the whole sg and r,
whose weights sum to (j+1)chi; every return through z starts with
s and the whole gr and has the same lower bound. Adding
endpoint powers only increases degree. These returns, and products of local
radical elements, cannot produce the smaller generator.

The radical-square-zero quotient retaining r,s,f and that y-loop has an
explicit infinite family of indecomposables. Put k at x,z and k² at y;
let r=(0,1)^tr, s=(1,0), the y-loop be [[0,0],[1,0]], and
f=lambda. All products of two radical maps vanish. Every endomorphism
has the same scalar a at x,z and matrix [[a,0],[d,a]] at y,
so its ring is k[epsilon]/(epsilon²). An isomorphism at two parameters
has a≠0, and its f equation makes the parameters equal. This
contradicts finite type. There is therefore no local y-ray of weight
j chi. No assumption that the whole local ring is scalar is used.

## 4. The complementary six-vertex tree

Write F=weight(f), E=weight(r), H=weight(s), and G=weight(g).
Then G=chi-F and H=j chi+F-E. In the
[full-weight separating finite cover](2026-09-08-111005-essential-whole-contours-have-two-sided-primitive-action.md),
Section 2, retain

```text
B0=(z,F),            B1=(x,chi),
B2=(z,F+chi),        B3=(x,2chi),
Y−=(y,E+(1-j)chi),  Y+=(y,E+chi).
```

The cover uses a positive integer weight separating every actual ray weight
from unequal retained differences, and a modulus excluding wraparound. Negative
displayed heights are permitted. The six lifts are distinct. The four
spine lifts have strictly increasing categorical heights, since f,g have
positive degree and fg=q_x.

They have the tree maps

```text
B0 → B1 → B2 → B3,
     ↓     ↑
     Y+    Y−,
```

with spine images g,f,g and leaf images r,s. Every path survives:
the maximal paths have images gfg, gr, and sg, all nonzero by
Section 2. Unlike a spine using q_x,f,q_z, this complementary spine
works at depth one too.

The following table checks every Hom between a spine lift and an
outside lift. The selected map is listed first; each other entry gives
the amount by which its required weight lies below the indicated whole
ray. Every listed amount is positive for j≥1.

| Direction | Selected map | Missing maps and their weight deficits |
| --- | --- | --- |
| z lifts to y lifts | B0→Y+ is gr | B0→Y−: j chi; B2→Y+: chi; B2→Y−: (j+1)chi, all below gr |
| x lifts to y lifts | B1→Y+ is r | B1→Y−: j chi; B3→Y+: chi; B3→Y−: (j+1)chi, all below r |
| y lifts to z lifts | Y−→B2 is s | Y−→B0: chi; Y+→B2: j chi; Y+→B0: (j+1)chi, all below s |
| y lifts to x lifts | Y−→B3 is sg | Y−→B1: chi; Y+→B3: j chi; Y+→B1: (j+1)chi, all below sg |

Among the spine lifts the forward Homs are exactly its path maps and
the reverse differences have negative degree. The possible Y−→Y+ map
would have local weight j chi, excluded in Section 3; its reverse
has negative degree. Endomorphisms of a retained lift have only weight-zero
identities. This exhausts the full corner.

Full-weight separation makes each retained Hom at most one-dimensional.
Thus the corner is exactly the path algebra of the displayed tree.
Its explicit infinite brick family is the one in Section 3 of
[the six-object return argument](2026-09-07-225448-higher-returns-force-an-order-two-corner.md):
put k² at B1,B2, k at the four leaves, and the identity
on the central edge. Use incoming columns (1,0)^tr and (0,1)^tr
at B0,Y−, and outgoing rows (1,1) and (1,lambda) at B3,Y+.
The fixed lines make the central endomorphisms a common scalar, and
the last row distinguishes lambda. This contradicts finite type of the
cover and its full corner.

The contrary assumption is impossible. Every proper shiftable whole LR product
therefore has an endpoint nondeep return through y.

## 5. Consequences and their limits

The [nondeep-return theorem](2026-09-08-055523-nondeep-return-chains-and-a-three-object-detector.md)
makes that endpoint length four. The whole-corner theorem then gives
N_c in {3,4} for every c in S and dimension two for
every exterior Hom with a surviving action at its endpoint in S.
Since N_x,N_z≥j+2, the nonlocal depth j is at most two.
At depth two both endpoint lengths are four. At depth one the
endpoint whose return was just proved has length four, excluding the
previously remaining pair N_x=N_z=3.

At depth one, every endpoint of length four has its own nondeep
return through y. For example N_x=4 gives r(sg)=q_x² and q_x³≠0.
A proper y layer in sg is killed by the two-dimensional Hom of r;
a proper x layer would instead give a primitive return through y,
forbidden by primitive factorization. Thus sg is whole and this is
a nondeep return at x. The opposite argument applies at z. At
depth two only the at-least-one-endpoint assertion has been proved.

There are two further separations from the length-three phenomena in the
preceding proper-product results. A proper BL output requires a one-sided
Hom of dimension three. So does an LR product with B output and
a proper input, by Section 6 of
[the proper-input theorem](2026-09-08-125807-depth-two-bound-for-one-sided-excursions.md).
Their controlling length-three vertices cannot belong to a corner containing
any external nondeep-return base: that would contradict the whole-corner
one-sided Hom bound. The separate proper-input theorem still places those
LR endpoints in different cyclic return corners.

These distinctions remove the deep whole-input excursion from the unresolved
list. They do not prove compatibility of the remaining length-three module
actions, the nonzero-product equations at a nondeep corner, or an active
zero insertion at every residual character.

## 6. Audit and proof dependencies

The bounded independent audit checked the closing maps in the presence of
outside radical actions, the ordinary three-object corner, its separated-square
quotient, and every six-lift Hom difference. It checked both the initial
depth-one proof and the unified version for every j≥1. The latter
uses the same tree shape and explicit family and does not depend on
the preceding depth bound or its q_x,f,q_z spine. The source interfaces
for the cover, primitive returns, whole segments, one-sided bound, and
nondeep-corner consequences were retained at their cited scopes.

No computer calculation, new source, generated list, or global normalization
theorem enters. The structural theorem still carries the previously declared
local-diagram cost of its inputs. This is a bounded proof audit, not
a fresh audit of the full characteristic-two construction.

## Canonical implications

Every proper whole LR product with surviving chi-action now lies in a
cyclic corner with an endpoint nondeep return. The earlier possible deep
length-three whole-input case is excluded by the complementary tree. Proper
length-three one-sided transport and proper-input LR products with B output
belong to corners without such a base. General indicator coverage and
the full normed-basis theorem remain open.
