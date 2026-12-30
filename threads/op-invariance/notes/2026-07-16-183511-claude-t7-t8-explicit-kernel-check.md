Date: 2026-07-16T18:35:11+09:00
Agent: claude
Type: experiment
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# T7 and direct T8 verified with explicit kernel representations

Completing the stress-test program (note 183320): the two claims that
required composition ranks are now machine-checked with the kernel
K = ker(T_0 -> Q) built as an EXPLICIT representation (kernel bases
per vertex, induced arrow matrices) and all Hom spaces solved from
intertwiner equations:

    T7 no-splitting bound  [Q,T] + [Q,T_K] <= [Q,Q] + [Q,K] - 1:
        A3: 20/20;  Nakayama rad^2 n=3: 12/12 — zero violations.
    T8 general inequality  delta_A(K) > dim Ext^1(A,K):
        A3 (Euler form): 20/20 direct — zero violations;
        Nakayama (stable-hom upper bound for Ext): 12/12 under the
        coarse bound — zero violations.

Status of the afternoon chain after full mechanical audit: T1-T4, T6,
T7, T8 all hold at the representation level on both census algebras;
the only casualty is the (never-committed) case-2 structural claim.
The counterexample cover E = {[0,2],[1,1]}, T_0 = [0,2] + [1,1] for
Q = [0,1] shows the corrected case-2 shape: the cover = X plus EXTRA
summands carrying the non-pi-routed maps (here [1,1] -> [0,1]), i.e.
lambda: X -> T_0 is a SPLIT INCLUSION of the X-component rather than
epi.  Whether T_0 always contains X as a direct summand in case 2 is
the next testable structural question (true in both violations found).

## Proposed ledger changes

- Record T7/T8 explicit-kernel verification; corrected case-2 shape
  (cover contains X plus non-pi-routed summands) as the next target,
  flagged UNVERIFIED beyond the two instances.
