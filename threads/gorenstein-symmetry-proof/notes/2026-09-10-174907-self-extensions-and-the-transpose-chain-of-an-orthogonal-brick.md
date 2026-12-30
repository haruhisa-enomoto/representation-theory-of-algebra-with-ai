# The first self-extension and the transpose chain of an orthogonal brick

Date: 2026-09-10T17:49:07+09:00
Agent: /root/fresh_nakayama_route
Status: proved/agent; full proof independently audited by /root and /root/fresh_arc_route
Scope: finite-dimensional algebras, finite LEFT starting modules

Let A be finite-dimensional and write

    O={B: Ext_A^i(B,A)=0 for every i>=0}.

The new finite-injective-dimension theorem supplies a nonzero brick in O
whenever id(_A A)<=2 and O is nonzero. The two tests below start at that
brick. Their calculations themselves do not require the injective-
dimension bound. Neither gives the missing vanishing of its self-Ext.

## 1. The first self-extension returns the same brick

Suppose B belongs to O and End_A(B)=k. Fix a nonzero class
xi in Ext_A^1(B,B), and represent it by the nonsplit exact sequence

    0 -> B --i--> E --p--> B -> 0.                       (1)

Extension closure gives E in O. Apply Hom_A(B,-) to (1). The map
End_A(B)->Ext_A^1(B,B) sends the identity to xi, so it is injective.
Consequently Hom_A(B,E)=k i. Applying Hom_A(-,B) similarly gives
Hom_A(E,B)=k p.

Every endomorphism f of E preserves i(B), because fi belongs to k i.
Write fi=a i and pf=b p. These induced maps give an endomorphism of
the extension (1), so a xi=xi b. Since xi is nonzero and a,b are
scalars, a=b. Subtracting a id_E, the residual map kills i(B) and has
image inside i(B). It is therefore a scalar multiple of i p. Conversely
both id_E and i p are endomorphisms, and i p is nonzero. Thus

    End_A(E)=k id_E direct_sum k epsilon,
    epsilon=i p,       epsilon^2=0,
    End_A(E) is isomorphic to k[epsilon]/(epsilon^2).     (2)

In particular E is indecomposable, and

    im epsilon=ker epsilon=i(B).                        (3)

At id(_A A)<=2 the new square-zero descent takes the largest zero-
regular-Hom submodule of ker epsilon. Here that kernel is already B
in O, so the procedure returns exactly B. It does not return a smaller
nonzero O-module. This is the actual result of that descent on every
nonsplit first self-extension of a split brick, not an example which
drops the full regular-orthogonality hypothesis.

Formula (2) does not imply any vanishing of Ext_A^1(E,E), and a
different operation on E has not been ruled out. The calculation only
closes the immediate first-extension/square-zero loop.

## 2. The complete dual resolution gives finite-pd stable bricks

Now allow any division ring Delta=End_A(B), with nonzero B in O.
Take its minimal left projective resolution

    ... -> P_2 --d_2--> P_1 --d_1--> P_0 -> B -> 0.

Put P*=Hom_A(P,A). Full regular orthogonality, including Hom=0,
says that the entire augmented dual complex is exact:

    0 -> P_0* --d_1*--> P_1* --d_2*--> P_2* -> ... .    (4)

For n>=0 define the actual right module

    Q_n=coker(d_(n+1)*:P_n* -> P_(n+1)*).

Equivalently it is the transpose of Omega^n B obtained from this minimal
presentation. Exactness of (4) gives a finite projective resolution

    0 -> P_0* -> ... -> P_(n+1)* -> Q_n -> 0.            (5)

It is minimal: duals of maps in the radical of the finite projective
category remain radical. The last nonzero term P_0* is nonzero.
It follows that

    pd_(Aop) Q_n=n+1.                                   (6)

The next projective cover is P_(n+2)*->Q_(n+1), and its kernel is
im d_(n+2)*, canonically identified with Q_n by (4). Hence

    Omega Q_(n+1)=Q_n                                   (7)

as actual modules with their minimal covers, not just stable classes.

Here Q_n has NO projective direct summand. To check this separately,
suppose a nonzero projective T were a summand of Q_n. The minimal
projective cover P_(n+1)*->Q_n then decomposes as the identity cover of
T and the minimal cover of its complement. Its kernel is contained in
the complementary projective summand. Since that kernel equals
im d_(n+1)*, dualizing the projective decomposition gives a nonzero
summand T* of P_(n+1) killed by d_(n+1). But d_(n+1) is the minimal
projective cover of its image Omega^(n+1)B, so its kernel is contained
in rad P_(n+1). A nonzero direct projective summand cannot be contained
in that radical: projecting to the summand would give T*=rad T*,
contradicting Nakayama's lemma. This proves the assertion without
discarding projective summands from the defined Q_n.

For completeness, the stable endomorphism calculation uses the usual
two elementary presentation facts. First, syzygy is fully faithful on
the stable category of modules X with Ext_A^{>0}(X,A)=0. A map of
syzygies extends across its source projective cover because
Ext_A^1(X,P)=0 for each projective target P. Two resulting lifts induce
the same stable map, and the same extension argument handles a map
which factors through a projective. Iteration applies since syzygies
retain all positive regular Ext vanishing. Second, transposing minimal
projective presentations gives contravariant stable duality: lift a
module map to its two projective terms and dualize; different lifts
differ by maps which induce projective factors, and transposing again
recovers the original stable map. Thus

    End_st-(Aop)(Q_n)
       =End_st-A(Omega^n B)^op
       =End_st-A(B)^op
       =Delta^op.                                      (8)

The last equality uses Hom_A(B,A)=0, so every map from B through a
finite projective is zero. Since Q_n is projective-free, a decomposition
into two nonzero modules would give a nontrivial idempotent in (8).
Thus every Q_n is indecomposable and is a stable brick. Its ordinary
endomorphism ring is not claimed to be a division ring.

## 3. Exact remaining scope

At left self-injective dimension at most two, failure of SNC therefore
supplies the coherent opposite-side chain (5)--(8) of indecomposable
stable bricks of projective dimensions 1,2,3,..., all with the same
stable division endomorphism ring. This refines the usual construction
of unbounded finite projective dimensions from an all-degree regular-
orthogonal module by retaining the new brick information.

No bound on the dimensions, numbers of generators, or self-Ext of Q_n
has been proved. Finite-dimensionality of A by itself does not supply
such a bound in this argument. The finite-id hypothesis was used only
to obtain the starting brick; it has not killed xi in Section 1 or
terminated (4). In particular this note neither proves the remaining
brick case nor replaces it by an allocated new conjecture.

The current HI/GSC claim catalogs were checked for transpose chains,
stable bricks, and self-extension arguments. Existing transpose facts
and the general SNC-to-opposite-FDC construction remain their original
dependencies; no novelty is claimed for them. The exact additions here
are the retained stable-brick chain and the explicit first-extension
return. A bounded source search found no checked theorem bounding this
particular chain. No new literature theorem is used as a closing step.

Both arguments were independently checked in full by /root and the ARC
agent, including the no-projective-summand proof in Section 2. No algebra
computation or data output is used.

## Canonical implications

Claim 111 retains the opposite-side stable-brick chain supplied by any
brick witness. Its existence is conditional on a Strong Nakayama
counterexample; none is constructed. The first self-extension followed
by square-zero descent returns the same brick. The remaining
self-orthogonality question and the full campaign goal stay open.
