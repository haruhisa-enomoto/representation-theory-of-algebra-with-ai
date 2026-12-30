# Focused D4 coverage check and correction of the old classical-tilt inference

Date: 2026-10-02T19:40:42+09:00
Agent: Codex (Astra, high)
Status: constructing-agent focused verification; not an independent audit or
owner check. Claim 134 remains proved/agent with a finite certificate.

The owner requested this check before relaying the preceding result. This
note assumes basic hereditary derived-category and tilting theory. All general
statements concern finite-dimensional algebras over an algebraically closed
field. It supplements the [proof and explicit constructions](2026-10-02-192228-d4-extremum-and-nonhereditary-d5-e6-equality.md).

## Exact correction

The inference that the old 17 value-5 classical D4 tilts include
nonhereditary endomorphism algebras was incorrect. ALL 17 are hereditary.
The other three have magnitude 4 and global dimension 2.

The comparison identifies all 20 old records with the new covering records
by their four positive-root dimension vectors. Every matched shift is zero;
the old torsion objects in degree zero and torsion-free objects in degree one
are exactly the new heart objects; the magnitudes coincide. The exact joint
counts (magnitude, global dimension) are (5,1):17 and (4,2):3. Moreover these
are all 20 zero-shift candidates in the new covering set. This is reproducible
with `uv run python experiments/magnitude-module-categories/d4_old_scan_reconciliation.py`.
No old root identifier is assumed to match a new enumeration index.

## Why the covering argument is sufficient

1. Replace B by its Morita-equivalent basic algebra, preserving the module
   category, magnitude and global dimension. A derived equivalence to the
   fixed outward D4 hereditary algebra H sends its four indecomposable
   projectives to four pairwise nonisomorphic summands of a tilting generator
   U. The number four follows from the rank of K_0. Hereditary splitting and
   Gabriel's theorem make each summand one of twelve positive-root modules
   with an integer shift. Repeating a root in different shifts violates the
   nonzero-degree Hom vanishing; repeating it in the same shift violates
   basicness. Thus a four-element root subset is necessary.
2. Every nonzero underlying Hom forces a shift difference zero; every nonzero
   Ext^1 forces difference one. The graph of these equations must be connected
   for a connected End(U): a partition without edges has no maps in any
   degree between its parts and makes End(U) a product. A common shift is
   irrelevant. After normalizing the first shift to zero, connectivity fixes
   every other shift, with inconsistent cycles rejected. Hence no finite
   shift window, amplitude bound or omitted arbitrarily large shifts occur.
3. The script visits all C(12,4)=495 subsets. The 69 compatible connected
   records are a NECESSARY COVER of all true tilting generators. They are
   not asserted to be 69 algebras, 69 Morita classes, or even 69 proved
   generators. Extra formal candidates cannot invalidate a universal bound
   checked on the whole covering set. No converse compatibility theorem or
   presilting-completion argument is used. A silting object with only
   positive-degree vanishing need not represent the regular module of an
   algebra under a derived equivalence and is not the object being covered.
4. For a true tilting generator, Hom(U,X[j]) concentrated in degree zero
   characterizes its module heart. The stored Hom/Ext data enumerate every
   indecomposable in that heart and give its entire Hom-dimension matrix.
   Exact rational inversion gives magnitude. Unit coordinate vectors of
   Hom(U_i,X) identify the simples; their derived Hom groups give all simple
   Ext degrees and hence global dimension. On a formal extra candidate these
   are just computations; their module interpretation is needed only for
   the true generators which the enumeration covers.

No unresolved completeness or mesh-standardness assumption was found in this
focused review. The load-bearing standard inputs and the Euler-form argument
are stated in the preceding proof, and the finite arithmetic still depends
on the recorded script and backend. This is agent verification, not a
literature theorem or mathematically independent verification.

## Characteristic and what was actually computed

The all-characteristic argument uses the uniquely determined Dynkin positive
roots and the oriented Euler form. Hom and Ext^1 cannot both be nonzero:
AR duality and an almost split sequence would produce a cycle of nonzero
nonisomorphisms, contradicting representation-directedness. Thus their
dimensions are the positive and negative parts of the Euler pairing. The
executed QPA calculation over GF(5) checks these integer matrices; it does
not by itself justify extension to arbitrary characteristic.

For D4, the calculation uses complete heart Hom matrices and simple Ext
degrees. It does NOT reconstruct defining relations or compute intrinsic
irreducible spaces for all 69 records. The recorded D4 arrow numbers are
obtained from 2N-chi-4 and are not independent arrow verification. Neither
relations nor irreducibles are needed for the stated D4 conclusion, and no
assumption that a heart AR quiver is an induced subquiver of ZD4 is made.
For the three explicit D5/E6 witnesses, the previous note separately
constructs generators and relations for End(U)^op; direct QPA computations
check the presented algebra's Hom matrix, simple projective dimensions and
actual irreducible-arrow multiplicities over GF(5).

## The precise local operation to investigate next

In a hereditary Dynkin quiver take a pendant oriented arm p->i->l, with l a
sink leaf, i of degree two, and no other arrows at i. Then P_i has length two
and embeds in P_p. In the two established examples the same replacement is

    U = (direct sum of P_v for v != i) + (P_p/P_i).

For D5 take arrows 0->1,0->2,0->3,3->4 and (p,i,l)=(0,3,4).
For E6 take arrows 0->1->2,0->3->4,0->5 and (p,i,l)=(0,1,2).
Both U are explicitly proved tilting in the preceding note. The resulting
End(U)^op has global dimension two and loses one indecomposable and two
AR arrows, so chi=2N-a-n is unchanged: 7 for D5 and 11 for E6.

This identifies a reusable candidate operation rather than a cosmetic
similarity of presentations. Preservation for EVERY such pendant arm has
not been proved. The next narrow question is whether the same two losses
hold in general, and how changed factorizations inside the new heart force
the arrow loss. It is separate from, and does not assume, a global Dynkin
upper bound or maximality of the two examples.

## Canonical implications

The old D4 nonhereditary inference is corrected by exact record matching.
Claim 134's evidence is clarified, not upgraded to independently established
or owner-checked. Claim 135 and the unresolved general D/E bounds are unchanged.
No manuscript edit, claim-105 cleanup, broad new census or independent audit
was performed. No operational blocker remains.
