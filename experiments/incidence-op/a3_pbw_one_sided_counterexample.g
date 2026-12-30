# Exact counterexample to two tempting PBW bridge statements:
#
#   (1) positive/PDS diagrams = raw coordinate PBW right-ideal diagrams;
#   (2) raw coordinate right- and left-ideal diagrams have the same rank profile.
#
# Dependency: GAP 4.x with QuaGroup 1.8.4.
# Run at repository root:
#
#   gap -q experiments/incidence-op/a3_pbw_one_sided_counterexample.g

if LoadPackage("QuaGroup") = fail then
  Error("QuaGroup 1.8.4 is required");
fi;

IsPositiveDiagram := function(W, word, D)
  local n, j, suffix, testword;
  n := Length(word);
  for j in [1..n] do
    suffix := Filtered([j+1..n], p -> p in D);
    testword := Concatenation([word[j]], List(suffix, p -> word[p]));
    if LengthOfWeylWord(W, testword) <> Length(suffix) + 1 then
      return false;
    fi;
  od;
  return true;
end;

PositiveSupport := function(mon, n, rank)
  local answer, p, idx;
  answer := [];
  for p in [1,3..Length(mon)-1] do
    idx := mon[p];
    if IsInt(idx) and idx > n + rank and mon[p+1] > 0 then
      AddSet(answer, idx - n - rank);
    fi;
  od;
  return answer;
end;

RelationSupportTable := function(gens, n, rank)
  local offset, table, l, k, ext, supports, p;
  offset := n + 2 * rank;
  table := List([1..n], x -> []);
  for l in [1..n] do
    table[l] := List([1..n], x -> []);
    for k in [1..l-1] do
      ext := ExtRepOfObj(gens[offset+l] * gens[offset+k]);
      supports := [];
      for p in [1,3..Length(ext)-1] do
        Add(supports, PositiveSupport(ext[p], n, rank));
      od;
      table[l][k] := Set(supports);
    od;
  od;
  return table;
end;

IsRightDiagram := function(table, D)
  local l, k, support;
  for l in D do
    for k in [1..l-1] do
      for support in table[l][k] do
        if IsEmpty(Intersection(support, D)) then return false; fi;
      od;
    od;
  od;
  return true;
end;

IsLeftDiagram := function(table, D, n)
  local k, l, support;
  for k in D do
    for l in [k+1..n] do
      for support in table[l][k] do
        if IsEmpty(Intersection(support, D)) then return false; fi;
      od;
    od;
  od;
  return true;
end;

RankProfile := function(family, n)
  local answer, D;
  answer := List([0..n], x -> 0);
  for D in family do
    answer[Length(D)+1] := answer[Length(D)+1] + 1;
  od;
  return answer;
end;

W0 := WeylGroup(RootSystem("A", 3));

AuditWord := function(word)
  local R, U, gens, roots, n, table, subsets, positive, right, left, D;
  R := RootSystem("A", 3);
  SetLongestWeylWord(R, word);
  U := QuantizedUEA(R);
  gens := GeneratorsOfAlgebra(U);
  roots := PositiveRootsInConvexOrder(R);
  n := Length(roots);
  table := RelationSupportTable(gens, n, 3);
  subsets := List(Combinations([1..n]), Set);
  positive := [];
  right := [];
  left := [];
  for D in subsets do
    if IsPositiveDiagram(W0, word, D) then Add(positive, D); fi;
    if IsRightDiagram(table, D) then Add(right, D); fi;
    if IsLeftDiagram(table, D, n) then Add(left, D); fi;
  od;
  return rec(
    word := word,
    roots := roots,
    table := table,
    positive := positive,
    right := right,
    left := left,
    positiveProfile := RankProfile(positive, n),
    rightProfile := RankProfile(right, n),
    leftProfile := RankProfile(left, n)
  );
end;

word := [1,2,3,2,1,2];
reverseWord := Reversed(word);
row := AuditWord(word);
reverseRow := AuditWord(reverseWord);
witness := [2,5];

if row.roots <> [[1,0,0],[1,1,0],[1,1,1],[0,0,1],[0,1,1],[0,1,0]] then
  Error("unexpected convex root order");
fi;
if not witness in row.positive then Error("the witness is not positive/PDS"); fi;
if witness in row.right then Error("the witness unexpectedly defines a right ideal"); fi;
if row.positiveProfile <> [1,3,5,6,5,3,1] then Error("bad PDS profile"); fi;
if row.rightProfile <> [1,3,4,5,5,3,1] then Error("bad right profile"); fi;
if row.leftProfile <> [1,3,5,6,5,3,1] then Error("bad left profile"); fi;
if reverseRow.rightProfile <> [1,3,5,6,5,3,1] then
  Error("bad reversed-word right profile");
fi;
if reverseRow.leftProfile <> [1,3,4,5,5,3,1] then
  Error("bad reversed-word left profile");
fi;

# For this word E_5 E_1 has a nonzero E_3 term.  The external PBW indices
# 10,...,15 correspond to E_1,...,E_6.
R := RootSystem("A", 3);
SetLongestWeylWord(R, word);
U := QuantizedUEA(R);
gens := GeneratorsOfAlgebra(U);
relation := ExtRepOfObj(gens[17] * gens[13]);
if not [12,1] in relation then Error("the E_3 monomial is absent"); fi;

Rbase := RootSystem("A", 3);
iterator := ReducedWordIterator(WeylGroup(Rbase), LongestWeylWord(Rbase));
allWords := [];
while not IsDoneIterator(iterator) do Add(allWords, NextIterator(iterator)); od;
asymmetric := [];
for testWord in allWords do
  testRow := AuditWord(testWord);
  if testRow.rightProfile <> testRow.leftProfile then
    Add(asymmetric, [testWord, testRow.rightProfile, testRow.leftProfile]);
  fi;
od;
if List(asymmetric, x -> x[1]) <>
   [[1,2,3,2,1,2],[2,1,2,3,2,1],[2,3,2,1,2,3],[3,2,1,2,3,2]] then
  Error("unexpected exhaustive A3 asymmetry list");
fi;

Print("conventions: type A3; word positions and PBW roots are 1-based; ",
      "D marks PBW coordinates forbidden from being zero-free; ",
      "right/left means the raw coordinate PBW span is a right/left ideal\n");
Print("word=", word, " roots=", row.roots, "\n");
Print("positive/PDS profile=", row.positiveProfile, "\n");
Print("right profile=", row.rightProfile, "\n");
Print("left profile=", row.leftProfile, "\n");
Print("witness D=", witness, " is positive/PDS but not right\n");
Print("E5*E1=", gens[17] * gens[13], "\n");
Print("reverse word=", reverseWord,
      " right profile=", reverseRow.rightProfile,
      " left profile=", reverseRow.leftProfile, "\n");
Print("all 16 A3 words checked; asymmetric rows=", asymmetric, "\n");
Print("PASS\n");

QUIT;
