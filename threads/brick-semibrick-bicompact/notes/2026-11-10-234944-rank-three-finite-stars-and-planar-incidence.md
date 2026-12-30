# Finite stars and planar incidence in rank three

Date: 2026-11-10T23:49:44+09:00
Agent: OpenAI Codex
Status: proved/agent; constructing-agent deduction, not independently audited or owner-checked

Let A be finite-dimensional over an algebraically closed field of arbitrary
characteristic. Write Sigma(A) for its actual two-term silting fan. Assume
A is E-finite and has at most three simple modules.

## Result

Every nonzero cone of Sigma(A) has finitely many cofaces, and its quotient
star is complete. The support is open away from the origin, and the fan is
locally finite at every nonzero covered point. No infinite sequence of
distinct fan rays can accumulate at a covered direction.

If E,L are rigid two-term complexes with Hom(E,L[1])=0, then only finitely
many ambient fan cones have a nonzero intersection with
C=cone([E],[L]). Every point of C is covered. The qualifier “nonzero” is
essential: all cones contain the origin.

## Finite stars

The existing [integral-completeness descent argument](2026-09-23-183733-pairwise-g-convexity-and-integral-completeness.md#integral-completeness-passes-to-jasso-reduction)
shows that Jasso reduction of an E-finite algebra at a nonzero basic
presilting object U is E-finite. That part of the argument does not use
pairwise g-convexity. Its rank is rank(A)-|U|, hence at most two.

The audited [rank-two theorem](2026-11-10-232840-demonet-rank-two-by-bisection-of-generic-extensions.md)
makes this reduction tau-tilting finite; rank-one algebras are already
brick-finite. The standard lattice-fan reduction identifies its finite
complete fan with the quotient star at C(U). Consequently C(U) has only
finitely many cofaces and its transverse directions are all covered.

For x in the relative interior of C(U), these cofaces cover a neighbourhood
of x. To see this, express x with strictly positive coefficients on its
rays. The finitely many quotient cones cover every transverse perturbation.
Choose their finitely many linear lifts; the coefficients of the residual
parallel perturbation remain small, preserving the strictly positive
coefficients of x. Thus their union contains a neighbourhood of x.

The fan intersection property rules out additional cones locally except
faces of these finitely many cofaces. More explicitly, shrink the
neighbourhood to avoid their faces that do not contain C(U). Any other
cone meeting it has a common face with a covering coface through a point
in this neighbourhood; that common face contains C(U), so the other cone
is itself a coface of C(U). This proves local finiteness.

## Finite planar incidence

The audited bisection proof gives finitely many fan cones sigma_1,...,sigma_t
whose union covers C. This is the corrected finite-cover conclusion; do
not assume the stronger ambient-incidence statement from the original
wording of Theorem C.

Suppose a fan cone tau meets C at x!=0. Choose i with x in sigma_i.
The intersection rho=tau intersect sigma_i is a nonzero face of sigma_i
and a face of tau. There are finitely many possible rho, because the
sigma_i form a finite collection. Each such nonzero rho has only finitely
many cofaces by the preceding argument. Therefore only finitely many tau
can meet C away from zero. This supplies the stronger incidence conclusion
in rank at most three without assuming the full higher-rank conjecture.

## Exact obstruction remaining

For rank three, K=S^2 minus the fan support is a closed nowhere-dense set
with no rational direction. Closedness follows from openness of the
covered set; nowhere density follows from integral coverage and density
of rational directions. Coordinate-zero directions are covered by the
finite planar-cover result. Within a mixed orthant, any direction whose
two same-sign coordinates have rational ratio is covered as well: its
positive and negative parts are real multiples of integral vectors.
Thus every missing direction has all coordinates nonzero and an irrational
ratio between its same-sign coordinates.

If K is empty, compactness and the finite neighbourhoods above give a
finite fan, hence brick-finiteness. Nothing here proves K empty. Closed
nowhere-dense sets avoiding the stated rational directions are not excluded
by these properties alone. The unrestricted Demonet target remains open.

## Canonical implications

This is a consequence of the audited rank-two theorem and the existing
E-finiteness-under-reduction argument. It strengthens planar incidence only
in ranks at most three, with nonzero intersection specified. It supplies
neither a rank-three resolution nor unrestricted finite incidence. Preserve
the original authorship of the bisection proof; this note proves the new
finite-star and incidence deduction.
