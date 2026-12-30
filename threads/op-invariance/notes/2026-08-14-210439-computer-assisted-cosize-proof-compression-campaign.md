# Campaign: computer-assisted compression of the cosize-three/four proof

Date: 2026-08-14T21:04:39+09:00
Agent: Codex
Type: campaign mandate

Status: approved

## Exact target

For a basic representation-finite finite-dimensional algebra over an
algebraically closed field, find the shortest verified presentation of the
equality of the quotient-closed and submodule-closed counts in cosizes three
and four by replacing the long combinatorial parts of the current proof with
exact computer verification wherever this produces a genuinely shorter and
more intelligible proof.

The target is a universal computer-assisted proof, not verification on a
finite collection of algebras.  The mathematical reduction must prove that
the finite computational universe contains every configuration arising from
an actual Auslander--Reiten quiver.  Modules are right modules, arrows are
unvalued under the algebraically closed hypothesis, and occurrences rather
than bare vertices are retained when an arrow orbit folds.

## Scope and exclusions

- Work belongs to the `op-invariance` thread.  Scratch calculations, exact
  enumeration, finite-state constructions, certificate generation, and
  independent verifiers are permitted.
- The live manuscript under `paper/op_conjecture/` is frozen during the
  campaign.  The campaign produces a proof package and a paper-revision
  recommendation; manuscript editing requires a later owner decision.
- The human inclusion--exclusion proof of rooted/corooted balance and short
  conceptual arguments may be retained when computation would only obscure
  them.
- Positive tests on selected algebras, bounded arrow-orbit lengths, or random
  translation quivers are diagnostics only.  They do not resolve the target.
- The parked universal OP campaign and its covering, Coxeter, Gate-A, and
  stronger TQ-OP routes remain outside this campaign.

## Resolution standard

The campaign resolves positively with a complete proof package containing:

1. an exact finite reduction of every computationally discharged part;
2. deterministic source code and a machine-readable certificate;
3. a small verifier which checks the certificate by exact arithmetic;
4. a human-readable statement of the computed theorem, its conventions,
   exhaustive scope, and the proof that every actual configuration is in
   that scope;
5. a concise universal argument assembling the computed statements into the
   cosize-three/four equality; and
6. an audit showing precisely which passages of the current manuscript can
   be removed and what conceptual mathematics must remain.

The preferred first stratum is the current four-support classification into
hooks, double hooks, and the hookless packets F and T.  The second is a finite
signed-state or exact linear certificate for the distinct-arrow-orbit contact
conservation.  The repeated-orbit sector is included if it admits a sound
finite or symbolic certificate shorter than its human proof.

A checker for examples, a checker using unproved realizability filters, or an
enumeration bounded by orbit length is progress but not completion.

## Return conditions

Return to the owner when the complete compressed proof package is ready; when
a proposed computational reduction would materially change the theorem's
field or representation-type scope; or when every credible finite-certificate
route faces a precise obstruction and further work has clearly diminishing
expected value.  Difficulty of implementation or the need for an additional
audit is not by itself a return condition.
