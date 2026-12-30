LoadPackage("qpa");
Read("lib/gap/trace_top_utils.g");

if not IsBound(PRINT_MECHANISM_WITNESSES) then
  PRINT_MECHANISM_WITNESSES := false;
fi;

# The residual bridge associated with a quotient-closed class C is
#
#   partial(C) = add{X / Tr_C(X)},
#
# and its dual sends a submodule-closed class D to
#
#   nabla(D) = add{Rej_D(X)}.
#
# This file computes both transformations on a complete list of
# indecomposables.  It is intended for small representation-finite examples.

SupportString := function(support)
  if IsEmpty(support) then
    return "-";
  fi;
  return JoinStringsWithSeparator(List(support, String), ",");
end;

RankProfileString := function(profile)
  return JoinStringsWithSeparator(List(profile, String), ",");
end;

SupportSum := function(A, modules, support)
  if IsEmpty(support) then
    return ZeroModule(A);
  fi;
  if Length(support) = 1 then
    return modules[support[1]];
  fi;
  return DirectSumOfQPAModules(modules{support});
end;

IndecSupport := function(modules, M)
  local summands, support, N, position;
  if Dimension(M) = 0 then
    return [];
  fi;
  summands := DecomposeModuleWithMultiplicities(M)[1];
  support := [];
  for N in summands do
    position := PositionProperty(modules, X -> IsomorphicModules(X, N));
    if position = fail then
      Error("an indecomposable summand is missing from the supplied module list");
    fi;
    AddSet(support, position);
  od;
  return support;
end;

QClosureSupport := function(A, modules, support)
  local generator, closure, i, trace;
  generator := SupportSum(A, modules, support);
  closure := [];
  for i in [1..Length(modules)] do
    trace := TraceOfModule(generator, modules[i]);
    if Dimension(Source(trace)) = Dimension(modules[i]) then
      Add(closure, i);
    fi;
  od;
  return closure;
end;

SClosureSupport := function(A, modules, support)
  local cogenerator, closure, i, reject;
  cogenerator := SupportSum(A, modules, support);
  closure := [];
  for i in [1..Length(modules)] do
    reject := RejectOfModule(modules[i], cogenerator);
    if Dimension(Source(reject)) = 0 then
      Add(closure, i);
    fi;
  od;
  return closure;
end;

PartialSupport := function(A, modules, support)
  local generator, result, X, trace, quotient;
  generator := SupportSum(A, modules, support);
  result := [];
  for X in modules do
    trace := TraceOfModule(generator, X);
    quotient := Range(CoKernelProjection(trace));
    UniteSet(result, IndecSupport(modules, quotient));
  od;
  return result;
end;

NablaSupport := function(A, modules, support)
  local cogenerator, result, X, reject;
  cogenerator := SupportSum(A, modules, support);
  result := [];
  for X in modules do
    reject := RejectOfModule(X, cogenerator);
    UniteSet(result, IndecSupport(modules, Source(reject)));
  od;
  return result;
end;

# In a representation-finite category every module lies in add(G), where G
# is the direct sum of the indecomposables.  Trace and reject commute with
# finite direct sums, so the two residual supports can be read from G alone.
PartialSupportFromGenerator := function(A, modules, support)
  local generator, ambient, trace, quotient;
  generator := SupportSum(A, modules, support);
  ambient := SupportSum(A, modules, [1..Length(modules)]);
  trace := TraceOfModule(generator, ambient);
  quotient := Range(CoKernelProjection(trace));
  return IndecSupport(modules, quotient);
end;

NablaSupportFromGenerator := function(A, modules, support)
  local cogenerator, ambient, reject;
  cogenerator := SupportSum(A, modules, support);
  ambient := SupportSum(A, modules, [1..Length(modules)]);
  reject := RejectOfModule(ambient, cogenerator);
  return IndecSupport(modules, Source(reject));
end;

QClosureSupportFromGenerator := function(A, modules, support)
  local generator, ambient, trace;
  generator := SupportSum(A, modules, support);
  ambient := SupportSum(A, modules, [1..Length(modules)]);
  trace := TraceOfModule(generator, ambient);
  return IndecSupport(modules, Source(trace));
end;

SClosureSupportFromGenerator := function(A, modules, support)
  local cogenerator, ambient, reject, quotient;
  cogenerator := SupportSum(A, modules, support);
  ambient := SupportSum(A, modules, [1..Length(modules)]);
  reject := RejectOfModule(ambient, cogenerator);
  quotient := Range(CoKernelProjection(reject));
  return IndecSupport(modules, quotient);
end;

RelativeExtProjectiveSupport := function(modules, support)
  local result, i, j;
  result := [];
  for i in support do
    if ForAll(support, j -> Length(ExtOverAlgebra(modules[i], modules[j])[2]) = 0) then
      Add(result, i);
    fi;
  od;
  return result;
end;

TorsionCoreSupport := function(A, modules, support)
  return QClosureSupport(A, modules,
    RelativeExtProjectiveSupport(modules, support));
end;

AllClosedSupports := function(A, modules, closure_function)
  local n, closed, k, support;
  n := Length(modules);
  closed := [];
  for k in [0..n] do
    for support in Combinations([1..n], k) do
      if closure_function(A, modules, support) = support then
        Add(closed, support);
      fi;
    od;
  od;
  return closed;
end;

# Enumerate a finite closure system from the empty closed set by adjoining one
# ground element at a time.  This avoids testing all 2^n subsets when the
# number of closed supports is much smaller.
AllClosedSupportsByExpansion := function(A, modules, closure_function)
  local n, closed, index, current, element, extension;
  n := Length(modules);
  closed := [closure_function(A, modules, [])];
  index := 1;
  while index <= Length(closed) do
    current := closed[index];
    for element in Difference([1..n], current) do
      extension := closure_function(A, modules,
        Union(current, [element]));
      if not extension in closed then
        Add(closed, extension);
      fi;
    od;
    index := index + 1;
  od;
  SortBy(closed, support -> [Length(support), support]);
  return closed;
end;

ValidateGeneratorCompression := function(case_name, A)
  local modules, qclosed, sclosed, C, D, ok_qclosure, ok_sclosure,
        ok_partial, ok_nabla;
  modules := EnumerateIndecsByARBFS(A);
  SortModulesCanonical(modules);
  qclosed := AllClosedSupports(A, modules, QClosureSupport);
  sclosed := AllClosedSupports(A, modules, SClosureSupport);
  ok_qclosure := ForAll(qclosed, C ->
    QClosureSupportFromGenerator(A, modules, C) = C);
  ok_sclosure := ForAll(sclosed, D ->
    SClosureSupportFromGenerator(A, modules, D) = D);
  ok_partial := ForAll(qclosed, C ->
    PartialSupportFromGenerator(A, modules, C) =
      PartialSupport(A, modules, C));
  ok_nabla := ForAll(sclosed, D ->
    NablaSupportFromGenerator(A, modules, D) =
      NablaSupport(A, modules, D));
  Print("GENERATOR_VALIDATION|", case_name,
    "|modules|", Length(modules),
    "|qclosure|", ok_qclosure,
    "|sclosure|", ok_sclosure,
    "|partial|", ok_partial,
    "|nabla|", ok_nabla, "\n");
end;

PrintResidualBridgeReport := function(case_name, A)
  local modules, qclosed, sclosed, stable_q, stable_s, C, D, E, E2,
        D2, D3, core, fixed, torsion, qfiber, sfiber, qprofile, sprofile,
        all_partial_sclosed, all_nabla_qclosed, all_composite_idempotent,
        all_composite_core, all_composite_below, fixed_iff_torsion,
        all_q_absorption, all_dual_below, all_dual_idempotent,
        all_s_absorption, i, k;

  modules := EnumerateIndecsByARBFS(A);
  SortModulesCanonical(modules);
  qclosed := AllClosedSupports(A, modules, QClosureSupport);
  sclosed := AllClosedSupports(A, modules, SClosureSupport);

  Print("CASE|", case_name, "|module_count|", Length(modules), "\n");
  Print("CASE|", case_name, "|qclosed_count|", Length(qclosed), "\n");
  Print("CASE|", case_name, "|sclosed_count|", Length(sclosed), "\n");
  for i in [1..Length(modules)] do
    Print("MODULE|", i,
      "|dim|", VectorString(DimensionVector(modules[i])),
      "|top|", VectorString(DimensionVector(TopOfModule(modules[i]))),
      "|soc|", VectorString(DimensionVector(SocleOfModule(modules[i]))), "\n");
  od;

  all_partial_sclosed := true;
  all_nabla_qclosed := true;
  all_composite_idempotent := true;
  all_composite_core := true;
  all_composite_below := true;
  fixed_iff_torsion := true;
  all_q_absorption := true;

  for C in qclosed do
    D := PartialSupport(A, modules, C);
    E := NablaSupport(A, modules, D);
    E2 := NablaSupport(A, modules, PartialSupport(A, modules, E));
    core := TorsionCoreSupport(A, modules, C);
    fixed := E = C;
    torsion := core = C;

    all_partial_sclosed := all_partial_sclosed and
      SClosureSupport(A, modules, D) = D;
    all_nabla_qclosed := all_nabla_qclosed and
      QClosureSupport(A, modules, E) = E;
    all_composite_idempotent := all_composite_idempotent and E2 = E;
    all_composite_core := all_composite_core and E = core;
    all_composite_below := all_composite_below and IsSubset(C, E);
    fixed_iff_torsion := fixed_iff_torsion and fixed = torsion;
    all_q_absorption := all_q_absorption and
      PartialSupport(A, modules, E) = D;

    Print("QCLASS|", SupportString(C),
      "|partial|", SupportString(D),
      "|nabla_partial|", SupportString(E),
      "|tcore|", SupportString(core),
      "|fixed|", fixed,
      "|torsion|", torsion, "\n");
  od;

  Print("SUMMARY|", case_name,
    "|partial_sclosed|", all_partial_sclosed,
    "|nabla_qclosed|", all_nabla_qclosed,
    "|composite_idempotent|", all_composite_idempotent,
    "|composite_eq_tcore|", all_composite_core,
    "|composite_below_input|", all_composite_below,
      "|fixed_iff_torsion|", fixed_iff_torsion, "\n");

  all_dual_below := true;
  all_dual_idempotent := true;
  all_s_absorption := true;
  for D in sclosed do
    E := NablaSupport(A, modules, D);
    D2 := PartialSupport(A, modules, E);
    D3 := PartialSupport(A, modules, NablaSupport(A, modules, D2));
    all_dual_below := all_dual_below and IsSubset(D, D2);
    all_dual_idempotent := all_dual_idempotent and D3 = D2;
    all_s_absorption := all_s_absorption and
      NablaSupport(A, modules, D2) = E;
  od;

  Print("DUAL_SUMMARY|", case_name,
    "|dual_composite_below_input|", all_dual_below,
    "|dual_composite_idempotent|", all_dual_idempotent,
    "|partial_nabla_partial|", all_q_absorption,
    "|nabla_partial_nabla|", all_s_absorption, "\n");

  stable_q := Filtered(qclosed, C ->
    NablaSupport(A, modules, PartialSupport(A, modules, C)) = C);
  stable_s := Filtered(sclosed, D ->
    PartialSupport(A, modules, NablaSupport(A, modules, D)) = D);
  Print("STABLE_SUMMARY|", case_name,
    "|q_count|", Length(stable_q),
    "|s_count|", Length(stable_s), "\n");

  for E in stable_q do
    D := PartialSupport(A, modules, E);
    qfiber := Filtered(qclosed, C ->
      NablaSupport(A, modules, PartialSupport(A, modules, C)) = E);
    sfiber := Filtered(sclosed, C ->
      PartialSupport(A, modules, NablaSupport(A, modules, C)) = D);
    qprofile := List([0..Length(modules)], k ->
      Number(qfiber, C -> Length(C) = k));
    sprofile := List([0..Length(modules)], k ->
      Number(sfiber, C -> Length(C) = k));
    Print("STABLE_PAIR|q|", SupportString(E),
      "|s|", SupportString(D),
      "|qfiber|", RankProfileString(qprofile),
      "|sfiber|", RankProfileString(sprofile),
      "|equal|", qprofile = sprofile, "\n");
  od;
end;

PrintResidualLawSummary := function(case_name, A)
  local modules, qclosed, sclosed, qpartials, snablas, C, D, E, D2, E2,
        partial_sclosed, nabla_qclosed, q_deflation, s_deflation,
        q_absorption, s_absorption, q_idempotent, s_idempotent,
        stable_q_count, stable_s_count, galois_equivalence, i, j,
        partial_below_D, nabla_below_C, partial_antitone,
        nabla_antitone;

  modules := EnumerateIndecsByARBFS(A);
  SortModulesCanonical(modules);
  qclosed := AllClosedSupports(A, modules, QClosureSupport);
  sclosed := AllClosedSupports(A, modules, SClosureSupport);

  partial_sclosed := true;
  nabla_qclosed := true;
  q_deflation := true;
  s_deflation := true;
  q_absorption := true;
  s_absorption := true;
  q_idempotent := true;
  s_idempotent := true;
  stable_q_count := 0;
  stable_s_count := 0;
  qpartials := [];
  snablas := [];

  for i in [1..Length(qclosed)] do
    C := qclosed[i];
    D := PartialSupport(A, modules, C);
    qpartials[i] := D;
    E := NablaSupport(A, modules, D);
    E2 := NablaSupport(A, modules, PartialSupport(A, modules, E));
    partial_sclosed := partial_sclosed and
      SClosureSupport(A, modules, D) = D;
    nabla_qclosed := nabla_qclosed and
      QClosureSupport(A, modules, E) = E;
    q_deflation := q_deflation and IsSubset(C, E);
    q_absorption := q_absorption and
      PartialSupport(A, modules, E) = D;
    q_idempotent := q_idempotent and E2 = E;
    if E = C then
      stable_q_count := stable_q_count + 1;
    fi;
  od;

  for j in [1..Length(sclosed)] do
    D := sclosed[j];
    E := NablaSupport(A, modules, D);
    snablas[j] := E;
    D2 := PartialSupport(A, modules, E);
    E2 := NablaSupport(A, modules, D2);
    nabla_qclosed := nabla_qclosed and
      QClosureSupport(A, modules, E) = E;
    partial_sclosed := partial_sclosed and
      SClosureSupport(A, modules, D2) = D2;
    s_deflation := s_deflation and IsSubset(D, D2);
    s_absorption := s_absorption and E2 = E;
    s_idempotent := s_idempotent and
      PartialSupport(A, modules, E2) = D2;
    if D2 = D then
      stable_s_count := stable_s_count + 1;
    fi;
  od;

  galois_equivalence := true;
  partial_antitone := true;
  nabla_antitone := true;
  for i in [1..Length(qclosed)] do
    for j in [1..Length(sclosed)] do
      partial_below_D := IsSubset(sclosed[j], qpartials[i]);
      nabla_below_C := IsSubset(qclosed[i], snablas[j]);
      if partial_below_D <> nabla_below_C then
        galois_equivalence := false;
      fi;
    od;
  od;

  for i in [1..Length(qclosed)] do
    for j in [1..Length(qclosed)] do
      if IsSubset(qclosed[j], qclosed[i]) and
          not IsSubset(qpartials[i], qpartials[j]) then
        partial_antitone := false;
      fi;
    od;
  od;
  for i in [1..Length(sclosed)] do
    for j in [1..Length(sclosed)] do
      if IsSubset(sclosed[j], sclosed[i]) and
          not IsSubset(snablas[i], snablas[j]) then
        nabla_antitone := false;
      fi;
    od;
  od;

  Print("LAW|", case_name,
    "|modules|", Length(modules),
    "|qclosed|", Length(qclosed),
    "|sclosed|", Length(sclosed),
    "|partial_sclosed|", partial_sclosed,
    "|nabla_qclosed|", nabla_qclosed,
    "|q_deflation|", q_deflation,
    "|s_deflation|", s_deflation,
    "|q_absorption|", q_absorption,
    "|s_absorption|", s_absorption,
    "|q_idempotent|", q_idempotent,
    "|s_idempotent|", s_idempotent,
    "|galois|", galois_equivalence,
    "|partial_antitone|", partial_antitone,
    "|nabla_antitone|", nabla_antitone,
    "|stable_q|", stable_q_count,
    "|stable_s|", stable_s_count, "\n");
end;

ClosedSupportsFromSmallSeeds := function(A, modules, closure_function,
    max_seed_size)
  local n, result, k, seed, closure;
  n := Length(modules);
  result := [];
  for k in [0..Minimum(max_seed_size, n)] do
    for seed in Combinations([1..n], k) do
      closure := closure_function(A, modules, seed);
      if not closure in result then
        Add(result, closure);
      fi;
    od;
  od;
  return result;
end;

PrintResidualSeedLawSummary := function(case_name, A, max_seed_size)
  local modules, qclosed, sclosed, C, D, E, q_deflation,
        q_absorption, q_idempotent, s_deflation, s_absorption,
        s_idempotent, q_witness, s_witness;
  modules := EnumerateIndecsByARBFS(A);
  SortModulesCanonical(modules);
  qclosed := ClosedSupportsFromSmallSeeds(A, modules,
    QClosureSupport, max_seed_size);
  sclosed := ClosedSupportsFromSmallSeeds(A, modules,
    SClosureSupport, max_seed_size);

  q_deflation := true;
  q_absorption := true;
  q_idempotent := true;
  q_witness := fail;
  for C in qclosed do
    D := PartialSupport(A, modules, C);
    E := NablaSupport(A, modules, D);
    if not IsSubset(C, E) then
      q_deflation := false;
      q_witness := [C, D, E];
      break;
    fi;
    if PartialSupport(A, modules, E) <> D then
      q_absorption := false;
      q_witness := [C, D, E];
      break;
    fi;
    if NablaSupport(A, modules,
        PartialSupport(A, modules, E)) <> E then
      q_idempotent := false;
      q_witness := [C, D, E];
      break;
    fi;
  od;

  s_deflation := true;
  s_absorption := true;
  s_idempotent := true;
  s_witness := fail;
  for D in sclosed do
    E := NablaSupport(A, modules, D);
    C := PartialSupport(A, modules, E);
    if not IsSubset(D, C) then
      s_deflation := false;
      s_witness := [D, E, C];
      break;
    fi;
    if NablaSupport(A, modules, C) <> E then
      s_absorption := false;
      s_witness := [D, E, C];
      break;
    fi;
    if PartialSupport(A, modules,
        NablaSupport(A, modules, C)) <> C then
      s_idempotent := false;
      s_witness := [D, E, C];
      break;
    fi;
  od;

  Print("SEED_LAW|", case_name,
    "|modules|", Length(modules),
    "|max_seed|", max_seed_size,
    "|qclasses|", Length(qclosed),
    "|sclasses|", Length(sclosed),
    "|q_deflation|", q_deflation,
    "|q_absorption|", q_absorption,
    "|q_idempotent|", q_idempotent,
    "|s_deflation|", s_deflation,
    "|s_absorption|", s_absorption,
    "|s_idempotent|", s_idempotent, "\n");
  if q_witness <> fail then
    Print("Q_WITNESS|", SupportString(q_witness[1]),
      "|partial|", SupportString(q_witness[2]),
      "|nabla_partial|", SupportString(q_witness[3]), "\n");
  fi;
  if s_witness <> fail then
    Print("S_WITNESS|", SupportString(s_witness[1]),
      "|nabla|", SupportString(s_witness[2]),
      "|partial_nabla|", SupportString(s_witness[3]), "\n");
  fi;
end;

PrintResidualCoreSeedSummary := function(case_name, A, max_seed_size)
  local modules, qclosed, sclosed, C, D, E, D2, E2,
        q_deflation, q_idempotent, s_deflation, s_idempotent,
        q_deflation_witness, q_idempotent_witness,
        s_deflation_witness, s_idempotent_witness;
  modules := EnumerateIndecsByARBFS(A);
  SortModulesCanonical(modules);
  qclosed := ClosedSupportsFromSmallSeeds(A, modules,
    QClosureSupport, max_seed_size);
  sclosed := ClosedSupportsFromSmallSeeds(A, modules,
    SClosureSupport, max_seed_size);

  q_deflation := true;
  q_idempotent := true;
  q_deflation_witness := fail;
  q_idempotent_witness := fail;
  for C in qclosed do
    D := PartialSupport(A, modules, C);
    E := NablaSupport(A, modules, D);
    E2 := NablaSupport(A, modules, PartialSupport(A, modules, E));
    if not IsSubset(C, E) then
      q_deflation := false;
      if q_deflation_witness = fail then
        q_deflation_witness := [C, E];
      fi;
    fi;
    if E2 <> E then
      q_idempotent := false;
      if q_idempotent_witness = fail then
        q_idempotent_witness := [C, E, E2];
      fi;
    fi;
  od;

  s_deflation := true;
  s_idempotent := true;
  s_deflation_witness := fail;
  s_idempotent_witness := fail;
  for D in sclosed do
    E := NablaSupport(A, modules, D);
    D2 := PartialSupport(A, modules, E);
    E2 := PartialSupport(A, modules, NablaSupport(A, modules, D2));
    if not IsSubset(D, D2) then
      s_deflation := false;
      if s_deflation_witness = fail then
        s_deflation_witness := [D, D2];
      fi;
    fi;
    if E2 <> D2 then
      s_idempotent := false;
      if s_idempotent_witness = fail then
        s_idempotent_witness := [D, D2, E2];
      fi;
    fi;
  od;

  Print("CORE_SEED|", case_name,
    "|modules|", Length(modules),
    "|max_seed|", max_seed_size,
    "|qclasses|", Length(qclosed),
    "|sclasses|", Length(sclosed),
    "|q_deflation|", q_deflation,
    "|q_idempotent|", q_idempotent,
    "|s_deflation|", s_deflation,
    "|s_idempotent|", s_idempotent, "\n");
  if q_deflation_witness <> fail then
    Print("CORE_Q_DEFLATION_WITNESS|C|",
      SupportString(q_deflation_witness[1]),
      "|projection|", SupportString(q_deflation_witness[2]), "\n");
  fi;
  if q_idempotent_witness <> fail then
    Print("CORE_Q_IDEMPOTENT_WITNESS|C|",
      SupportString(q_idempotent_witness[1]),
      "|projection|", SupportString(q_idempotent_witness[2]),
      "|projection2|", SupportString(q_idempotent_witness[3]), "\n");
  fi;
  if s_deflation_witness <> fail then
    Print("CORE_S_DEFLATION_WITNESS|D|",
      SupportString(s_deflation_witness[1]),
      "|projection|", SupportString(s_deflation_witness[2]), "\n");
  fi;
  if s_idempotent_witness <> fail then
    Print("CORE_S_IDEMPOTENT_WITNESS|D|",
      SupportString(s_idempotent_witness[1]),
      "|projection|", SupportString(s_idempotent_witness[2]),
      "|projection2|", SupportString(s_idempotent_witness[3]), "\n");
  fi;
end;

# Extreme points of a closed support for either one-sided closure.  Removing
# y tests whether the remaining objects still generate y.
ExtremePointsOfClosedSupport := function(A, modules, support, closure_function)
  return Filtered(support, y ->
    not y in closure_function(A, modules, Difference(support, [y])));
end;

# For D1 subset D, equality r_D1(X)=r_D(X) is equivalent to the D-reflection
# quotient X/r_D(X) lying in D1.  This function audits that condition only at
# the extreme generators of C1=nabla(D).  The dual trace audit is included.
PrintResidualMechanismAudit := function(case_name, A)
  local modules, qclosed, sclosed, C0, D0, C1, D1, C2, D2,
        qstates, sstates, state,
        extremes, y, x, cogenerator, generator, reject, trace,
        kernel_support, quotient, quotient_support, trace_support,
        residual, residual_support, reject_data, trace_data, witness, missing,
        q_persistent, s_persistent, q_extremes, s_extremes,
        q_absorption, s_absorption,
        q_absorption_failure, s_absorption_failure,
        q_nontrivial_witnesses, q_nontrivial_all_simple,
        q_nontrivial_trace_equals_reject, core_generator, core_trace,
        q_first_failure, s_first_failure, stable_q, stable_s,
        q_meet_closed, s_meet_closed, q_meet_pairs, s_meet_pairs,
        q_meet_failure, s_meet_failure, i, j, meet;

  modules := EnumerateIndecsByARBFS(A);
  SortModulesCanonical(modules);
  qclosed := AllClosedSupportsByExpansion(A, modules, QClosureSupport);
  sclosed := AllClosedSupportsByExpansion(A, modules, SClosureSupport);

  # The quotient-side witness condition depends only on D0=partial(C0), and
  # dually only on C0=nabla(D0).  Collapse repeated residual fibers before
  # doing module-map calculations.
  qstates := [];
  for C0 in qclosed do
    D0 := PartialSupport(A, modules, C0);
    if PositionProperty(qstates, state -> state[1] = D0) = fail then
      Add(qstates, [D0, C0]);
    fi;
  od;
  sstates := [];
  for D0 in sclosed do
    C0 := NablaSupport(A, modules, D0);
    if PositionProperty(sstates, state -> state[1] = C0) = fail then
      Add(sstates, [C0, D0]);
    fi;
  od;

  q_persistent := true;
  q_absorption := true;
  q_absorption_failure := fail;
  q_nontrivial_witnesses := 0;
  q_nontrivial_all_simple := true;
  q_nontrivial_trace_equals_reject := true;
  q_extremes := 0;
  q_first_failure := fail;
  for state in qstates do
    D0 := state[1];
    C0 := state[2];
    C1 := NablaSupport(A, modules, D0);
    D1 := PartialSupport(A, modules, C1);
    if D1 <> D0 then
      q_absorption := false;
      if q_absorption_failure = fail then
        q_absorption_failure := [C0, D0, C1, D1];
      fi;
    fi;
    extremes := ExtremePointsOfClosedSupport(A, modules, C1,
      QClosureSupport);
    q_extremes := q_extremes + Length(extremes);
    cogenerator := SupportSum(A, modules, D0);
    core_generator := SupportSum(A, modules, C1);
    reject_data := [];
    for x in [1..Length(modules)] do
      reject := RejectOfModule(modules[x], cogenerator);
      kernel_support := IndecSupport(modules, Source(reject));
      quotient := Range(CoKernelProjection(reject));
      quotient_support := IndecSupport(modules, quotient);
      Add(reject_data,
        [kernel_support, quotient_support, Dimension(Source(reject))]);
    od;
    missing := [];
    for y in extremes do
      witness := fail;
      for x in [1..Length(modules)] do
        if y in reject_data[x][1] then
          if ForAll(reject_data[x][2], z -> z in D1) then
            witness := [x, reject_data[x][1], reject_data[x][2],
              reject_data[x][3]];
            break;
          fi;
        fi;
      od;
      if witness = fail then
        Add(missing, y);
      elif witness[1] <> y or not IsEmpty(witness[3]) then
        q_nontrivial_witnesses := q_nontrivial_witnesses + 1;
        if Dimension(modules[y]) <> 1 then
          q_nontrivial_all_simple := false;
        fi;
        core_trace := TraceOfModule(core_generator, modules[witness[1]]);
        if Dimension(Source(core_trace)) <> witness[4] then
          q_nontrivial_trace_equals_reject := false;
        fi;
      fi;
      if witness <> fail and
          IsBound(PRINT_MECHANISM_WITNESSES) and
          PRINT_MECHANISM_WITNESSES and
          case_name = "transitive_triangle_rad2" and
          (witness[1] <> y or not IsEmpty(witness[3])) then
        Print("Q_PERSISTENT_WITNESS|", case_name,
          "|partial|", SupportString(D0),
          "|core|", SupportString(C1),
          "|next_partial|", SupportString(D1),
          "|extreme|", y,
          "|source|", witness[1],
          "|reject|", SupportString(witness[2]),
          "|reflection_quotient|", SupportString(witness[3]), "\n");
      fi;
    od;
    if not IsEmpty(missing) then
      q_persistent := false;
      if q_first_failure = fail then
        q_first_failure := [C0, D0, C1, D1, extremes, missing];
      fi;
    fi;
  od;

  s_persistent := true;
  s_absorption := true;
  s_absorption_failure := fail;
  s_extremes := 0;
  s_first_failure := fail;
  for state in sstates do
    C0 := state[1];
    D0 := state[2];
    D1 := PartialSupport(A, modules, C0);
    C1 := NablaSupport(A, modules, D1);
    if C1 <> C0 then
      s_absorption := false;
      if s_absorption_failure = fail then
        s_absorption_failure := [D0, C0, D1, C1];
      fi;
    fi;
    extremes := ExtremePointsOfClosedSupport(A, modules, D1,
      SClosureSupport);
    s_extremes := s_extremes + Length(extremes);
    generator := SupportSum(A, modules, C0);
    trace_data := [];
    for x in [1..Length(modules)] do
      trace := TraceOfModule(generator, modules[x]);
      residual := Range(CoKernelProjection(trace));
      residual_support := IndecSupport(modules, residual);
      trace_support := IndecSupport(modules, Source(trace));
      Add(trace_data, [residual_support, trace_support]);
    od;
    missing := [];
    for y in extremes do
      witness := fail;
      for x in [1..Length(modules)] do
        if y in trace_data[x][1] then
          if ForAll(trace_data[x][2], z -> z in C1) then
            witness := [x, trace_data[x][1], trace_data[x][2]];
            break;
          fi;
        fi;
      od;
      if witness = fail then
        Add(missing, y);
      fi;
    od;
    if not IsEmpty(missing) then
      s_persistent := false;
      if s_first_failure = fail then
        s_first_failure := [D0, C0, D1, C1, extremes, missing];
      fi;
    fi;
  od;

  stable_q := Filtered(qclosed, C0 ->
    NablaSupport(A, modules, PartialSupport(A, modules, C0)) = C0);
  stable_s := Filtered(sclosed, D0 ->
    PartialSupport(A, modules, NablaSupport(A, modules, D0)) = D0);

  q_meet_closed := true;
  q_meet_pairs := 0;
  q_meet_failure := fail;
  for i in [1..Length(stable_q)] do
    for j in [i..Length(stable_q)] do
      meet := Intersection(stable_q[i], stable_q[j]);
      q_meet_pairs := q_meet_pairs + 1;
      if not meet in stable_q then
        q_meet_closed := false;
        if q_meet_failure = fail then
          q_meet_failure := [stable_q[i], stable_q[j], meet];
        fi;
      fi;
    od;
  od;

  s_meet_closed := true;
  s_meet_pairs := 0;
  s_meet_failure := fail;
  for i in [1..Length(stable_s)] do
    for j in [i..Length(stable_s)] do
      meet := Intersection(stable_s[i], stable_s[j]);
      s_meet_pairs := s_meet_pairs + 1;
      if not meet in stable_s then
        s_meet_closed := false;
        if s_meet_failure = fail then
          s_meet_failure := [stable_s[i], stable_s[j], meet];
        fi;
      fi;
    od;
  od;

  Print("MECHANISM|", case_name,
    "|modules|", Length(modules),
    "|qclosed|", Length(qclosed),
    "|sclosed|", Length(sclosed),
    "|q_residual_states|", Length(qstates),
    "|s_residual_states|", Length(sstates),
    "|q_persistent|", q_persistent,
    "|q_absorption|", q_absorption,
    "|q_extremes|", q_extremes,
    "|q_nontrivial_witnesses|", q_nontrivial_witnesses,
    "|q_nontrivial_all_simple|", q_nontrivial_all_simple,
    "|q_nontrivial_trace_equals_reject|",
      q_nontrivial_trace_equals_reject,
    "|s_persistent|", s_persistent,
    "|s_absorption|", s_absorption,
    "|s_extremes|", s_extremes,
    "|stable_q|", Length(stable_q),
    "|stable_q_meet_closed|", q_meet_closed,
    "|stable_q_meet_pairs|", q_meet_pairs,
    "|stable_s|", Length(stable_s),
    "|stable_s_meet_closed|", s_meet_closed,
    "|stable_s_meet_pairs|", s_meet_pairs, "\n");

  if IsBound(PRINT_MECHANISM_WITNESSES) and
      PRINT_MECHANISM_WITNESSES and
      case_name = "transitive_triangle_rad2" then
    for i in [1..Length(modules)] do
      Print("MECHANISM_MODULE|", case_name,
        "|index|", i,
        "|dim|", VectorString(DimensionVector(modules[i])),
        "|top|", VectorString(DimensionVector(TopOfModule(modules[i]))),
        "|rad|", VectorString(DimensionVector(RadicalOfModule(modules[i]))),
        "\n");
    od;
  fi;

  if q_first_failure <> fail then
    Print("Q_PERSISTENT_FAILURE|", case_name,
      "|C|", SupportString(q_first_failure[1]),
      "|partial|", SupportString(q_first_failure[2]),
      "|core|", SupportString(q_first_failure[3]),
      "|next_partial|", SupportString(q_first_failure[4]),
      "|extremes|", SupportString(q_first_failure[5]),
      "|missing|", SupportString(q_first_failure[6]), "\n");
  fi;
  if q_absorption_failure <> fail then
    Print("Q_ABSORPTION_FAILURE|", case_name,
      "|C|", SupportString(q_absorption_failure[1]),
      "|partial|", SupportString(q_absorption_failure[2]),
      "|core|", SupportString(q_absorption_failure[3]),
      "|next_partial|", SupportString(q_absorption_failure[4]), "\n");
  fi;
  if s_first_failure <> fail then
    Print("S_PERSISTENT_FAILURE|", case_name,
      "|D|", SupportString(s_first_failure[1]),
      "|nabla|", SupportString(s_first_failure[2]),
      "|core|", SupportString(s_first_failure[3]),
      "|next_nabla|", SupportString(s_first_failure[4]),
      "|extremes|", SupportString(s_first_failure[5]),
      "|missing|", SupportString(s_first_failure[6]), "\n");
  fi;
  if s_absorption_failure <> fail then
    Print("S_ABSORPTION_FAILURE|", case_name,
      "|D|", SupportString(s_absorption_failure[1]),
      "|nabla|", SupportString(s_absorption_failure[2]),
      "|core|", SupportString(s_absorption_failure[3]),
      "|next_nabla|", SupportString(s_absorption_failure[4]), "\n");
  fi;
  if q_meet_failure <> fail then
    Print("Q_STABLE_MEET_FAILURE|", case_name,
      "|left|", SupportString(q_meet_failure[1]),
      "|right|", SupportString(q_meet_failure[2]),
      "|meet|", SupportString(q_meet_failure[3]), "\n");
  fi;
  if s_meet_failure <> fail then
    Print("S_STABLE_MEET_FAILURE|", case_name,
      "|left|", SupportString(s_meet_failure[1]),
      "|right|", SupportString(s_meet_failure[2]),
      "|meet|", SupportString(s_meet_failure[3]), "\n");
  fi;
end;

PrintResidualFiberSummary := function(case_name, A)
  local modules, qclosed, sclosed, qprojection, sprojection,
        stable_q, stable_s, paired_stable_s, E, D, qprofile, sprofile,
        qsignatures, ssignatures, qgrid, sgrid, qswapmarks, sswapmarks,
        mismatches, unpaired, first_mismatch, k, a;

  modules := EnumerateIndecsByARBFS(A);
  SortModulesCanonical(modules);
  qclosed := AllClosedSupports(A, modules, QClosureSupport);
  sclosed := AllClosedSupports(A, modules, SClosureSupport);
  qprojection := List(qclosed, C ->
    NablaSupport(A, modules, PartialSupport(A, modules, C)));
  sprojection := List(sclosed, D0 ->
    PartialSupport(A, modules, NablaSupport(A, modules, D0)));
  stable_q := Filtered(qclosed, E0 ->
    NablaSupport(A, modules, PartialSupport(A, modules, E0)) = E0);
  stable_s := Filtered(sclosed, D0 ->
    PartialSupport(A, modules, NablaSupport(A, modules, D0)) = D0);

  qsignatures := [];
  for E in stable_q do
    qprofile := List([0..Length(modules)], k ->
      Number([1..Length(qclosed)], i ->
        qprojection[i] = E and Length(qclosed[i]) - Length(E) = k));
    Add(qsignatures, [Length(E), qprofile]);
  od;
  ssignatures := [];
  for D in stable_s do
    sprofile := List([0..Length(modules)], k ->
      Number([1..Length(sclosed)], i ->
        sprojection[i] = D and Length(sclosed[i]) - Length(D) = k));
    Add(ssignatures, [Length(D), sprofile]);
  od;
  Sort(qsignatures);
  Sort(ssignatures);
  qgrid := List([0..Length(modules)], a ->
    List([0..Length(modules)], k ->
      Number([1..Length(qclosed)], i ->
        Length(qprojection[i]) = a and
        Length(qclosed[i]) - Length(qprojection[i]) = k)));
  sgrid := List([0..Length(modules)], a ->
    List([0..Length(modules)], k ->
      Number([1..Length(sclosed)], i ->
        Length(sprojection[i]) = a and
        Length(sclosed[i]) - Length(sprojection[i]) = k)));
  qswapmarks := List([1..Length(qclosed)], i -> [
    Length(qprojection[i]),
    Length(PartialSupport(A, modules, qprojection[i])),
    Length(qclosed[i]) - Length(qprojection[i])
  ]);
  sswapmarks := List([1..Length(sclosed)], i -> [
    Length(sprojection[i]),
    Length(NablaSupport(A, modules, sprojection[i])),
    Length(sclosed[i]) - Length(sprojection[i])
  ]);
  Sort(qswapmarks);
  Sort(sswapmarks);

  mismatches := 0;
  unpaired := 0;
  first_mismatch := fail;
  paired_stable_s := [];
  for E in stable_q do
    D := PartialSupport(A, modules, E);
    if not D in sclosed or
        PartialSupport(A, modules, NablaSupport(A, modules, D)) <> D then
      unpaired := unpaired + 1;
    else
      AddSet(paired_stable_s, D);
      qprofile := List([0..Length(modules)], k ->
        Number([1..Length(qclosed)], i ->
          qprojection[i] = E and Length(qclosed[i]) - Length(E) = k));
      sprofile := List([0..Length(modules)], k ->
        Number([1..Length(sclosed)], i ->
          sprojection[i] = D and Length(sclosed[i]) - Length(D) = k));
      if qprofile <> sprofile then
        mismatches := mismatches + 1;
        if first_mismatch = fail then
          first_mismatch := [E, D, qprofile, sprofile];
        fi;
      fi;
    fi;
  od;

  Print("FIBER_SUMMARY|", case_name,
    "|modules|", Length(modules),
    "|qclosed|", Length(qclosed),
    "|sclosed|", Length(sclosed),
    "|stable_q|", Length(stable_q),
    "|stable_s|", Length(stable_s),
    "|paired_stable_s|", Length(paired_stable_s),
    "|unpaired|", unpaired,
    "|paired_profile_mismatches|", mismatches,
    "|signature_multiset_equal|", qsignatures = ssignatures,
    "|bigraded_equal|", qgrid = sgrid,
    "|core_pair_swap_equal|", qswapmarks = sswapmarks, "\n");
  if first_mismatch <> fail then
    Print("FIBER_MISMATCH|qcore|", SupportString(first_mismatch[1]),
      "|score|", SupportString(first_mismatch[2]),
      "|q_excess_profile|", RankProfileString(first_mismatch[3]),
      "|s_excess_profile|", RankProfileString(first_mismatch[4]), "\n");
  fi;
end;

PrintResidualSquareSummary := function(case_name, A)
  local modules, qclosed, sclosed, qmarks, smarks, C, D, C1, D1,
        permutations, matching, permutation, permuted_smarks;

  modules := EnumerateIndecsByARBFS(A);
  SortModulesCanonical(modules);
  qclosed := AllClosedSupports(A, modules, QClosureSupport);
  sclosed := AllClosedSupports(A, modules, SClosureSupport);

  qmarks := [];
  for C in qclosed do
    D := PartialSupport(A, modules, C);
    C1 := NablaSupport(A, modules, D);
    D1 := PartialSupport(A, modules, C1);
    Add(qmarks, [Length(C), Length(D), Length(C1), Length(D1)]);
  od;
  Sort(qmarks);

  smarks := [];
  for D in sclosed do
    C := NablaSupport(A, modules, D);
    D1 := PartialSupport(A, modules, C);
    C1 := NablaSupport(A, modules, D1);
    Add(smarks, [Length(D), Length(C), Length(D1), Length(C1)]);
  od;

  permutations := PermutationsList([2,3,4]);
  matching := [];
  for permutation in permutations do
    permuted_smarks := List(smarks, mark -> [
      mark[1], mark[permutation[1]], mark[permutation[2]],
      mark[permutation[3]]
    ]);
    Sort(permuted_smarks);
    if qmarks = permuted_smarks then
      Add(matching, permutation);
    fi;
  od;

  Print("SQUARE_SUMMARY|", case_name,
    "|modules|", Length(modules),
    "|qclosed|", Length(qclosed),
    "|sclosed|", Length(sclosed),
    "|matching_tail_permutations|", String(matching), "\n");
end;

PrintResidualProjectionReport := function(case_name, A)
  local modules, qclosed, projections, fixed, monotone, meet_preserving,
        join_congruence, unique_max_fibers, interval_fibers, i, j, C, D,
        meet, join, projected_join, fixed_join, fiber, maxima, maximum, X;
  modules := EnumerateIndecsByARBFS(A);
  SortModulesCanonical(modules);
  qclosed := AllClosedSupports(A, modules, QClosureSupport);
  projections := List(qclosed, C ->
    NablaSupport(A, modules, PartialSupport(A, modules, C)));
  fixed := Filtered([1..Length(qclosed)], i ->
    projections[i] = qclosed[i]);

  monotone := true;
  meet_preserving := true;
  join_congruence := true;
  for i in [1..Length(qclosed)] do
    for j in [1..Length(qclosed)] do
      if IsSubset(qclosed[j], qclosed[i]) and
          not IsSubset(projections[j], projections[i]) then
        monotone := false;
      fi;

      meet := Intersection(qclosed[i], qclosed[j]);
      if projections[Position(qclosed, meet)] <>
          Intersection(projections[i], projections[j]) then
        meet_preserving := false;
      fi;

      join := QClosureSupport(A, modules,
        Union(qclosed[i], qclosed[j]));
      projected_join := projections[Position(qclosed, join)];
      fixed_join := QClosureSupport(A, modules,
        Union(projections[i], projections[j]));
      fixed_join := projections[Position(qclosed, fixed_join)];
      if projected_join <> fixed_join then
        join_congruence := false;
      fi;
    od;
  od;

  unique_max_fibers := true;
  interval_fibers := true;
  for i in fixed do
    fiber := Filtered([1..Length(qclosed)], j ->
      projections[j] = qclosed[i]);
    maxima := Filtered(fiber, j ->
      ForAll(fiber, k -> IsSubset(qclosed[j], qclosed[k])));
    if Length(maxima) <> 1 then
      unique_max_fibers := false;
      interval_fibers := false;
    else
      maximum := qclosed[maxima[1]];
      for j in [1..Length(qclosed)] do
        X := qclosed[j];
        if IsSubset(X, qclosed[i]) and IsSubset(maximum, X) and
            projections[j] <> qclosed[i] then
          interval_fibers := false;
        fi;
      od;
    fi;
  od;

  Print("PROJECTION|", case_name,
    "|modules|", Length(modules),
    "|qclosed|", Length(qclosed),
    "|fixed|", Length(fixed),
    "|monotone|", monotone,
    "|meet_preserving|", meet_preserving,
    "|join_congruence|", join_congruence,
    "|unique_max_fibers|", unique_max_fibers,
    "|interval_fibers|", interval_fibers, "\n");
end;

PrintResidualMapReport := function(case_name, A)
  local modules, qclosed, i, C, D, E;
  modules := EnumerateIndecsByARBFS(A);
  SortModulesCanonical(modules);
  qclosed := AllClosedSupports(A, modules, QClosureSupport);
  Print("RESIDUAL_MAP_CASE|", case_name,
    "|modules|", Length(modules),
    "|qclosed|", Length(qclosed), "\n");
  for i in [1..Length(modules)] do
    Print("RESIDUAL_MAP_MODULE|", i,
      "|dim|", VectorString(DimensionVector(modules[i])), "\n");
  od;
  for C in qclosed do
    D := PartialSupport(A, modules, C);
    E := NablaSupport(A, modules, D);
    Print("RESIDUAL_MAP|q|", SupportString(C),
      "|partial|", SupportString(D),
      "|projection|", SupportString(E), "\n");
  od;
end;

PrintResidualTorsionReport := function(case_name, A)
  local modules, qclosed, extzero, i, j, C, D, E, projectives,
        injectives, torsion, torsionfree, fixed, fixed_count,
        torsion_count, fixed_not_torsion, torsion_not_fixed,
        all_partial_torsionfree, first_partial_failure;
  modules := EnumerateIndecsByARBFS(A);
  SortModulesCanonical(modules);
  qclosed := AllClosedSupports(A, modules, QClosureSupport);
  extzero := List([1..Length(modules)], i ->
    List([1..Length(modules)], j ->
      Length(ExtOverAlgebra(modules[i], modules[j])[2]) = 0));

  fixed_count := 0;
  torsion_count := 0;
  fixed_not_torsion := [];
  torsion_not_fixed := [];
  all_partial_torsionfree := true;
  first_partial_failure := fail;
  for C in qclosed do
    D := PartialSupport(A, modules, C);
    E := NablaSupport(A, modules, D);
    fixed := E = C;
    projectives := Filtered(C, i ->
      ForAll(C, j -> extzero[i][j]));
    torsion := QClosureSupport(A, modules, projectives) = C;
    injectives := Filtered(D, j ->
      ForAll(D, i -> extzero[i][j]));
    torsionfree := SClosureSupport(A, modules, injectives) = D;
    if fixed then
      fixed_count := fixed_count + 1;
    fi;
    if torsion then
      torsion_count := torsion_count + 1;
    fi;
    if fixed and not torsion then
      Add(fixed_not_torsion, [C, D]);
    fi;
    if torsion and not fixed then
      Add(torsion_not_fixed, C);
    fi;
    if not torsionfree then
      all_partial_torsionfree := false;
      if first_partial_failure = fail then
        first_partial_failure := [C, D];
      fi;
    fi;
  od;

  Print("TORSION_REPORT|", case_name,
    "|modules|", Length(modules),
    "|qclosed|", Length(qclosed),
    "|fixed|", fixed_count,
    "|torsion|", torsion_count,
    "|fixed_not_torsion|", Length(fixed_not_torsion),
    "|torsion_not_fixed|", Length(torsion_not_fixed),
    "|all_partial_torsionfree|", all_partial_torsionfree, "\n");
  if first_partial_failure <> fail then
    Print("PARTIAL_NOT_TORSIONFREE|q|",
      SupportString(first_partial_failure[1]),
      "|partial|", SupportString(first_partial_failure[2]), "\n");
  fi;
  if not IsEmpty(fixed_not_torsion) then
    for i in [1..Length(modules)] do
      Print("TORSION_REPORT_MODULE|", i,
        "|dim|", VectorString(DimensionVector(modules[i])),
        "|top|", VectorString(DimensionVector(TopOfModule(modules[i]))),
        "|soc|", VectorString(DimensionVector(SocleOfModule(modules[i]))),
        "\n");
    od;
    for E in fixed_not_torsion do
      Print("FIXED_NON_TORSION|q|", SupportString(E[1]),
        "|partial|", SupportString(E[2]), "\n");
    od;
  fi;
end;

PrintResidualAbsorptionWitness := function(case_name, A)
  local modules, qclosed, sclosed, C, D, E, D2, D3, q_witness,
        s_witness, i;
  modules := EnumerateIndecsByARBFS(A);
  SortModulesCanonical(modules);
  qclosed := AllClosedSupports(A, modules, QClosureSupport);
  sclosed := AllClosedSupports(A, modules, SClosureSupport);

  q_witness := fail;
  for C in qclosed do
    D := PartialSupport(A, modules, C);
    E := NablaSupport(A, modules, D);
    D2 := PartialSupport(A, modules, E);
    if D2 <> D then
      q_witness := [C, D, E, D2];
      break;
    fi;
  od;

  s_witness := fail;
  for D in sclosed do
    E := NablaSupport(A, modules, D);
    D2 := PartialSupport(A, modules, E);
    D3 := NablaSupport(A, modules, D2);
    if D3 <> E then
      s_witness := [D, E, D2, D3];
      break;
    fi;
  od;

  Print("ABSORPTION_CASE|", case_name,
    "|modules|", Length(modules),
    "|qclosed|", Length(qclosed),
    "|sclosed|", Length(sclosed), "\n");
  for i in [1..Length(modules)] do
    Print("ABSORPTION_MODULE|", i,
      "|dim|", VectorString(DimensionVector(modules[i])),
      "|top|", VectorString(DimensionVector(TopOfModule(modules[i]))),
      "|soc|", VectorString(DimensionVector(SocleOfModule(modules[i]))),
      "\n");
  od;
  if q_witness = fail then
    Print("Q_ABSORPTION_WITNESS|none\n");
  else
    Print("Q_ABSORPTION_WITNESS|C|", SupportString(q_witness[1]),
      "|partial_C|", SupportString(q_witness[2]),
      "|nabla_partial_C|", SupportString(q_witness[3]),
      "|partial_nabla_partial_C|", SupportString(q_witness[4]),
      "|deflation|", IsSubset(q_witness[1], q_witness[3]),
      "|projection_idempotent|",
        NablaSupport(A, modules, q_witness[4]) = q_witness[3], "\n");
  fi;
  if s_witness = fail then
    Print("S_ABSORPTION_WITNESS|none\n");
  else
    Print("S_ABSORPTION_WITNESS|D|", SupportString(s_witness[1]),
      "|nabla_D|", SupportString(s_witness[2]),
      "|partial_nabla_D|", SupportString(s_witness[3]),
      "|nabla_partial_nabla_D|", SupportString(s_witness[4]),
      "|deflation|", IsSubset(s_witness[1], s_witness[3]),
      "|projection_idempotent|",
        PartialSupport(A, modules, s_witness[4]) = s_witness[3], "\n");
  fi;
end;
