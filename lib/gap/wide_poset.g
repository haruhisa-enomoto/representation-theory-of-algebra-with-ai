# wide_poset.g
#
# Wide-subcategory poset data emitter for a REPRESENTATION-FINITE bound quiver
# algebra over GF(2) (need not be special biserial). Consumed by the Python
# driver experiments/wide-sperner/qpa_wide_poset.py.
#
# The algebra A is built by the caller (the Python driver mirrors the QPA
# construction idiom of lib/python/subcat/nonsb_op_test.py: PathAlgebra over
# GF(2), relations via GBNPGroebnerBasis). This file only enumerates and emits.
#
# Enumeration: AR-knitting (reused idiom of nonsb_op_test.gap_program) -- seed
# with indecomposable projectives + injectives + simples, then close under
# tau = Source of the almost split sequence, the almost-split middle-term
# summands, and tau^{-1} = TrD, deduplicating by IsomorphicModules. GF(2) so
# DecomposeModule behaves.
#
# Emitted rows (tab-separated), all indices 1-based into the module list:
#   CAPPED   <cap>                         (only if the cap was hit)
#   NMOD     <n>
#   DV       <i>  <d1,d2,...,dv>           dimension vector of module i
#   BRICK    <i>  <0|1>                    1 iff module i is a brick
#   HOM      <i>  <j>                      one row per ordered pair with
#                                          Hom(mod_i, mod_j) != 0 (short lines,
#                                          so GAP never wraps them)
#
# Brick test (per the thread spec): an indecomposable M over a finite field has
# a LOCAL endomorphism algebra, hence End(M) is a division ring iff its radical
# is zero. So M is a brick iff Dimension(RadicalOfAlgebra(EndOverAlgebra(M)))=0.

WideKnitIndecs := function(A, cap)
  local mods, addnew, N, changed, k, M, ass;
  mods := ShallowCopy(IndecProjectiveModules(A));
  addnew := function(NN)
    if Dimension(NN) = 0 then
      return false;
    fi;
    if ForAny(mods, X -> DimensionVector(X) = DimensionVector(NN)
                          and IsomorphicModules(X, NN)) then
      return false;
    fi;
    Add(mods, NN);
    return true;
  end;
  for N in IndecInjectiveModules(A) do
    addnew(N);
  od;
  for N in SimpleModules(A) do
    addnew(N);
  od;
  changed := true;
  while changed and Length(mods) < cap do
    changed := false;
    k := 1;
    while k <= Length(mods) and Length(mods) < cap do
      M := mods[k];
      if not IsProjectiveModule(M) then
        ass := AlmostSplitSequence(M);
        if addnew(Source(ass[1])) then
          changed := true;
        fi;
        for N in DecomposeModule(Range(ass[1])) do
          if addnew(N) then
            changed := true;
          fi;
        od;
      fi;
      if not IsInjectiveModule(M) then
        if addnew(TrD(M)) then
          changed := true;
        fi;
      fi;
      k := k + 1;
    od;
  od;
  return mods;
end;

WideIsBrick := function(M)
  return Dimension(RadicalOfAlgebra(EndOverAlgebra(M))) = 0;
end;

EmitWidePosetData := function(A, caseName, cap)
  local mods, n, i, j;
  mods := WideKnitIndecs(A, cap);
  n := Length(mods);
  if n >= cap then
    Print("CAPPED\t", cap, "\n");
  fi;
  Print("NMOD\t", n, "\n");
  for i in [1..n] do
    Print("DV\t", i, "\t",
          JoinStringsWithSeparator(List(DimensionVector(mods[i]), String), ","),
          "\n");
  od;
  for i in [1..n] do
    if WideIsBrick(mods[i]) then
      Print("BRICK\t", i, "\t1\n");
    else
      Print("BRICK\t", i, "\t0\n");
    fi;
  od;
  # One short line per nonzero ordered Hom pair: never long, so GAP's automatic
  # line wrapping (which breaks long lines with a backslash *and* plain-newline
  # breaks at whitespace) can never corrupt the stream.
  for i in [1..n] do
    for j in [1..n] do
      if Length(HomOverAlgebra(mods[i], mods[j])) > 0 then
        Print("HOM\t", i, "\t", j, "\n");
      fi;
    od;
  od;
end;
