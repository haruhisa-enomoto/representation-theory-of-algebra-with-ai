# Measuring all translate growth on the injectives

Date: 2027-01-01T01:15:15+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use finite left modules over a tame finite-dimensional algebra A over
an algebraically closed field k, including representation-finite type.
Use dimension |−| over k. Write τ and τ⁻ for ordinary AR translation
and its inverse direction, setting them zero on projectives and
injectives, respectively. Let I be the sum of one of each indecomposable
injective. Put

    u_j = |τʲI|,         N_n = sup_{X≠0} |τⁿX|/|X|.

Here I and X may be decomposable. All constants in the theorem may
depend on A.

**Theorem.** The following limits exist and agree.

    R = lim_n max(1,N_n)^(1/n) = lim_n max(1,u_n)^(1/n).            (1)

If R>1 then for some c>0 and all large b,

    ∑_{b≤j<2b} u_j R^(−j) ≥ c.                                    (2)

Some indecomposable injective attains R as a limsup in this case.
There is also a uniform estimate

    N_n ≤ C (1+n+∑_{0≤j<n}(n−j) u_j^(3/2)).                        (3)

In particular uniform polynomial growth is equivalent to polynomial
growth on the injectives. If the positive translates of I eventually
vanish, growth is at most linear. The inverse direction uses the
projectives, by duality.

For [Butler's problem](../../fd-atlas-problem-resolution/status/FDA23-061.md)
this means that a tame counterexample requires exponential growth of
the translates of the injective cogenerator or the inverse translates
of the projective generator, with an actual limit for that entire
module. We do not know whether even this is possible. A maximum over
finitely many orbits having a limit need not logically imply that a
particular orbit has that limit. When only one injective has infinitely
many nonzero forward translates, (1) does give that conclusion for R>1.

## Removing a finite string of injective translates

Let W_{j,r}=τʲI_r, where I_r runs over the indecomposable injectives.
The nonzero modules at the different pairs (j,r) are distinct, by
applying inverse translates, and may include a terminal projective.
Set U_a=⊕_{0≤j<a,r}W_{j,r}. For modules X,Y let [U_a](X,Y) denote
the maps factoring through add U_a. We have

    dim Hom(X,Y)/[U_a](X,Y) ≤ hom(τ^(−a)X, τ^(−a)Y),               (4)

where hom counts dimensions. For a positive a start with the equivalence
from modules modulo injectives to modules modulo projectives by τ⁻.
The remaining summands of U_a go to the summands of U_{a−1} modulo
projectives. Indeed whenever a successor is zero its predecessor is
zero or projective. Thus after passing to τ⁻ the Hom space in (4)
is a quotient by the ideals of U_{a−1} and the projectives. Dropping
the latter ideal gives the inequality by induction, starting at a=0.

## A filtration with a uniform estimate for each factor

Fix a simple S with projective cover P→S. Use a≥1, and put U=U_a.
We filter the stable Hom test F=Hom(−,S)/[A](−,S). The subfunctor
of maps through projectives is exactly the image from P. We need a
bound for each factor which is independent of every later translate
adjoined to U. Compare the filtration by tests on an
[additive quotient](2026-12-20-164049-boundary-transport-through-additive-quotients.md).

Take a composition series of the right End U-module F(U), starting
at zero. At each step i choose a lift of a generator of the simple
factor supported on one indecomposable summand W_i=W_{j,r} of U.
Represent it by a map W_i→S. Thus exactly dim F(W) of the steps
use any given W, since U is basic and the field algebraically closed.
In particular the number at W is ≤C|W|. Let m be the total number.
Write

    V_i=P⊕W₁⊕⋯⊕W_i,        K_i=ker(V_i→S)

using the chosen maps and the cover. The images from V_i in Hom(−,S),
modulo the image from P, give a filtration of F, terminated by adding
F itself. For 1≤i≤m the ith factor F_i is presented by

    K_i → W_i

using the projection, an epimorphism. Indeed a map to W_i gives zero
in the factor exactly when its composite to S can be cancelled using
the earlier summands. The last factor F_* is presented by V_m→S.
All these tests vanish on projectives. On U, the first m factors give
the simple modules in the chosen series, and F_*(U)=0.

For a test L write l=dim L and l⁻(X)=l(τ⁻X). If X has no summands
in add U, every endomorphism of X through U acts by zero on each
F_i(X) and F_*(X). Indeed F_i is generated from W_i. For X→W_i,
precomposing with U→X gives a radical map between objects of add U,
so the class in the simple factor vanishes. For F_* the assertion
is immediate. By (4) the endomorphism action on each factor therefore
has dimension at most |τ^(−a)X|². Moreover for W_i=W_{j,r},

    f_i(X) ≤ hom(τ^(−j)X,I_r) ≤ C |τ^(−j)X|.                        (5)

Indeed any map X→W_i through U_j is killed, since its final part
is radical on add U. Use (4) at j.

For the bound on the presentation in
[the kernel inequality, (6)](2027-01-01-005426-kernel-bounds-and-linear-resolutions-over-tame-self-injective-algebras.md)
we claim

    f_i(W_i)+f_i⁻(K_i) ≤ C |W_i|,       f_*(S)+f_*⁻(V_m) ≤ C.       (6)

The first term f_i(W_i) is one. For any Z, the dual of F_i(τ⁻Z)
is the kernel of Ext¹(W_i,Z)→Ext¹(K_i,Z) by AR duality. Mapping
from Z=K_i to V_i, the kernel on Ext¹(W_i,−) has dimension bounded
by hom(W_i,S) since V_i/K_i=S. Hence

    f_i⁻(K_i) ≤ hom(W_i,S)+f_i⁻(V_i).

Now τ⁻V_i lies in add U apart from the fixed τ⁻P contribution,
on which f_i≤hom(τ⁻P,S). The simple factor counts just the occurrences
of W_i among τ⁻W₁,…,τ⁻W_i. These come only from W_{j+1,r}, so number
at most hom(τW_i,S)≤C|W_i|, interpreting a missing successor as zero.
Here we use the uniform linear bound on the size of one translate
from the projective presentation. The last test is zero on U and
again the contribution of τ⁻P is bounded. This proves (6).

## Two bounds for one jump

Let p(X)=∑_S dim F(X) with F the stable Hom test into the indicated
simple and the sum over simple isoclasses. For indecomposables other
than projectives this is the length of the top, since all maps to
projectives land in the radical. Thus p≤C|−| and |X|≤C p(X) for X
without projective summands. On arbitrary X put X_n=τⁿX and p_n=p(X_n).
For 0≤b≤a≤n with a≥1 we obtain

    p_n−p_{n−1} ≤ C |X_{n−a}| (1+∑_{0≤j<b} u_j^(3/2))
                   + C ∑_{b≤j<a} u_j |X_{n−j}|.                   (7)

It suffices by additivity to use one indecomposable X. If X_n is zero
or projective, the inequality is immediate. Otherwise X_n has no
summand in add U_a, and τ^(−j)X_n≅X_{n−j} for j≤a. On each factor
the kernel inequality and (6) bound the increase by C|X_{n−a}|√|W_i|
or C|X_{n−a}| for the last factor. For j≥b use (5) instead. Sum with
the multiplicity bounds, noting that ∑_r |W_{j,r}|^(3/2)≤u_j^(3/2).
This proves (7).

Taking b=a=n and summing the successive jumps gives (3). An
indecomposable terminal projective has bounded dimension, so does
not affect this estimate, and decomposable inputs follow by additivity.

## Recovering the maximal rate

Submultiplicativity gives the first limit in (1). If R=1 then
u_n≤|I|N_n proves the other assertion. Suppose R>1 and put

    M_n=sup_{X≠0} p(τⁿX)/|X|.

We have M_n≤C N_n and N_n≤C(1+M_n) since terminal projectives
have bounded size on indecomposables. Given 1<s<R, take arbitrarily
large n at which M_n s^(−n) sets a new record. Then for j≤n,

    M_{n−j} ≤ s^(−j) M_n.

Fix b≥1 and take a=2b. Divide (7) by |X| and take the supremum,
moving p_{n−1} to the right first. Divide by M_n and pass along
these records, which removes the bounded terms from N_{n−j}.
Finally increase s to R. With the same constant for all b we get

    1−R^(−1) ≤ C R^(−2b)(1+∑_{0≤j<b} u_j^(3/2))
                 + C ∑_{b≤j<2b} R^(−j) u_j.

The first term tends to zero, since for each t>R we have N_j≤C_t tʲ
and we may take t^(3/2)<R². This proves (2).

For every large b, choose j in [b,2b) with u_j≥c Rʲ/b. Since
u_j≤N_{j−b}u_b we obtain

    u_b ≥ c Rᵇ (R/t)ᵇ / (b C_t).

Taking roots and letting t decrease to R proves the second limit
in (1), without a limsup qualification. The limsup assertion for an
individual injective follows by taking a finite sum in u_n.

In particular R agrees, when R>1, with the largest eigenvalue
on the cone from the [boundary of Hom profiles](2026-12-20-145434-translation-on-limits-of-hom-dimensions.md).
The upper bound by N_n passes to all boundary profiles. For equality
use the limsup of the single injective orbit and the eigenprofile
construction there.
