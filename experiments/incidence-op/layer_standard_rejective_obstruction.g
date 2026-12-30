# Exact small-rank obstruction to two reduced-word layer bridges.
#
# Dependency: GAP 4.x with QPA.
# Run at repository root:
#
#   gap -q experiments/incidence-op/layer_standard_rejective_obstruction.g

if LoadPackage("qpa") = fail then
  Error("QPA is required");
fi;

K := GF(2);
Q := Quiver(3, [[1,2,"a"],[2,3,"b"]]);
H := PathAlgebra(K,Q);
PreA := PreprojectiveAlgebra(H);
AssignGeneratorVariables(PreA);
vertexIdempotents := [v1,v2,v3];
vertexIdeals := List([1..3], i -> Ideal(PreA,
  [One(PreA)-vertexIdempotents[i]]));
projectivesLambda := IndecProjectiveModules(PreA);

ProductIdeal := function(J1,J2)
  local basis1,basis2,generators,pair;
  basis1 := BasisVectors(Basis(J1));
  basis2 := BasisVectors(Basis(J2));
  generators := [];
  for pair in Cartesian(basis1,basis2) do
    Add(generators,pair[1]*pair[2]);
  od;
  return Ideal(PreA,generators);
end;

IdealSubmoduleInclusion := function(P,J)
  local basisP,basisJ,generators,p,x,y;
  basisP := BasisVectors(Basis(P));
  basisJ := BasisVectors(Basis(J));
  generators := [];
  for p in basisP do
    for x in basisJ do
      y := p^x;
      if not IsZero(y) then Add(generators,y); fi;
    od;
  od;
  if IsEmpty(generators) then
    return ZeroMapping(ZeroModule(PreA),P);
  fi;
  return SubRepresentationInclusion(P,generators);
end;

LayersForWord := function(word)
  local prefix,previous,layers,j,i,current,factor;
  prefix := Ideal(PreA,[One(PreA)]);
  previous := [];
  layers := [];
  for j in [1..Length(word)] do
    i := word[j];
    if not IsBound(previous[i]) then
      previous[i] := IdentityMapping(projectivesLambda[i]);
    fi;
    # QPA uses right modules.  This reversed ideal product is the right-module
    # form of the usual left-layer formula I_{i_j}...I_{i_1}.
    prefix := ProductIdeal(vertexIdeals[i],prefix);
    current := IdealSubmoduleInclusion(projectivesLambda[i],prefix);
    factor := LiftingInclusionMorphisms(previous[i],current);
    Add(layers,CoKernel(factor));
    previous[i] := current;
  od;
  return layers;
end;

HomDimensionMatrix := function(modules)
  return List(modules, X -> List(modules,
    Y -> Length(HomOverAlgebra(X,Y))));
end;

BitAt := function(mask,i)
  return QuoInt(mask,2^(i-1)) mod 2;
end;

MaskSize := function(mask,n)
  local i,total;
  total := 0;
  for i in [1..n] do total := total + BitAt(mask,i); od;
  return total;
end;

CoordinateRightProjectiveMasks := function(A)
  local Ps,n,masks,mask,selected,i,T,pieces,P,trace,J;
  Ps := IndecProjectiveModules(A);
  n := Length(Ps);
  masks := [];
  for mask in [0..2^n-1] do
    selected := [];
    for i in [1..n] do
      if BitAt(mask,i)=1 then Add(selected,i); fi;
    od;
    if IsEmpty(selected) then
      Add(masks,mask);
    else
      T := DirectSumOfQPAModules(Ps{selected});
      pieces := [];
      for P in Ps do
        trace := TraceOfModule(T,P);
        Add(pieces,Source(trace));
      od;
      J := DirectSumOfQPAModules(pieces);
      if IsProjectiveModule(J) then Add(masks,mask); fi;
    fi;
  od;
  return masks;
end;

RankProfile := function(masks,n)
  local profile,mask;
  profile := List([0..n],x->0);
  for mask in masks do
    profile[MaskSize(mask,n)+1] := profile[MaskSize(mask,n)+1]+1;
  od;
  return profile;
end;

ApplySimpleA3 := function(permutation,i)
  local answer,temp;
  answer := ShallowCopy(permutation);
  temp := answer[i]; answer[i] := answer[i+1]; answer[i+1] := temp;
  return answer;
end;

WeylLengthA3 := function(word)
  local permutation,i,p,q,total;
  permutation := [1,2,3,4];
  for i in word do permutation := ApplySimpleA3(permutation,i); od;
  total := 0;
  for p in [1..4] do
    for q in [p+1..4] do
      if permutation[p]>permutation[q] then total := total+1; fi;
    od;
  od;
  return total;
end;

IsPositiveDiagram := function(word,mask)
  local n,j,k,testword,selected;
  n := Length(word);
  for j in [1..n] do
    testword := [word[j]];
    selected := 0;
    if j<n then
      for k in [j+1..n] do
        if BitAt(mask,k)=1 then
          Add(testword,word[k]); selected := selected+1;
        fi;
      od;
    fi;
    if WeylLengthA3(testword)<>selected+1 then return false; fi;
  od;
  return true;
end;

PositiveMasks := function(word)
  return Filtered([0..2^Length(word)-1],
    mask -> IsPositiveDiagram(word,mask));
end;

AllIndecomposablesRepresentationFinite := function(A)
  local modules,addnew,changed,k,X,almost,Y;
  modules := ShallowCopy(IndecProjectiveModules(A));
  addnew := function(U)
    if Dimension(U)=0 then return false; fi;
    if ForAny(modules,V -> DimensionVector(V)=DimensionVector(U)
      and IsomorphicModules(V,U)) then return false; fi;
    Add(modules,U); return true;
  end;
  for Y in IndecInjectiveModules(A) do addnew(Y); od;
  for Y in SimpleModules(A) do addnew(Y); od;
  changed := true;
  while changed do
    changed := false; k := 1;
    while k<=Length(modules) do
      X := modules[k];
      if not IsProjectiveModule(X) then
        almost := AlmostSplitSequence(X);
        if addnew(Source(almost[1])) then changed := true; fi;
        for Y in DecomposeModule(Range(almost[1])) do
          if addnew(Y) then changed := true; fi;
        od;
      fi;
      if not IsInjectiveModule(X) and addnew(TrD(X)) then changed := true; fi;
      k := k+1;
    od;
  od;
  return modules;
end;

# -------------------------------------------------------------------------
# Obstruction 1: the special two-sector AIRT word does not recover mod B.
# -------------------------------------------------------------------------

omega := [2,3,2,1,2];
omegaLayers := LayersForWord(omega);
omegaHom := HomDimensionMatrix(omegaLayers);
if List(omegaLayers,DimensionVector) <>
  [[0,1,0],[0,1,1],[0,0,1],[1,1,1],[1,1,0]] then
  Error("unexpected layers for the AIRT word 23212");
fi;
if omegaHom <>
  [[1,1,0,0,1],[0,1,1,1,0],[0,0,1,1,0],[0,0,0,1,1],[0,0,0,0,1]] then
  Error("unexpected layer Hom matrix for 23212");
fi;
omegaLayerAlgebra := EndOfBasicModuleAsQuiverAlgebra(omegaLayers);
if Dimension(omegaLayerAlgebra)<>11 then Error("bad layer algebra dimension"); fi;

projectivesH := IndecProjectiveModules(H);
simplesH := SimpleModules(H);
tiltingSummands := [projectivesH[1],projectivesH[3],simplesH[1]];
tiltingModule := DirectSumOfQPAModules(tiltingSummands);
if TiltingModule(tiltingModule,1)=false then Error("T is not tilting"); fi;
B := EndOfBasicModuleAsQuiverAlgebra(tiltingSummands);
Bmodules := AllIndecomposablesRepresentationFinite(B);
if Length(Bmodules)<>5 then Error("the tilted algebra should have 5 indecomposables"); fi;
BAuslander := EndOfBasicModuleAsQuiverAlgebra(Bmodules);
if Dimension(BAuslander)<>10 then Error("bad ordinary Auslander dimension"); fi;

Hmodules := AllIndecomposablesRepresentationFinite(H);
FacTRoots := Set(List(Filtered(Hmodules,X ->
  Dimension(Source(TraceOfModule(tiltingModule,X)))=Dimension(X)),
  DimensionVector));
perpTRoots := Set(List(Filtered(Hmodules,X ->
  Length(HomOverAlgebra(tiltingModule,X))=0),DimensionVector));
if FacTRoots<>Set([[1,1,1],[0,0,1],[1,0,0],[1,1,0]]) then
  Error("unexpected Fac T roots");
fi;
if perpTRoots<>Set([[0,1,0]]) then Error("unexpected perpendicular roots"); fi;

# -------------------------------------------------------------------------
# Obstruction 2: arbitrary-word layer rejectivity is not PDS indexing.
# -------------------------------------------------------------------------

badWord := [1,2,3,2,1,2];
badLayers := LayersForWord(badWord);
badHom := HomDimensionMatrix(badLayers);
if List(badLayers,DimensionVector) <>
  [[1,0,0],[1,1,0],[1,1,1],[0,0,1],[0,1,1],[0,1,0]] then
  Error("unexpected layers for 123212");
fi;
if badHom <>
  [[1,1,1,0,0,0],[0,1,1,0,0,1],[0,0,1,1,1,0],
   [0,0,0,1,1,0],[0,0,0,0,1,1],[0,0,0,0,0,1]] then
  Error("unexpected layer Hom matrix for 123212");
fi;
badLayerAlgebra := EndOfBasicModuleAsQuiverAlgebra(badLayers);
if Dimension(badLayerAlgebra)<>14 then Error("bad layer algebra dimension"); fi;

rightMasks := CoordinateRightProjectiveMasks(badLayerAlgebra);
leftMasks := CoordinateRightProjectiveMasks(OppositeAlgebra(badLayerAlgebra));
positiveMasks := PositiveMasks(badWord);
if rightMasks <>
 [0,1,3,7,8,9,11,15,24,25,27,31,32,33,35,39,40,41,43,47,56,57,59,63]
then Error("unexpected right-projective coordinate family"); fi;
if leftMasks <>
 [0,1,8,9,12,13,32,33,34,35,40,41,42,43,44,45,46,47,48,49,50,51,
  56,57,58,59,60,61,62,63]
then Error("unexpected left-projective coordinate family"); fi;
if RankProfile(rightMasks,6)<>[1,3,5,6,5,3,1] then
  Error("unexpected right-projective profile");
fi;
if RankProfile(leftMasks,6)<>[1,3,6,8,7,4,1] then
  Error("unexpected left-projective profile");
fi;
if RankProfile(positiveMasks,6)<>[1,3,5,6,5,3,1] then
  Error("unexpected PDS profile");
fi;
if rightMasks=positiveMasks then Error("right family unexpectedly equals PDS"); fi;
if not (18 in positiveMasks and 28 in positiveMasks and not 16 in positiveMasks) then
  Error("missing PDS intersection witness");
fi;
Print("conventions: QPA right modules over GF(2); word positions are 1-based; ",
      "coordinate mask bit i selects the idempotent for layer i; ",
      "positive means the suffix left-ascent/PDS test\n");
Print("AIRT_WORD ",omega," LAYER_DVECS ",List(omegaLayers,DimensionVector),
      " LAYER_HOM ",omegaHom," LAYER_END_DIM ",Dimension(omegaLayerAlgebra),
      " B_INDECS ",Length(Bmodules)," B_AUSLANDER_DIM ",Dimension(BAuslander),"\n");
Print("BAD_WORD ",badWord," LAYER_DVECS ",List(badLayers,DimensionVector),
      " LAYER_HOM ",badHom," LAYER_END_DIM ",Dimension(badLayerAlgebra),"\n");
Print("BAD_END_QUIVER ",QuiverOfPathAlgebra(badLayerAlgebra),"\n");
Print("BAD_END_RELATIONS ",RelationsOfAlgebra(badLayerAlgebra),"\n");
Print("RIGHT_MASKS ",rightMasks," RIGHT_PROFILE ",RankProfile(rightMasks,6),"\n");
Print("LEFT_MASKS ",leftMasks," LEFT_PROFILE ",RankProfile(leftMasks,6),"\n");
Print("PDS_MASKS ",positiveMasks," PDS_PROFILE ",RankProfile(positiveMasks,6),"\n");
Print("PASS\n");

QUIT;
