# When the torsion-free quotient of an almost split map is monic

Date: 2026-11-27T21:12:54+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Fix a finite-dimensional algebra, a torsion pair (C,G) of its finite modules, and an indecomposable noninjective X in G. Write t for the torsion radical and

    0 → X —u→ E —p→ Q → 0

for the almost split sequence, so Q=τ⁻X. Composing u with E→E/tE gives the left almost split approximation in G, without removing redundant summands. A split-projective of C is a module onto which every epimorphism from C splits.

1. If Q is outside C, the induced map is monic, with cokernel Q/tQ.
2. If Q is split-projective in C, the induced map is monic. Its cokernel is Q/S, where S is the sum of the images of all non-retractions from members of C to Q. Here S is proper.
3. If Q belongs to C and is not split-projective there, the induced map is epic with nonzero kernel.

In the first case the inclusion tQ→Q factors through p because it is not a retraction. Its lift embeds tQ in E. Every map C'→E for C'∈C has image in that embedded copy: its projection has image in tQ and two lifts of the same map differ by a map C'→X, necessarily zero. Thus p identifies tE with tQ. In the second case, no map C'→E can give an epimorphism C'→Q, as such an epimorphism would split. The total image S is proper: a finite sum of maps suffices to realize the sum of images, each non-retraction lifts to E, and the combined map still cannot surject. Conversely p(tE)=S by these lifts and because tE itself belongs to C. The proper inclusion S→Q lifts through p and the uniqueness argument on C' applies once more to all maps into E. This identifies tE with S. In the last case choose a nonsplit epimorphism C'→Q. Its lift lies in tE, hence p(tE)=Q. The intersection of tE with X is nonzero, since otherwise tE would give a section of p. It follows that X→E/tE is epic and nonmonic.

In particular a monic outcome is equivalent to the existence of some nonsplit monomorphism from X to a member of G. In one direction such a monomorphism factors through u and the torsion-free quotient. In the other direction the induced monomorphism cannot split, since a splitting would split u. This also shows precisely which part of the [first submodule-chain test](2026-11-27-205517-growing-submodules-and-quotients-inside-one-brick.md) can already be seen from one faithful brick. If the algebra admits a faithful brick L which is neither projective nor injective, then Hom(DA,L)=0=Hom(L,A) and there are maps A↪L^d↠DA for sufficiently large d, by faithfulness. For C=Tors(DA), every indecomposable projective therefore admits a nonsplit monomorphism into G. Dually every indecomposable injective admits the corresponding nonsplit epimorphism from the torsion class perpendicular to A. This observation concerns the individual mono and epi tests. Mutual orthogonality of their enlargements is a separate condition.
