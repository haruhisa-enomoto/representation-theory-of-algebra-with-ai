Date: 2026-09-08T12:58:07+09:00
Agent: Codex; bounded independent audit and separated-square witness by /root/audit_two_object_return
Status: proved/agent; general characteristic-two indicator coverage remains open

# A depth-two bound for one-sided excursions

## 1. Setting and conclusions

Let A0=kP be an actual categorical companion over an algebraically closed
field, in any characteristic. Fix a positive primitive ray-weight character
chi. Write q_x for a local generator of that character, N_x for
its nilpotence index, and S_x for its cyclic return corner when
N_x≥3. Composition is left to right. Types L,R,B mean that only
the left, only the right, or both endpoint chi-actions survive.
A whole ray generates its entire endpoint Hom bimodule; its depth is
zero, and multiplication by j endpoint generators gives depth j.

Let r:x→y have type L and s:y→z type R. Suppose their
product is nonzero, proper, and chi-shiftable. The
[whole-product theorem](2026-09-08-123852-proper-whole-products-and-cyclic-return-corners.md)
already handles the case of whole inputs: the output is B, and
its endpoints belong to the same high cyclic return corner, with y
outside it. A local output is the external nondeep return q_x²
at N_x=4. Here we prove the following further restrictions.

* For whole inputs and x≠z, write rs=q_x^j f=f q_z^j,
  where f is whole B. Then j is one or two, and
  N_x,N_z belong to {3,4}. At depth one, every endpoint of length
  four has an external nondeep return through y. Depth two
  forces N_x=N_z=4 and at least one endpoint nondeep return.
  Without an endpoint nondeep return, j=1 and N_x=N_z=3.
* If at least one input is proper and the output is B, then
  N_x=N_z=3, the total input depth is one, and the product
  of the two whole input generators is a whole B ray f.
  The input Homs and output Hom all have dimension three. The
  endpoints lie in different cyclic return corners, and rs=q_x f=f q_z.

The first assertion does not locate a nondeep return at every vertex
of the common corner. In its depth-one, length-three case, closing the
excursion gives only a deep return. The second assertion concerns B
outputs explicitly; it does not classify all products with proper inputs.
Neither assertion solves the global nonzero-product equations.

## 2. Absence of endpoint nondeep returns makes the closing maps whole

Take whole r,s with x≠z, and let f:x→z and g:z→x be
the whole internal generators, so fg=q_x and gf=q_z. Suppose j≥2,
and suppose neither x nor z has an external nondeep return through y.
We will derive a finite-type contradiction.

Since q_x^(j+1)f=f q_z^(j+1)≠0, both local lengths are at least
j+2≥4. The [one-sided Hom bound](2026-09-08-090715-nondeep-returns-bound-their-whole-cyclic-corners.md),
Section 2, makes both input Homs two-dimensional. Their y-radical actions
vanish. Indeed, if the y endpoint generated either whole Hom, its
surviving chi-action and primitivity would make it B. Its other possible
nonzero radical action on a two-dimensional chain would have weight chi
and would again make it B.

The closing maps satisfy

```text
r(sg)=q_x^(j+1)≠0,       (gr)s=q_z^(j+1)≠0.        (1)
```

Both sg and gr are whole. To prove this for sg, a proper
layer from its y endpoint would be annihilated by r. Otherwise, if
sg=h q_x^a for a whole generator h and a≥1, homogeneous cancellation
gives

```text
r h=q_x^(j+1-a),       q_x r h≠0.                 (2)
```

The exponent is positive, since a radical product through y cannot be
an identity, and its next power survives because j+2-a≤j+1<N_x.
Thus r,h would be an external nondeep return through y, contrary
to assumption. Endpoint generation exhausts these possibilities. The opposite
argument makes gr whole.

There is also no factorization r=f a. Such a factorization would give
as=q_z^j with surviving next power q_z^(j+1). The whole-segment theorem
in Section 4 of
[the simple-path note](2026-09-08-062049-square-zero-loop-ideals-and-simple-path-equations.md)
makes a whole, and the product masks make it L. This would
be an external nondeep return at z. Dually s=b f would give
one at x. These arguments retain the full next-power nonvanishing.

## 3. The outside vertex has no local ray of weight j chi

Work in the full corner on x,y,z. The rays r,s,f are ordinary
arrows there. A nonlocal factorization of r could only pass through z,
and the preceding section excludes r=f a; local radical factors give
proper layers. The argument for s is dual. A factorization of f
through y is a product of endpoint layers of its whole generators
r,s, so is zero or at least as deep as rs=q_x^j f.
It cannot equal f. Its local radical factorizations are proper as well.

Suppose the local ring at y contained a ray of weight j chi.
Primitivity of chi makes its radical generator have weight m chi for
an integer 1≤m≤j. This generator is an ordinary loop in the
three-object corner. Every return through x starts with the whole sg
and r, whose weights sum to (j+1)chi; through z the whole
s and gr give the same lower bound. Further endpoint factors have
positive degree. The generator also cannot factor into two local radical
elements. Thus none of these factorizations produces its smaller weight.

Pass to radical square zero and keep precisely r:x→y, s:y→z,
f:x→z and this ordinary y-loop. This quotient has an explicit infinite
family of indecomposables. Put k at x,z and k² at y, and use

```text
r=(0,1)^tr,       s=(1,0),
loop at y = [[0,0],[1,0]],       f=lambda.
```

Every product of two radical maps is zero. An endomorphism has the
same scalar a at x,z and matrix [[a,0],[d,a]] at y. Its
endomorphism ring is k[epsilon]/(epsilon²), hence local. An isomorphism
between two parameters has a≠0, and the f equation forces their
parameters equal. This contradicts finite representation type.

Consequently there is no local y-ray of weight j chi. Only this
particular weight is excluded; no scalar-endpoint hypothesis has been imposed.

## 4. A full six-vertex tree excludes j at least two

Let F=weight(f) and R=weight(r), so weight(s)=j chi+F-R.
Use the finite grading cover of
[the full-weight separation lemma](2026-09-08-111005-essential-whole-contours-have-two-sided-primitive-action.md),
Section 2. It separates all actual ray weights from the unequal
retained differences and chooses the modulus to avoid wraparound. Negative
displayed heights are allowed. Retain the six distinct lifts

```text
B0=(x,0),             B1=(x,chi),
B2=(z,chi+F),         B3=(z,2chi+F),
Y+=(y,R+chi),         Y−=(y,R+(1-j)chi).
```

They have the path maps of the tree

```text
B0 → B1 → B2 → B3,
     ↓     ↑
     Y+    Y−,
```

with spine arrows q_x,f,q_z and leaf arrows r,s. Every oriented
path survives. The maximal ones are q_x² f, q_x r, and s q_z;
the first survives because j≥1 and the original output has a successor.

Here is the complete exclusion of additional Homs.

* Between x,z lifts the maps are exactly the displayed internal paths;
  reverse differences have negative categorical degree.
* B0,B1→Y− would lie below the whole r by (j-1)chi or
  j chi. The maps Y+→B2,B3 would lie below the whole s
  by j chi or (j-1)chi. Here j≥2 is essential.
* B2,B3→Y+ would lie below the whole gr by chi or 2chi;
  Y−→B0,B1 would lie below the whole sg by 2chi or chi.
  Maps from a z lift to Y− have still smaller weights, and
  maps from Y+ to an x lift have negative degree.
* Y−→Y+ would have local weight j chi, excluded in Section 3.
  Its reverse has negative degree. No retained lift has a nonidentity
  endomorphism of weight zero.

Each retained Hom is at most one-dimensional by full-weight separation.
Thus the entire corner is the path algebra of this tree, with no
additional relation: it has no parallel oriented paths and every path
image is nonzero.

This is exactly the six-vertex tree in Section 3 of
[the higher-return reduction](2026-09-07-225448-higher-returns-force-an-order-two-corner.md).
For clarity, its infinite brick family puts k² at B1,B2 and k
at the four leaves, makes the central map the identity, and uses
incoming columns (1,0)^tr,(0,1)^tr at B0,Y− and outgoing rows
(1,1),(1,lambda) at B3,Y+, respectively. The fixed lines force both
central endomorphisms to be the same scalar; the final row distinguishes
lambda. This contradicts finite type of the grading cover and its corner.

Therefore j≥2 forces an external nondeep return through y at x or z.
No additional diagram shape or classification theorem enters this contradiction.

## 5. The depth and length bounds

If j≥2, Section 4 gives a nondeep return at one endpoint. The
[nondeep-return theorem](2026-09-08-055523-nondeep-return-chains-and-a-three-object-detector.md)
makes that endpoint length four, and the
[whole-corner bound](2026-09-08-090715-nondeep-returns-bound-their-whole-cyclic-corners.md),
Sections 2–5, bounds every local length in its cyclic corner by four.
Since N_x,N_z≥j+2, it follows that j=2 and N_x=N_z=4.

Suppose j=1. Both endpoint lengths are at least three. If N_x≥4,
the two-dimensional one-sided Hom gives q_x²r=0, whence

```text
q_x³ f=q_x²rs=0,       q_x² f≠0.
```

Thus the internal Hom of f has length three. The primitive-return
bounds, Section 3 of
[the cyclic-corner theorem](2026-09-07-202807-primitive-returns-cyclic-corners-and-forest-reduction.md),
give N_x,N_z≤4. If N_x=3, those same bounds give N_z≤4.
Hence both endpoint lengths belong to {3,4}.

At N_x=4, equation r(sg)=q_x² has the surviving next power q_x³.
Its reverse factor sg is whole: a proper y layer is annihilated
by r, while a proper x layer would produce a primitive return
through y, forbidden by Section 7 of the cyclic-corner theorem. Thus
this is an external nondeep return at x. The dual proof applies
to N_z=4.

For j=1 and N_x=N_z=3, the closures in (1) give q_x²,q_z²,
whose next powers vanish. They do not produce a nondeep-return detector.
This is the remaining whole-input case without an endpoint return.

## 6. Proper inputs force different length-three corners

Now suppose r,s are L,R rays with B shiftable output, and at
least one input is proper. Write

```text
r=q_x^a r0,       s=s0 q_z^b,       a+b≥1,
```

where r0,s0 are whole of the same types. The surviving successor
of rs forces both endpoint actions on t0=r0s0 to be nonzero.
Thus t0 is B. Write t0=q_x^j f=f q_z^j for whole B f,
j≥0. Its two-sided actions move the outer powers, giving

```text
rs=q_x^(a+b+j) f=f q_z^(a+b+j).
```

If a>0, the proper one-sided depth bound from the whole-product theorem
makes N_x=3. Nonzero successor then gives a+b+j≤1. If b>0,
the dual argument gives the same inequality. Consequently a+b=1, j=0,
and rs=q_x f=f q_z.

The surviving q_x²f=f q_z² forces q_x²r0 and s0 q_z² to be
nonzero. Both one-sided whole Homs therefore have dimension at least three.
The universal one-sided bound forces N_x=N_z=3, so each of those
Homs, and the Hom of f, has dimension exactly three.

The endpoints are distinct: otherwise the whole product r0s0=f would
be an identity, impossible for nonidentity rays. If x,z belonged to
the same cyclic return corner, choose f g=q_x. Then

```text
r0(s0 g)=q_x,       q_x²≠0.
```

Primitive factorization would put y in S_x, contrary to r0 being L.
Thus their high cyclic return corners are different. No next-power
hypothesis beyond the displayed q_x²≠0 is being suppressed.

## 7. Audit and dependencies

The bounded independent audit checked whole closing maps, annihilation of
the outside radical, the ordinary-arrow and ordinary-loop claims in the
three-object corner, and every omitted Hom between the six retained lifts.
It matched the finite-cover and six-tree interfaces to the cited earlier
proofs and supplied the explicit separated-square witness in Section 3.
It also checked the depth deductions, all surviving powers, and the
proper-input lemma, including its distinction between the same and different
cyclic-corner cases. Its scope is these new structural arguments, not a
fresh audit of the entire characteristic-two program.

The proof reuses endpoint chains and masks, the universal one-sided bound,
whole-segment extraction, primitive returns, and the existing nondeep-return and
whole-corner bounds. The six-tree and separated-square contradictions have
explicit module families above. No computer calculation, new literature input,
old contour catalogue, or global normalization theorem is used.

## Canonical implications

The remaining whole-input excursions without an endpoint nondeep return now
have exactly depth one and local length three at both ends. For LR
products with B output, proper inputs instead force length-three Homs between
different return corners. This
sharpens the geometry of the remaining nonzero-product equations; compatibility
of those equations, indicator coverage in general, and the full characteristic-
two normed-basis theorem remain open.
