Date: 2026-07-14T18:55:54+09:00
Agent: codex
Type: proof
Campaign: universal-corank-five
Strand: affine depth-two entrance residue
Related strands: affine depth-two cap face; terminal transported square; two-marker rank-changing residue

# Depth-two entrance residue: claimant multiplicity and a local no-go

## Question and scope

The clean affine depth-two cap calculation on

\[
F_2=\{A,P,Q,U,T\}
\]

left the entrance contribution

\[
E_F=-\frac{[A;F_2]}6-\frac{[P;F_2]}6-\frac{[AP;F_2]}6
    +\frac{[AU;F_2]}6+\frac{[APU;F_2]}2.
\]

The previous note decomposed it as

\[
E_F=\partial J_F+\frac{[AU;F_2]}6.
\]

The present calculation asks who can own the remaining positive occurrence
\([AU;F_2]/6\).  It retains support labels, the \(\delta/\gamma\)-strand
labels, and the exactly-once rule for source coefficients.  In particular, the
already transported \(5/6\)-square is not available for a second use.

The conclusions are local to the exact clean nine-role contact and its exact
terminal six-star.  They do not rule out a larger mixed support packet.

## Clean nine-role contact

The \(Q\)-side roles are

\[
V_Q=\{A,P,Q,U,T,X,Z,B,Y\}.
\]

The arrows used below are

\[
\begin{gathered}
B\to X,\quad U\to B,\quad A\to U,\quad Y\to A,\\
Z\to X,\quad U\to Z,\quad X\to U,\quad Y\to X,\quad
U\to Y,\quad Q\to U,\\
Y\to Q,\quad T\to Y,\quad Q\to T,\quad P\to Q,\quad T\to P,
\end{gathered}
\]

with

\[
\tau(B)=A,\quad \tau(Z)=X,\quad \tau(X)=U,\quad
\tau(U)=Y,\quad \tau(Y)=Q,\quad \tau(Q)=T,\quad \tau(T)=P.
\]

The projective roles in this contact are \(A,P\).

At the base cell \(AU\), the only roles which can be available in a
five-support are

\[
\boxed{P,\ Z,\ Y}.
\]

Indeed, \(P\) is available projectively, \(Z\) is available through \(AUZ\),
and \(Y\) is available through \(AUY\).  The roles \(Q,T,X,B\) are not
available from \(AU\).

Thus the coefficient of an \(AU\)-occurrence is determined here by

\[
d(F)=|F\cap\{P,Z,Y\}|:
\qquad
d=1\Rightarrow +\frac16,
\quad d=2\Rightarrow-\frac16,
\quad d=0,3\Rightarrow0.
\]

## Exact claimant multiplicity at \(AU\)

A five-support containing \(A,U\) chooses three roles from

\[
\{P,Q,T,X,Z,B,Y\}.
\]

Consequently the thirty-five support-labelled \(AU\)-occurrences split as

\[
\begin{array}{c|c|c}
d(F)&\#\text{ supports}&\text{coefficient}\cr\hline
0&\binom30\binom43=4&0\cr
1&\binom31\binom42=18&+1/6\cr
2&\binom32\binom41=12&-1/6\cr
3&\binom33\binom40=1&0.
\end{array}
\]

Hence a bare cell-and-weight description has

\[
\boxed{18\text{ positive }[AU;F]/6\text{ claimants}.}
\]

The occurrence on \(F_2\) is therefore not determined by its cell name and
coefficient.  Support and strand labels are essential.

### The one-step star of \(F_2\)

Adjoin one of \(Y,X,Z,B\) to \(F_2\), and inspect every five-facet containing
\(AU\).  After identifying the repeated facet \(F_2\), the exact list is

\[
\begin{array}{c|c|c}
\text{support}&F\cap\{P,Z,Y\}&[AU;F]\text{ coefficient}\cr\hline
APQUT&\{P\}&+1/6\cr
AQUTY&\{Y\}&+1/6\cr
APUTY&\{P,Y\}&-1/6\cr
APQUY&\{P,Y\}&-1/6\cr
AQUTX&\varnothing&0\cr
APUTX&\{P\}&+1/6\cr
APQUX&\{P\}&+1/6\cr
AQUTZ&\{Z\}&+1/6\cr
APUTZ&\{P,Z\}&-1/6\cr
APQUZ&\{P,Z\}&-1/6\cr
AQUTB&\varnothing&0\cr
APUTB&\{P\}&+1/6\cr
APQUB&\{P\}&+1/6.
\end{array}
\]

Thus even the immediate six-support star contains

\[
\boxed{7\text{ positive},\quad4\text{ negative},\quad2\text{ zero}}
\]

distinct \(AU\)-occurrences.  A proposed face transfer must specify which one
it uses.

## The \(F_2\) occurrence is not the \(P_0\) occurrence

The earlier positive occurrence

\[
P_0=\{A,Q,U,X,Z\}
\]

is two support moves from \(F_2\).  A minimal path is

\[
F_2=APQUT
\longleftrightarrow
H_X=APQUX
\longleftrightarrow
P_0=AQUXZ.
\]

The first move lies in \(APQUTX\); the second lies in \(APQUXZ\).  In the
second six-support, the four facets containing \(AU\) are

\[
\begin{array}{c|c|c}
APQUX&\{P\}&+1/6\cr
AQUXZ&\{Z\}&+1/6\cr
APUXZ&\{P,Z\}&-1/6\cr
APQUZ&\{P,Z\}&-1/6.
\end{array}
\]

Therefore \([AU;F_2]/6\) and \([AU;P_0]/6\) are distinct, same-side,
same-sign occurrences.  The support path gives no cancellation and no literal
identification between them.

## The direct opposite seat is never positive

The exact terminal \(S\)-side contact is

\[
V_S=\{B,Z,U,Y,Q,X\},
\]

with arrows

\[
X\to B,Z,Y,\qquad B,Z,Y\to U,\qquad U\to X,Q,\qquad Q\to Y,
\]

and

\[
\tau(X)=Z,\qquad \tau(U)=X,\qquad \tau(Y)=U,
\qquad \tau(Q)=Y.
\]

Here \(B,Z\) are projective.  The strand-role opposite of target \(AU\) is
the base \(BU\).  Its four five-facets in \(V_S\) have the following
availability data:

\[
\begin{array}{c|c|c}
\text{facet}&\text{available roles at }BU&[BU;F]\text{ coefficient}\cr\hline
BZUYQ&Z,Q&-1/6\cr
BZUYX&Z,X&-1/6\cr
BUYQX&Q,X&-1/6\cr
BZUQX&Z,Q,X&0.
\end{array}
\]

In particular,

\[
\boxed{\text{the exact terminal six-star has no positive direct }BU/6
\text{ seat}.}
\]

This is already a sharp no-go for a one-cell opposite-side cancellation of
\([AU;F_2]/6\).

## The only possible terminal kite shadows

To reproduce all five cells of \(E_F\), the root labels force the source-to-
target cell map

\[
\psi:\quad
B\mapsto A,
\quad Z\mapsto P,
\quad BZ\mapsto AP,
\quad BU\mapsto AU,
\quad BZU\mapsto APU.
\]

It preserves the five incidences of this small Hasse kite.  The only terminal
facets containing \(B,Z,U\) are

\[
\begin{aligned}
R_Q&=\{B,Z,U,Y,Q\} &&(\text{omit }X),\\
R_X&=\{B,Z,U,Y,X\} &&(\text{omit }Q),\\
R_{QX}&=\{B,Z,U,Q,X\} &&(\text{omit }Y).
\end{aligned}
\]

On each of \(R_Q,R_X\), the scalar coefficient pattern on the kite is

\[
K_R=-\frac{[B;R]}6-\frac{[Z;R]}6+\frac{[BZ;R]}6
    -\frac{[BU;R]}6+\frac{[BZU;R]}2.
\]

Its pushforward is

\[
\psi(K_R)
=-\frac{[A;F_2]}6-\frac{[P;F_2]}6+\frac{[AP;F_2]}6
 -\frac{[AU;F_2]}6+\frac{[APU;F_2]}2.
\]

The difference from the target is the explicit fork

\[
\boxed{
E_F-\psi(K_R)
=\frac{[AU;F_2]-[AP;F_2]}3.}
\]

With the boundary convention \(\partial(C\to D)=D-C\), this is the exact
Hasse boundary

\[
\boxed{
\frac{[AU;F_2]-[AP;F_2]}3
=\partial\left(
\frac{[A\to AU;F_2]}3-
\frac{[A\to AP;F_2]}3
\right).}
\]

Thus the scalar obstruction is not the fork: the fork is locally exact.  The
obstruction is whether an admissible, unused, decoration-correct terminal kite
exists.

## Decoration and exactly-once audit

### 1. The decoration-correct owner is already spent

On \(R_Q\), the top occurrence \([BZU;R_Q]/2\) has available role \(Q\), on
the required \(\delta_5\)-strand.  This is the unique local terminal top whose
root labels and added-role label match the desired \([APU;F_2]/2\) kite top.

But \(R_Q\) is the earlier terminal facet \(R_0\), and the same occurrence

\[
[BZU;R_Q]/2=[BUZ;R_0]/2
\]

was already used in the transported \(5/6\)-square, where it maps to
\([APQ;F_2]/2\).  Using it again for \([APU;F_2]/2\) would assign two target
claims to one source coefficient.  That violates the exactly-once rule.

### 2. The adjacent scalar copy has the wrong strand

On \(R_X\), the top \([BZU;R_X]/2\) is a distinct support-labelled occurrence,
but its available role is \(X\), on the \(\delta_2\)-strand.  More explicitly,
the source edge

\[
U\to X=\overline{\delta_2}
\]

reflects to

\[
\delta_8=Q\to T,
\]

not to the required \(\delta_5=Q\to U\).  Hence \(R_X\) supplies the same
unlabelled Hasse shadow but not the needed decorated transfer.

### 3. The remaining facet has zero top coefficient

On \(R_{QX}\), the top \(BZU\) has both \(Q,X\) available and coefficient
zero.  The \(BU\) coefficient is also zero.  It cannot supply the target kite.

The other terminal \(+1/2\) cells, \(BUQ\) and \(ZUQ\), do not contain both
terminal roots \(B,Z\).  They therefore cannot own target \(APU\), which
carries both target roots \(A,P\).

The colour tag does not repair this failure: the target cells
\(A,P,AP,AU,APU\) have the required \(S\)-tag, and the source \(Y\)-tag is
also \(S\) on both scalar kites.  The discriminating datum is the available-
strand label.

## Local claimant no-go

Inside the exact terminal six-star, the full target face has two relevant
positive half-weight claims:

\[
[APQ;F_2]/2
\qquad\text{and}\qquad
[APU;F_2]/2.
\]

There is exactly one decoration-correct terminal half-weight owner with both
root labels, namely

\[
[BZU;R_Q]/2.
\]

It is already committed to the first claim by the transported square.  The
only distinct scalar copy, \([BZU;R_X]/2\), has the wrong \(\delta\)-strand.
Therefore the exact local multiplicity is

\[
\boxed{
2\text{ target claims}
\quad/\quad
1\text{ decoration-correct terminal owner},
}
\]

with that one owner already spent.

It follows that there is no once-only, support-labelled, decoration-preserving
face transfer for \(E_F\) contained in this terminal six-star.  The scalar
kite plus the exact fork boundary is not enough to evade the obstruction.

## Comparison with the two-marker \(1/3\) gate

The fork boundary above has total augmentation zero:

\[
\epsilon\left(\frac{AU-AP}{3}\right)=0.
\]

It lies entirely on the \(Q\)-side, along the two rank-one-to-rank-two Hasse
edges \(A\to AU\) and \(A\to AP\), with the same target colour tag.

By contrast, the remaining two-marker packet in
`2026-07-14-184746-codex-two-marker-remaining-rank-changing-residue.md`
has augmentation \(-1/3\) and requires a genuinely external \(+1/3\) current
with rank-, side-, and colour-changing labels.

Consequently the present fork does **not** identify a second copy of that
external \(+1/3\) gate.  The shared denominator is only a scalar resemblance.
It remains open whether a larger mixed global packet couples both residues, but
such a coupling must exhibit the full support and strand labels; the local
fork by itself gives no such mechanism.

## Exact datum needed to continue

Any successful completion must provide one of the following.

1. An unused \(S\)-side support outside the terminal six-star carrying a second
   \([BZU]/2\) occurrence with roots \(B,Z\), available role \(Q\) on the same
   \(\delta_5\)-strand, together with the four lower kite coefficients.  Then
   one could combine its pushforward with the explicit fork boundary.

2. A mixed support-face prism which reallocates the existing
   \([BZU;R_Q]/2\) between the \(APQ\) and \(APU\) targets while simultaneously
   supplying a new decoration-correct replacement owner for the transported
   square.

In either case the packet must also select the particular occurrence
\([AU;F_2]/6\) among the eighteen positive \(AU\)-claimants and preserve the
raw \(Q/S\) sign.  An unlabelled scalar Cech edge cannot do this.

## Status

The local statement is proved: within the exact clean contact and terminal
six-star there is no admissible once-only decorated transfer closing \(E_F\).
The broader affine depth-two entrance residue remains open because a larger
mixed support packet has not been excluded.

## Proposed ledger changes

- Record as `proved/agent` the exact local claimant no-go: the two target
  half-weight claims \([APQ;F_2]/2,[APU;F_2]/2\) have only one
  decoration-correct terminal owner \([BZU;R_Q]/2\), already consumed by the
  transported square; the adjacent scalar copy has the wrong
  \(\delta_2/\delta_8\) strand rather than \(\delta_5\).
- Record the exact residual comparison
  \(E_F-\psi(K_R)=(AU-AP)/3
  =\partial((A\to AU-A\to AP)/3)\).
- Record claimant multiplicities at \(AU\): globally in the clean nine-role
  contact, \(18\) positive, \(12\) negative, and \(5\) zero support-labelled
  occurrences; in the one-step star of \(F_2\), \(7\) positive, \(4\)
  negative, and \(2\) zero.
- Keep the larger mixed support packet open.  Do not identify
  \([AU;F_2]/6\) with \([AU;P_0]/6\), and do not identify the zero-augmentation
  fork with the two-marker external \(+1/3\) gate.
