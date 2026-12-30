# One nonzero tensor forces a test for all finite projective dimensions

Date: 2026-12-24T13:20:39+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

An algebra K will provide an injective simple of infinite grade.
An unrelated algebra H will provide a tensor product whose
vanishing we want to test. The result below turns the latter
test into a dichotomy for **all** modules over K⊗H. It is what
lets a construction of one counterexample also control the
absence of other counterexamples.

Use finite-dimensional algebras and finite modules over a field k.
Write J_R for the radical of R, R₀=R/J_R, and grade for the
least degree of nonzero Ext into the regular module, including
degree zero. Use ∞ if there is no such degree. Write ⊠ for
external tensor product over k.

## 1. Statement

Take K basic with a one-dimensional injective simple left
module S of infinite grade. Let e be its vertex and put f=1−e.
Then eK=k e. In particular all modules killed by f are sums
of S. Take H split basic with vertices 1,…,m in order, so

    e_i H e_j=0 for i<j,           e₁ H=k e₁.

Write N for the one-dimensional injective simple at 1, u=e₁,
v=1−u. For i>1 assume that e_i H e_i has radical square zero
and the dimension r_i of that radical is strictly greater than
dim K. Finitely many arrows or relations going forward are
otherwise arbitrary.

Set A=K⊗H and U=S⊠N. For any finite right H-module Y put

    V = (K₀ ⊠ vH) ⊕ (fK ⊠ H₀) ⊕ (K₀ ⊠ Y).                             (1)

Then the following dichotomy holds.

* If Y ⊗ᴸ_H N=0 then V ⊗ᴸ_A U=0, where U is an injective
  simple of infinite grade and infinite projective dimension.
* If Y ⊗ᴸ_H N≠0, then for **every** finite left module X,

      X has finite pd   ⇔   Tor^A_j(V,X)=0 for all large j.            (2)

  The same holds for every bounded finite complex, with finite
  pd replaced by perfection and the condition on the right by
  boundedness of V ⊗ᴸ_A X.

In the second case adding arbitrary finite direct summands to
V preserves (2). This statement needs no uniform bound on the
first nonzero tensor group with N. For the first case, extra
summands must of course still annihilate U if one wants the
same conclusion.

Indeed U is injective by dualizing a simple right projective.
Tensoring resolutions gives the regular Ext vanishing from S.
It cannot be perfect since biduality would give U=0. In (1)
the first two summands have zero derived tensor with U by their
projective factors. The third gives

    (K₀ ⊗ᴸ_K S) ⊗ₖ (Y ⊗ᴸ_H N),                                        (3)

with nonzero degree-zero cohomology on the first factor. This
proves the first case. We prove the second in the next sections.

## 2. The first two restrictions on a possible exception

By passing to a high syzygy in (2), we can suppose that

    Tor^A_j(V,X)=0 for every j>0.                                     (4)

We will prove finite pd. Consider the bounded-above complex
of left H-modules Z=K₀ ⊗ᴸ_K X. The first summand of (1) says
that v H^{−j}(Z)=0 for j>0, so these cohomology modules are
sums of N. Each such module in its degree is a direct summand
of Z. In detail, the good truncation below degree zero has only
injective cohomology. In each degree extend the projection from
cycles onto cohomology to the whole term using injectivity.
Taken together these give a quasi-isomorphism of the truncation
to its graded cohomology with zero differential. The individual
projections extend to Z by the same argument, and the inverse
on the truncation followed by its inclusion supplies the sections.

If any of those sums is nonzero, Y ⊗ᴸ_H Z has nonzero cohomology
in a strictly negative degree. Indeed the summand there gives
a positive shift of the nonzero nonpositive complex Y ⊗ᴸ_H N.
This contradicts (4) for the third summand. Thus Z has no
negative cohomology. A minimal projective resolution over K,
tested by K₀, now shows

    X is projective on restriction to K.                               (5)

The second summand of (1) shows in just the same minimal-resolution
sense that fX is projective over H. In particular for **every**
finite right H-module T,

    Tor^H_j(T,X) is a sum of copies of S for j>0.                        (6)

In fact applying f gives the Tor with fX. All these tensors carry
the indicated left K-action since the two actions commute.

## 3. A calculation at one vertex

Write T_i for the simple right H-module at i and put
Z_i=T_i ⊗_H X, an ordinary left K-module. We prove in vertex
order that

    Tor^H_{>0}(T_i,X)=0,             pd_K Z_i<∞.                        (7)

At i=1 the right simple is projective, and (5) applies to its
tensor. Suppose (7) has been proved below i. It then holds with
T_i replaced by any right module supported below i, by a
composition series. For the current vertex write

    P=e_i H,       D=rad P,      r=r_i,      M=Z_i.

There is an exact sequence

    0 → W → D → T_i^r → 0

with W supported below i. Indeed the lower vertex spaces form
a submodule by the order, and the remaining radical at i is
semisimple by the square-zero hypothesis. Put L=D ⊗_H X,
B=W ⊗_H X and J=P ⊗_H X. By (5), (6) and the induction
hypothesis we obtain

    0 → B → L → M^r → 0,            pd_K B<∞,                            (8)
    0 → S^c → L → J → M → 0,        J projective over K.                 (9)

Here S^c=Tor^H_1(T_i,X). In (8) the injection needs verification:
the preceding group Tor^H_1(T_i^r,X) is a sum of copies of S by
(6), with no map to B since B has finite pd and S has infinite
grade. This gives the claimed injection even before knowing c=0.

Put h_j=dim Ext^j_K(S,M), j≥0. Every Ext from S to B or J
vanishes, including Hom, by resolving the target. Hence (8)
gives dim Ext^j_K(S,L)=r h_j. The inclusion of S^c in (9)
splits by injectivity, and the remaining kernel of J→M has
no Hom from S. Thus (9) gives

    r h₀=c,                 r h_{j+1}=h_j             for j≥0.          (10)

These nonnegative integers are finite, and r>1. Infinite
divisibility therefore forces every h_j and c to vanish.
This is the step using the dual vanishing on K.

We get all positive Tor vanishings in (7). For j≥1, passing
from T_i to its first syzygy D and using (8)'s original
sequence before tensoring gives

    Tor^H_{j+1}(T_i,X) ≃ Tor^H_j(D,X) ≃ Tor^H_j(T_i,X)^r.

The first vanishing was c=0.

For the dimension assertion put β_j=dim Tor^K_j(K₀,M).
With c=0, (9) identifies the high Tor of L with the Tor
of M one degree later. By (8) this gives

    β_{j+1}=r β_j             for j sufficiently large.                (11)

But β_j≤(dim K)^j dim M up to a constant independent of j.
For example take successively free covers of ranks equal to
the dimensions of the successive kernels. Thus r>dim K
forces the high β_j to be zero. The minimal resolution proves
the second assertion of (7).

## 4. End of the proof

Now H₀ ⊗ᴸ_H X is a finite sum of modules of finite pd over K
by (7). Applying K₀ ⊗ᴸ_K gives bounded cohomology, exactly
the test by A/rad A since H is split basic. To see the last
identity, the sum of the ideals from the two radicals is
nilpotent, and the quotient is a product of copies of K₀.
This proves finite pd over A. Conversely any finite-pd module
passes the boundedness test. For a bounded complex truncate a
bounded-above finite projective resolution far below its
cohomology. Modulo a bounded projective complex what remains
is one module with a shift. This proves the complex assertion.

The two integer calculations have different functions. The
first rules out even a single copy of the missing simple as
first Tor. The second rules out two commuting actions which
are individually of finite pd but could still have infinite
pd over the tensor product.
