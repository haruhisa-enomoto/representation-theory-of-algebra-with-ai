Date: 2026-09-10T22:52:37+09:00
Agent: /root/last_layer_audit
Type: independent full proof audit

# Full audit of the generator-cogenerator derived-delooping proof

## Material audited and verdict

I read every section of the frozen proof
`2026-09-10-225237-derived-delooping-for-the-generator-cogenerator-host.md`,
dated 2026-09-10T22:50:19+09:00, including the complete prerequisite
proofs in Sections 1.1--1.3 and the closing argument, Loewy-length
calculation, and induction in Sections 2--5. I also independently read
Sections 1--3 of the earlier two-simple note before their consolidation.

Verdict: **PASS, proved/agent at the stated scope**. For the specified
six-dimensional algebra A over every field, and ordinary
E=End_A(A direct_sum DA), using left A-modules and right E-modules,

```text
dim_k E=24,                  LL(E)=5,
ddell_E S_A<=1,             ddell_E S_I<=3,
ddell E<=3,
G_q(E)<=19*(5^q-1)/4        for every q>=1.
```

The bound G_q is over all finite right E-modules. Both simples have
infinite projective dimension, which is compatible with these finite
derived-delooping bounds. No full conjecture is resolved by this
concrete-family theorem.

## Checks of the prerequisite proof

1. The dual action table is the dual of right multiplication in A.
   Its top has dimension two and socle dimension one. For a map
   DA->A, the images of the two top generators lie in ker b=kb+W,
   which is killed by J. This proves the full six-dimensional Hom
   block description, rather than merely an upper bound. The other
   three blocks each have dimension six. The Cartan-vector argument
   for infinite simple projective dimensions is correct.

2. The two displayed four-element bases in ker(A²->N) really are
   two copies of N: I checked all nonzero a,b,c actions and their
   independence. Every map DA->N lifts through that ordinary
   projective cover, using the two b components. This is therefore
   a minimal add(A+DA)-approximation, so Omega_E F(N)=F(N)².

3. The map (DA)²->S with top functionals p_1* and q_2* is minimal.
   For this particular A, radical endomorphisms of DA map into
   rad DA, so End(DA) acts by scalars on its top. The two functionals
   are independent modulo that radical action. The actions of a and c
   on q_1,p_2,p_1-q_2 span all six middle-layer vectors, in every
   characteristic, and then both socle vectors. Thus the kernel L
   has precisely the stated three-dimensional top.

4. Every DA->L map lands in rad L, because its two top scalar
   coefficients are forced to zero by the independent functionals.
   Hence in the next approximation A³+(DA)^m->L all kernel vectors
   have A³ components in J³. Its three b_j vectors are killed by J
   and have independent images in the top of the kernel; the A³
   components of J times the kernel lie in W³. A retraction through
   the semisimple top splits their S³. Removing redundant add(G)
   summands from the approximation only adds/removes E-projectives
   after applying F. Therefore H³ is indeed a stable summand of
   Omega_E² H. Iteration proves every q-dell H=0; the same follows
   for K from its one-step relation. No closure under arbitrary
   submodules or extensions is used.

5. Every map DA->A has image in J, giving Omega S_A=F(J)=H+K.
   Every map DA->rad DA lands in O=span(alpha,gamma,t), and radical
   endomorphisms of DA are exactly the endomorphisms with image in
   rad DA. Componentwise comparison therefore gives the actual
   sequence 0->F(rad DA)->Omega S_I->S_A²->0. In particular the
   last term is a semisimple E-module, not merely a vector-space
   quotient of the stated dimension.

## Checks of the closure, radical powers, and degree shifts

An A-injective copresentation 0->Z->I0->I1 becomes
0->F(Z)->F(I0)->F(I1). Both terms on the right are E-projective.
Adjoining the cokernel gives an actual projective copresentation;
comparison with minimal projectives gives a stable second syzygy.
This proves exactly 2-dell F(Z)=0. It does not assert higher
ordinary delooping for F(Z).

The degree-two extension estimate for the radical sequence gives
2-ddell Omega S_I<=2. Appending its projective cover raises the
value to at most three and changes the certificate degree from two
to one exactly as required. These are the source-matched certificate
operations recorded in the flat-gluing proof of HI136, Section 2.

I independently multiplied the radical blocks. With ordinary
composition, r_z after r_j is r_(jz); using this order, the displayed
containments for R²,R³,R⁴ are correct and imply R⁵=0. The explicit
four-map radical composite sends 1 to p, then b, then w0, then t,
so R⁴ is nonzero over every field. Thus LL(E)=5, and the Loewy
filtration gives G_1<=5*(3+1)-1=19.

For q>=2, the stable second-syzygy representation of F(Z) and two
uses of the degree-shifted syzygy estimate give

```text
(q+1)-ddell F(Z) <= G_(q-1).
```

The radical sequence at degree q+1 and the projective cover give
q-ddell S_I<=G_(q-1)+3. Five Loewy layers then give
G_q<=5G_(q-1)+19. Solving this recurrence from G_1<=19 gives exactly
19*(5^q-1)/4. The argument controls all finite modules at each degree
and never assumes an unproved bound at a higher degree.

## Scope guards

The calculation that radical endomorphisms of DA map into rad DA
is verified for this A. It is not automatic for every local algebra:
for example, in k<a,b>/(a²,b²,ba), left multiplication by a acts
nontrivially on soc(A_A)=span(b,ab), so its dual radical endomorphism
acts nontrivially on top DA. No such generalization is part of the
audited result.

No QPA computation, relative-kernel decomposition, parity argument,
or bounded search was needed for this audit. In particular a parity
restriction on a previously chosen list of certificate terms is not
being promoted to an obstruction for arbitrary syzygies or retracts.

Canonical proof: [the generator-cogenerator theorem](2026-09-10-225237-derived-delooping-for-the-generator-cogenerator-host.md). The mathematical text was frozen at 22:50:19 and independently audited at 22:50:47; only canonical metadata and evidence links were added on promotion.
