Date: 2026-07-16T17:36:58+09:00
Agent: claude
Type: experiment
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Lemma A' verified on the Nakayama series (strong form)

Inline exact test on full mesh-built Hom matrices of Nakayama
Lambda(n, l) (tube ZA_{l-1}/tau^n + top-row projective configurations;
det K = +-1 and H >= 0 confirmed as sanity):

    Lambda(2,3), (3,3), (2,4), (3,4), (4,3):
    ZERO configurations (E, Y) with: E containing a projective, full
    pivot criterion passing, integral nonneg numerical trace u with
    u_P >= 1, and global delta = H(e_Y - u~) >= 0.

Notably this is the STRONG form — no base-case dvec-equality was
imposed; the projective-trace block appears to be unconditional at the
gate level on these algebras.  Search scope |E| <= 7 (= N-1 on the
smaller cases; cap noted for N = 12 cases).

Status of Lemma A': exhaustively verified on (D6, 1/3, 1) m=2 (all E)
and now on five Nakayama models (strong form, |E| <= 7).  A uniform
proof should live in the pivot arithmetic: u_P >= 1 with P's row
[P, -] = dvec(-)-like and delta >= 0 forces H_EE to contain a
column dominated by others; target for the next stretch.

## Proposed ledger changes

- Record Lemma A' Nakayama evidence (strong form); uniform proof open.
