# The single marked lower brick and a simple extension test in codimension two

Date: 2026-11-18T16:30:21+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

In the [one-point coextension calculation](2026-11-18-161954-the-marked-projective-quotient-and-its-stabilizer-compute-the-lower-boundary.md#the-left-ideals-and-the-homological-criterion), write W=F* and Q=Tᵒ. The terminal left ideal I replaces the incoming generator by (L/I,W/(Q+WI)). Work geometrically. Every old space here is a left L-module. A coextension module has an old space Y, sink V and attachment d:W⊗_L Y→V.

**Theorem.** In any faithful codimension-two failure, exactly one lower canonical brick occurs with a one-dimensional kernel in its attachment, with multiplicity one in the terminal generator. Every other summand has invertible attachment. For the marked brick with old space X and marked vector v∈W⊗_L X, the map f↦(1⊗f)v identifies End_L X with W⊗_L X. In particular there is a perfect pairing of End_L X with Hom_L(X,F). Only this single marked brick can have an old simple quotient of a type occurring in the left regular socle. If every old simple occurs in that socle there are no other lower labels.

More generally, any incoming generator from this construction with a single remaining marked line gives an ordinary-simple finite-witness criterion. In every failure some eligible old simple D has a nonzero first extension Ext¹_L(Z,D) from an old summand Z of the terminal lower generator. Eligibility and a separate finite-witness test use only ordinary Hom spaces and tensors on D. The conclusion holds after the geometric reduction over every field.

## The kernel of a canonical attachment

All attachments of the terminal generator's summands are surjective. For one lower brick write its old module as X, put K=W⊗_L X, and write the brick as (X,K/U,projection), for a subspace U⊆K. Since the brick is canonical in a bicompact pair, it has an [open ordinary orbit](../CLAIMS.md#11-canonical-and-finite-wide-categories-have-open-loci-and-their-simples-have-open-orbits). On the family with X fixed and varying U of the same dimension, the Aut_L(X)-orbit of U is open in its Grassmannian. Indeed the quotient spaces have local frames, giving families of ordinary coextension modules. Their inverse images of the ordinary orbit are exactly the kernels conjugate under Aut_L(X).

The stabilizer of U in End_L X is the endomorphism algebra of this brick, namely k. Consequently the group stabilizer in Aut_L X is k×. Orbit dimension gives

    dim End_L X = 1 + dim U · (dim K − dim U).

Equivalently the linear map End_L X→Hom_k(U,K/U) induced by 1⊗f is surjective, since its kernel is the scalar subspace. If U=kv is a line, f↦(1⊗f)v is injective and the dimension identity makes it an isomorphism onto K. Duality gives the indicated perfect pairing by evaluation against Hom_L(X,F)=D_k K. This argument only needs openness on the reduced representation variety.

The kernel of the terminal generator's full attachment is (Q+WI)/WI. After the first nonzero radical extraction it has dimension at most dim(Q/Q rad H), for H the original stabilizer, because I contains L rad H. In a faithful codimension-two failure the [stabilizer and its square-zero generator](2026-11-18-162035-a-faithful-two-dimensional-mark-has-one-square-zero-operator-and-one-flag.md#the-square-zero-operator-in-codimension-two) leave kernel dimension at most one.

Kernel dimension zero is impossible in any failure. Every old simple D receives a nonzero map to (D,0) from the original incoming generator, and hence also from the terminal one since their right Hom-orthogonals agree. If the terminal attachment were an isomorphism, an arbitrary map from its old module to any old space would extend uniquely to a map of triples. Every nonzero old space contains a simple submodule, so no such space could pass the incoming test. A nonzero pure sink has a nonzero map to the target. Thus the terminal kernel is a line in the codimension-two failure. Kernels add on direct sums, giving exactly one marked summand, of multiplicity one.

Write X for the marked summand's old module and Z_i for the old modules of the distinct unmarked summands. For an unmarked summand, maps out of its triple are precisely arbitrary old maps out of Z_i. In a faithful failure the upstream projective (L,W,id) is in the incoming right orthogonal, so Hom_L(Z_i,L)=0. Such a Z_i cannot have a simple quotient embedding in L. Every simple of that type must be a quotient of X by the preceding test on (D,0). If all simple types embed in L, every nonzero Z_i would have a forbidden simple quotient. This proves the socle assertions.

## Normalization and finite witnesses on simples

For any old Y put H_Y=Hom_L(X,Y), K_Y=W⊗_L Y, and let m_Y:H_Y→K_Y send f to (1⊗f)v. The incoming conditions on (Y,V,d) are exactly

    Hom_L(Z_i,Y)=0 for every i,                 d m_Y is injective.

Retracting V onto H_Y along d m_Y gives a quotient witness with the same old Y and d m_Y=1. It still has zero maps to the target by precomposition. For an admissible nonzero Y, H_Y≠0: a simple submodule D is reached by some old terminal summand and no Z_i can reach it.

Call an ordinary simple D eligible when Hom_L(Z_i,D)=0 for all i and m_D is injective. Then H_D≠0. If dim K_D>dim H_D there is a finite witness with old module D for every finite admissible target (S,A,d_N). Each retraction p:K_D→H_D of m_D gives an admissible triple on D. To see that only finitely many of these retractions can map nontrivially to the fixed target, set E=Hom_L(D,S). If E=0 the assertion follows from surjectivity of p. Otherwise D⊗_k E embeds as its isotypic socle in S. The induced map H_D⊗E→H_S is injective, and d_N m_S embeds it into A. Choose a linear retraction A→H_D⊗E of this composite. Composing evaluation from K_D⊗E to A with the retraction yields a fixed map b:K_D⊗E→H_D⊗E.

A nonzero map of triples from the retraction p has nonzero old map η∈E, since p is onto. Commutation on m_D determines its sink map h↦d_N m_S(ηh). Commutation on all of K_D then gives b(w⊗η)=p(w)⊗η for every w∈K_D. In fixed bases of K_D and H_D each matrix entry of p must be an eigenvalue of a fixed endomorphism of E, obtained from b by the corresponding basis vector and coordinate functional. There are only finitely many such tuples. The affine space of retractions has positive dimension, so some p gives a finite common orthogonal.

## First extensions and the socle quotients

Suppose that for each eligible simple D and each old summand Z among X and the Z_i one has Ext¹_L(Z,D)=0. We prove finite detection. The preceding surplus case suffices unless m_D is an isomorphism on every eligible simple. In a normalized arbitrary witness every ordinary simple submodule D is eligible, by the injectivity of d m_Y and left exactness of H. Put U=soc_L Y. For each D⊂U, the image of K_D in K_Y is carried by d into H_D⊆H_Y because m_D is onto. On U itself m_U is an isomorphism, since tensors and the finite-source H functor preserve direct sums. Thus (U,H_U) is a normalized subtriple of (Y,H_Y).

The assumed Ext vanishings hold also with U in the second variable, because each finite old Z has a projective resolution by finite projectives. They give Hom_L(Z_i,Y/U)=0 and identify H_Y/H_U with H_{Y/U}. Right exactness of tensor defines the quotient attachment on K_{Y/U}; naturality of m gives identity on H_{Y/U}. Therefore, when nonzero, this quotient is again a normalized witness. Pass to successive ordinary socles. Their filtration exhausts Y after at most the Loewy length of L, including in arbitrary dimension. On the last nonzero semisimple layer the attachment is exactly the inverse of m and respects every ordinary direct summand. Projecting onto any one simple summand gives a nonzero finite quotient witness. This proves the extension criterion and its necessary obstruction in a failure.

## Canonical implications

The first unsolved codimension has a single marked lower label after radical extraction. Its maps on ordinary simples give a finite surplus test. A surviving failure requires a first extension on one of those eligible simples, which is exactly where ordinary socle quotients can acquire new incoming maps.
