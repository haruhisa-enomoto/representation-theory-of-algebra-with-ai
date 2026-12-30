Date: 2026-09-07T23:17:28+09:00
Agent: Codex; independent audits by /root/audit_two_object_return
Status: proved/agent for the local extension; global localization remains open

# Higher insertion reduction and the independent local audit

## 1. The local theorem with weaker hypotheses

Let A0=kP be the representation-finite categorical companion over
an algebraically closed field, with its normed homogeneous ray basis.
Let b,x be distinct, let r generate the radical of A0(b,b),
and let e:b->x, l:x->b be whole Hom generators. Assume only

```text
e l!=0,              l e=0,
l r^s e!=0 for some integer s>=1.                     (1)
```

Then necessarily

```text
e l=r^2,             l r e!=0,
A0(b,b)=k[r]/(r^N),  N is 3 or 4,
A0(b,x)=span{e,r e}, A0(x,b)=span{l,l r},
A0(x,x)=k[w]/(w^2), w=l r e.                          (2)
```

The weak endpoint actions e w and w l vanish. In particular
no primitivity assumption is needed for this local structural
theorem, and a surviving higher middle insertion automatically
implies that the first insertion survives.

If r e l!=0, then N=4. In characteristic two, when c_b
is the residual character chi_Gamma, the
[two-object detector](2026-09-07-224217-a-two-object-penny-farthing-detector.md)
therefore proves that the whole-line middle family marks Gamma.
The case N=3 has trivial local weight-c_b deformation, as proved
in the [uniform return reduction](2026-09-07-225448-higher-returns-force-an-order-two-corner.md),
Section 4. No occurrence claim for all residual components is made.

## 2. Proof of the extension

Choose the least s>=1 in (1), and write e l=r^a.
The exponent a is positive. If a=1, then r e=e(l e)=0,
a contradiction. Hence a>=2. As before,

```text
r^a e=0,             l r^a=0.                         (3)
```

Both cross Hom spaces are cyclic at b. Indeed, if A0(b,x)
were generated at x, the nonzero left action would have the
form r e=e t^h for h>=1. Then
l r^s e=(l e)t^(hs)=0, a contradiction, without any
primitivity argument. The dual proof handles A0(x,b).
Their lengths m,n consequently satisfy

```text
2<=m,n<=a,            s<min(m,n).                     (4)
```

Write l r^s e=t^d with d>=1, and put q=g(r)>0
for the positive categorical grading. Then

```text
d g(t)=(a+s)q.                                       (5)
```

Every nonzero reverse return has the form l r^i e=t^j
with i>=s, by minimality of s. Its grading gives

```text
j=d(a+i)/(a+s)>=d.                                  (6)
```

If d>=2, neither primitive endomorphism generator is a cross
return: all returns at b start at r^a with a>=2, and
(6) puts every return at x in radical square. Thus the
full two-object corner has the two ordinary loops and opposite
cross arrows. The explicit radical-square-zero quotient family
in the detector, Section 2, contradicts finite representation type.
Hence d=1.

Now g(t)=(a+s)q. Since the cross lengths are at most a,
no cross layer has the weight required for e t or t l;
both vanish. The equality t=l r^s e gives t^2=0.
All other reverse returns vanish because their degrees differ
from that of the only nonzero radical endomorphism t.

Suppose a>=3. Use exactly the six objects in Section 3 of
the uniform return reduction: four b sheets at 0,q,2q,3q,
and two x sheets at g(e)+q and g(e)+(2-a)q. The cross
Hom calculations there use only their cyclic bases at b and
g(l)=a q-g(e), so they remain unchanged. The sheet difference
between the two x objects is (a-1)q, less than
g(t)=(a+s)q; hence no new map joins them. The longest
top path r^3 is nonzero because r^a!=0, and the other
two length-two paths r e,l r are nonzero by (1).

The full corner is therefore the same six-vertex path algebra.
Its explicit infinite family of bricks contradicts finite type
of the grading cover. That finite-type assertion uses the
already proved gradability of every indecomposable companion
module and the fibre-sum argument; it is not inferred from
positive grading alone.

Consequently a=2. Equations (4) force m=n=2 and s=1.
Finally r^2!=0 and r^2 e=0 imply r^4=(r^2 e)l=0,
so N is three or four. This proves (2) and the stated extension.

## 3. Independent audit of the retained local arguments

The fresh agent /root/audit_two_object_return received only the
two local argument files and the citations needed to check them,
without the surrounding conversation or a proposed global proof.
The frozen inputs were the detector and uniform return notes at
commit 2cdb89b0. It then separately checked the concise extension
proved in Section 2 above. It made no repository edits.

The audit found no invalidating gap in those local arguments.
It checked the following load-bearing steps:

- The full two-object multiplication tables and both explicit infinite
  module families, including local endomorphism rings, isomorphism
  invariants, and the full-corner Hom calculation in the grading cover.
- The ordinary weight-chi Hochschild calculation. Normalization relative
  to the split vertex algebra preserves weights and computes ordinary
  cohomology; the resulting invariant is lambda-mu in characteristic two.
- Restriction of the ambient middle family and its ordinary cohomology
  class. For a corner idempotent q, f->q f|_(qA0q) q commutes with
  the ordinary Hochschild differential. Only l e changes locally.
- The length-three case, including its polynomial trivialization, and
  the primitivity-free higher-insertion extension of Section 2.

The source-dependency check found no circular import into these local
proofs. They use the companion's already established endpoint chains,
gradability, middle family, and positive Hochschild comparison. The
normed basis of the supplied A0 is an input; no normed basis for
the original deformed algebra is assumed. No old contour normalization,
standardness theorem, external isolation, or computational certificate
was used to prove the local conclusions.

The audit matched the exact scope of the cited inputs, including
the finite-cover lemma at lines 54–83 of the unequal-endpoint note.
It did not re-audit the complete global endpoint-normalization chain,
all earlier source proofs, universal witness existence, or the full
characteristic-two basis theorem. This is an independent local audit,
not the fresh full-scope audit required to complete the active goal.

## 4. A rejected shortcut in the next localization step

A subsequent draft attempted to prove that every nonzero two-object
restriction of a residual class forces a critical corner. Its
initial reduction was not valid, and the independent audit caught
the gap before canonical promotion.

After endpoint normalization, a cocycle is relative to the full
diagonal algebra R. This implies

```text
mu(l r^i,r^j e)=mu(l,r^(i+j)e),
```

but does not determine these values from mu(l,e). For example,
in the proposed local case e l=r^a, l e=t, c_x=a chi,
the possible value mu(l r^(a-1),e) in k t^2 survives the
support test when t^2!=0. A change of e can affect this
value and mu(e,l) together. The draft's whole-generator calculation
did not control that extra coefficient.

This is a gap in the proposed proof, not a certified counterexample
to the proposed restriction theorem. The draft was moved back to
scratch with its status corrected. Neither the classification of all
two-object restrictions nor injectivity of restriction from the global
positive Hochschild space has been established. The two local detector
proofs and Section 2 are unaffected.

## Canonical implications

The sufficient witness condition now needs only a nonzero return
e l not annihilated by r, a zero reverse return l e, and
some surviving positive insertion l r^s e. The first insertion,
order two, and local nilpotence length four then follow. The local
argument has passed an independent bounded correctness audit. The
global occurrence problem and the full basis goal remain open.
