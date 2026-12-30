VectorString := function(vec)
  return JoinStringsWithSeparator(List(vec, String), ",");
end;

AddModuleIfNew := function(modules, queue, M)
  if Dimension(M) = 0 then
    return;
  fi;
  if not ForAny(modules, N -> IsomorphicModules(N, M)) then
    Add(modules, M);
    Add(queue, M);
  fi;
end;

PredecessorModules := function(M)
  local radM, L, middleterm;
  if IsProjectiveModule(M) then
    radM := RadicalOfModule(M);
    if Dimension(radM) = 0 then
      return [];
    fi;
    middleterm := DecomposeModuleWithMultiplicities(radM);
    return middleterm[1];
  fi;

  L := AlmostSplitSequence(M);
  middleterm := DecomposeModuleWithMultiplicities(Range(L[1]));
  return middleterm[1];
end;

SuccessorModules := function(M)
  local socM, quotientM, preds;
  if IsInjectiveModule(M) then
    socM := SocleOfModule(M);
    if Dimension(socM) = Dimension(M) then
      return [];
    fi;
    quotientM := Range(CoKernelProjection(SocleOfModuleInclusion(M)));
    if Dimension(quotientM) = 0 then
      return [];
    fi;
    return DecomposeModuleWithMultiplicities(quotientM)[1];
  fi;

  preds := PredecessorModules(DualOfModule(M));
  return List(preds, DualOfModule);
end;

EnumerateIndecsByARBFS := function(A)
  local modules, queue, seeds, seed, idx, M, N;
  modules := [];
  queue := [];
  seeds := Concatenation(IndecProjectiveModules(A), IndecInjectiveModules(A), SimpleModules(A));

  for seed in seeds do
    AddModuleIfNew(modules, queue, seed);
  od;

  idx := 1;
  while idx <= Length(queue) do
    M := queue[idx];
    for N in SuccessorModules(M) do
      AddModuleIfNew(modules, queue, N);
    od;
    for N in PredecessorModules(M) do
      AddModuleIfNew(modules, queue, N);
    od;
    idx := idx + 1;
  od;

  return modules;
end;

ModuleSortKey := function(M)
  return Concatenation(
    VectorString(DimensionVector(M)), "|",
    VectorString(DimensionVector(TopOfModule(M))), "|",
    VectorString(DimensionVector(SocleOfModule(M)))
  );
end;

SortModulesCanonical := function(list)
  SortBy(list, ModuleSortKey);
end;

SetMaskBit := function(mask, value)
  local bit;
  bit := 2^value;
  if (mask mod (2 * bit)) < bit then
    return mask + bit;
  fi;
  return mask;
end;

FieldEntryInt := function(value)
  if value = 0 then
    return 0;
  fi;
  return IntFFE(value);
end;

TopVectorMaskFromRowsGFq := function(rows, dim, field_size)
  local mask, combo, temp, coeff, i, j, vec, value;
  mask := 0;
  for combo in [0..field_size^Length(rows)-1] do
    vec := List([1..dim], i -> 0);
    temp := combo;
    for i in [1..Length(rows)] do
      coeff := temp mod field_size;
      temp := (temp - coeff) / field_size;
      if coeff <> 0 then
        for j in [1..dim] do
          vec[j] := (vec[j] + coeff * FieldEntryInt(rows[i][j])) mod field_size;
        od;
      fi;
    od;
    value := 0;
    for j in [1..dim] do
      value := value + vec[j] * field_size^(j-1);
    od;
    mask := SetMaskBit(mask, value);
  od;
  return mask;
end;

MaskDimensionGFq := function(mask, dim, field_size)
  local value, count, dimension, current;
  count := 0;
  for value in [0..field_size^dim-1] do
    if (mask mod 2^(value+1)) >= 2^value then
      count := count + 1;
    fi;
  od;

  dimension := 0;
  current := 1;
  while current < count do
    current := current * field_size;
    dimension := dimension + 1;
  od;
  return dimension;
end;

TopImageMaskGFq := function(f, field_size)
  local topf, mats, target_top, total_dim, offsets, offset, i, rows, row, embedded, j;
  topf := TopOfModule(f);
  mats := MatricesOfPathAlgebraMatModuleHomomorphism(topf);
  target_top := DimensionVector(Range(topf));
  total_dim := Sum(target_top);

  offsets := [];
  offset := 0;
  for i in [1..Length(target_top)] do
    offsets[i] := offset;
    offset := offset + target_top[i];
  od;

  rows := [];
  for i in [1..Length(mats)] do
    for row in mats[i] do
      embedded := List([1..total_dim], j -> Zero(GF(2)));
      for j in [1..Length(row)] do
        if target_top[i] > 0 then
          embedded[offsets[i] + j] := row[j];
        fi;
      od;
      Add(rows, embedded);
    od;
  od;

  return TopVectorMaskFromRowsGFq(rows, total_dim, field_size);
end;

EmitTraceTopDataFromModulesWithFieldSize := function(modules, case_label, field_label, quiver_label, relation_case, relation_label, field_size)
  local i, j, tr, mask, top_dim;
  SortModulesCanonical(modules);

  Print("SUMMARY\tcase\t", case_label, "\n");
  Print("SUMMARY\tfield\t", field_label, "\n");
  Print("SUMMARY\tquiver\t", quiver_label, "\n");
  Print("SUMMARY\trelation_case\t", relation_case, "\n");
  Print("SUMMARY\trelation\t", relation_label, "\n");
  Print("SUMMARY\tmodule_count\t", Length(modules), "\n");

  for i in [1..Length(modules)] do
    Print(
      "MODULE\t", i,
      "\t", VectorString(DimensionVector(modules[i])),
      "\t", VectorString(DimensionVector(TopOfModule(modules[i]))),
      "\n"
    );
  od;

  for i in [1..Length(modules)] do
    for j in [1..Length(modules)] do
      tr := TraceOfModule(modules[i], modules[j]);
      mask := TopImageMaskGFq(tr, field_size);
      top_dim := Sum(DimensionVector(TopOfModule(modules[j])));
      Print("TRACE\t", i, "\t", j, "\t", mask, "\t", MaskDimensionGFq(mask, top_dim, field_size), "\n");
    od;
  od;
end;

EmitTraceTopDataFromModules := function(modules, case_label, field_label, quiver_label, relation_case, relation_label)
  EmitTraceTopDataFromModulesWithFieldSize(modules, case_label, field_label, quiver_label, relation_case, relation_label, 2);
end;

EmitTraceTopData := function(A, case_label, field_label, quiver_label, relation_case, relation_label)
  local modules;
  modules := EnumerateIndecsByARBFS(A);
  EmitTraceTopDataFromModules(modules, case_label, field_label, quiver_label, relation_case, relation_label);
end;

EmitTraceTopDataWithFieldSize := function(A, case_label, field_label, quiver_label, relation_case, relation_label, field_size)
  local modules;
  modules := EnumerateIndecsByARBFS(A);
  EmitTraceTopDataFromModulesWithFieldSize(modules, case_label, field_label, quiver_label, relation_case, relation_label, field_size);
end;

EmitTraceTopDataWithLimit := function(A, case_label, field_label, quiver_label, relation_case, relation_label, max_modules)
  local modules;
  modules := EnumerateIndecsByARBFS(A);
  if Length(modules) > max_modules then
    Print("SKIP\tmodule_count_gt_max\t", Length(modules), "\t", max_modules, "\n");
    return;
  fi;
  EmitTraceTopDataFromModules(modules, case_label, field_label, quiver_label, relation_case, relation_label);
end;

EmitTraceTopDataWithLimitAndFieldSize := function(A, case_label, field_label, quiver_label, relation_case, relation_label, max_modules, field_size)
  local modules;
  modules := EnumerateIndecsByARBFS(A);
  if Length(modules) > max_modules then
    Print("SKIP\tmodule_count_gt_max\t", Length(modules), "\t", max_modules, "\n");
    return;
  fi;
  EmitTraceTopDataFromModulesWithFieldSize(modules, case_label, field_label, quiver_label, relation_case, relation_label, field_size);
end;
