# The submodule that survives all deflations

Date: 2027-01-01T10:01:21+09:00
Agent: OpenAI Codex /root/fresh4
Status: proved/agent. No independent audit or owner check.

Take finite right modules over any finite-dimensional algebra B over a
field. Assume B belongs to F=Filt Sub W, with W finite. Write

    V = {M | Hom(M,W)=0},     X = {Y | Ext¹(F,Y)=0}.

Use the inherited exact structure on X. Recall from the
[generator theorem](2027-01-01-091753-generators-pass-both-ways-but-the-count-can-grow.md)
that X has a finite projective generator exactly when V has a finite
generator by ordinary quotients of sums. Every object of X has
injective dimension at most one. The largest V-submodule tM exists
by taking sums, and M/tM belongs to F.

## A submodule of every ordinary module

Call an epimorphism special if its kernel lies in X. For every M set

    R(M) = ⋂ d(tE)       over all special epimorphisms d:E→M.

The intersection is attained by one epimorphism, by pullback and finite
length. In particular R(M) belongs to V. Pullbacks show that R is a
subfunctor of the identity. Moreover R sends every special epimorphism
onto, since a composite of special epimorphisms is special.

**R is idempotent.** In fact if R(M)⊆N⊆M, take any special epimorphism
E→N with kernel K. Extend its row along N↪M, possible since
Ext²(M/N,K)=0. Take the pullback of the resulting special epimorphism
onto M with one attaining the intersection, obtaining G→M. Now tG
maps into E over N since its image in M equals R(M)⊆N. Thus R(M)
is contained in the image of tE, proving R(M)=R(N).

Consequently R(M) is the largest submodule of M fixed by R, and the
fixed modules are closed under all quotients by functoriality. In
particular if R is nonzero it fixes an ordinary simple module.

## Exactly what R detects

For any M, R(M)=0 iff M has a right F-approximation. Indeed if d:E→M
attains zero it factors through E/tE in F. Every map from F to M lifts
to E by the kernel condition. Conversely take a minimal right
F-approximation L→M, epic since B belongs to F. Its kernel K lies in
X by the elementary approximation lemma. To see this, push any
extension of F₀∈F by K out along K→L. The middle E₀ is in F. The
resulting map E₀→M, zero on the original middle, factors through L.
Its restriction to L is invertible by minimality. Thus the original
extension middle maps to L extending K→L with image in K, giving
a retraction. Hence L→M is special and tL=0.

For M∈X the object L then belongs to X by extension closure. It is
projective there since it lies in F. Conversely every X-projective is
in F by the generator theorem. So R(M)=0 precisely when M receives
an X-deflation from a projective. In particular on any projective-free
X, R detects zero and takes monomorphisms to monomorphisms.

Thus X has a finite projective generator iff R(DB)=0, with DB the
ordinary injective cogenerator. For sufficiency use the two pullbacks
of the generator theorem. Conversely if X has a generator then R
vanishes on DB, hence everywhere by embeddings. Equivalently it
suffices to test vanishing on the ordinary simples.

## A finite test at one moving object

For a finite C in V, let τC denote the kernel obtained by applying
the Nakayama equivalence to a minimal projective presentation of C.
By the generator theorem τC belongs to X and

    D Ext¹(U,τC) = Hom(C,U)

naturally on all modules U. Take a universal extension

    (τC)ʳ ↣ E_C ─d_C→ M

with components a basis of Ext¹(M,τC). A map U→M lifts across d_C
precisely when it kills tr_C U, the sum of all images of C in U.
This follows by applying the displayed duality to the pullback map
on Ext¹. The special epimorphisms d_C suffice in the intersection
defining R. Indeed any kernel in X is a sum of an injective and
some τC, so d_C lifts through any given special epimorphism with
that kernel. Equivalently,

    R(M) = ⋂_{C∈V} Σ im(g),
    g:U→M,   U∈V,   g(tr_C U)=0.

The inner sum is exactly d_C(tE_C), by lifting in one direction
and taking U=tE_C in the other. In particular X has a finite
projective generator iff for M=DB there is one C in V with
d_C(tE_C)=0. Even tr_C E_C=tE_C suffices since d_C always kills
tr_C E_C. Conversely if V has a finite quotient generator C this
equality holds on every module.

## A marked ordinary simple

If R is nonzero, take a simple S fixed by R. For every finite C∈V
there is a surjection u:U→S with R(U)=U and u(tr_C U)=0. Indeed
take U=R(E_C) over M=S, since R sends special epimorphisms onto.
Choose such U of least length. Every map f:Y→U with R(Y)=Y and
uf≠0 must be onto. Its image is fixed and the restricted map to S
still kills the C-trace. This also proves U indecomposable, since
summands are fixed. Thus one can choose infinitely many distinct
such marked modules, taking C to be the previous sum at each step.
Their distinguished maps to S kill every map from an earlier member.
Passing such a list to subobjects in X remains a further step.
