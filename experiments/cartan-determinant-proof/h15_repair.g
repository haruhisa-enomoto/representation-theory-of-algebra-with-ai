if LoadPackage("qpa")<>true then Error("QPA unavailable"); fi;
for scName in ["images15"] do
  scStart:=Runtime();;
  Read(Concatenation(scDirectory,scName,"-bases.g"));;
  for scMatrix in Concatenation(scEndBasis,scDiagonalRadical,scProjectors) do
    ConvertToMatrixRep(scMatrix,2);
  od;
  scRadicalBasis:=Concatenation(List(scOffdiagonalPositions,i->scEndBasis[i]),scDiagonalRadical);;
  scE:=AlgebraWithOne(scField,scEndBasis,"basis");;
  scJ:=Subspace(scE,scRadicalBasis,"basis");;
  if Dimension(VectorSpace(scField,scEndBasis))<>scExpectedEndDimension or
     Dimension(VectorSpace(scField,scRadicalBasis))<>scExpectedRadicalDimension then
    Error("exported basis rank mismatch");
  fi;
  if not ForAll(scProjectors,e->e in scE and e*e=e) then Error("bad projectors"); fi;
  if Sum(scProjectors)<>One(scE) then Error("incomplete projectors"); fi;
  for scI in [1..Length(scProjectors)] do
    for scK in [1..Length(scProjectors)] do
      if scI<>scK and not IsZero(scProjectors[scI]*scProjectors[scK]) then
        Error("projectors are not orthogonal");
      fi;
    od;
  od;
  Print(scName," bases checked at ",Runtime()-scStart,"ms\n");
  scPower:=scE;;scDimensions:=[];;scBlocks:=[];;scDiagonalPowers:=[];;scPowers:=[];;
  while true do
    Add(scPowers,scPower);
    Add(scDimensions,Dimension(scPower));
    scBasis:=BasisVectors(Basis(scPower));
    scBlock:=List([1..4],i->List([1..4],j->0));
    if Length(scBasis)>0 then
      for scI in [1..4] do
        for scK in [1..4] do
          scVectors:=List(scBasis,r->scProjectors[scI]*r*scProjectors[scK]);
          scBlock[scI][scK]:=Dimension(VectorSpace(scField,scVectors));
        od;
      od;
    fi;
    Add(scBlocks,scBlock);
    if Length(scDimensions)=2 or Length(scDimensions)=3 then
      scDiagonal:=[];
      for scI in [1..Length(scProjectors)] do
        scVectors:=List(scBasis,r->scProjectors[scI]*r*scProjectors[scI]);
        Add(scDiagonal,Dimension(VectorSpace(scField,scVectors)));
      od;
      Add(scDiagonalPowers,scDiagonal);
    fi;
    Print(scName," power ",Length(scDimensions)-1," dimension ",Last(scDimensions),
      " at ",Runtime()-scStart,"ms\n");
    if Dimension(scPower)=0 then break; fi;
    if Length(scDimensions)=1 then scPower:=scJ; else scPower:=ProductSpace(scPower,scJ); fi;
  od;
  if scBlocks[1]<>scExpectedCorner then Error("ordinary Cartan mismatch"); fi;
  scLayers:=List([1..Length(scBlocks)-1],r->scBlocks[r]-scBlocks[r+1]);;
  if not ForAll(Flat(scLayers),x->x>=0) then Error("negative layer"); fi;
  scLoops:=scDiagonalPowers[1]-scDiagonalPowers[2];;
  scOutput:=OutputTextFile(Concatenation(scDirectory,scName,"-powers.json"),false);;
  SetPrintFormattingStatus(scOutput,false);;
  PrintTo(scOutput,"{\"GAP_version\":\"",GAPInfo.Version,
    "\",\"QPA_version\":\"",PackageInfo("qpa")[1].Version,
    "\",\"radical_dimensions\":",scDimensions,
    ",\"projective_block_dimensions\":",scBlocks,
    ",\"graded_corner_layers\":",scLayers,
    ",\"diagonal_radical_dimensions\":",scDiagonalPowers[1],
    ",\"diagonal_radical_square_dimensions\":",scDiagonalPowers[2],
    ",\"self_loop_dimensions\":",scLoops,
    ",\"runtime_ms\":",Runtime()-scStart,"}\n");
  CloseStream(scOutput);;
od;

spStart:=scStart;;spPowers:=scPowers;;spQuotient:=fail;;spCoeffs:=[];;
if List(spPowers,Dimension)<>[273,258,231,199,165,131,99,73,50,31,18,9,4,1,0] then Error("wrong H15 radical powers"); fi;
spIdem:=Sum(scProjectors{[1..4]});;spSpaces:=[];;
for spPower in spPowers do
 spVectors:=List(BasisVectors(Basis(spPower)),r->spIdem*r*spIdem);
 if Length(spVectors)=0 then spVectors:=[Zero(spIdem)]; fi;
 Add(spSpaces,VectorSpace(scField,spVectors));
od;
spQuotients:=[];;spQuotientBases:=[];;spLifts:=[];;spDegrees:=[];;spPositions:=[];;
for spDegree in [0..13] do
 spQuotient:=NaturalHomomorphismBySubspace(spSpaces[spDegree+1],spSpaces[spDegree+2]);
 spBasis:=Basis(Range(spQuotient));
 Add(spQuotients,spQuotient);Add(spQuotientBases,spBasis);
 spLayer:=List(BasisVectors(spBasis),b->PreImagesRepresentative(spQuotient,b));
 Add(spPositions,[Length(spLifts)+1..Length(spLifts)+Length(spLayer)]);
 Append(spLifts,spLayer);Append(spDegrees,List(spLayer,b->spDegree));
od;
if Length(spLifts)<>48 then Error("corner not dimension48"); fi;
spActions:=[];;
for spI in [1..48] do
 spAction:=NullMat(48,48,scField);
 for spK in [1..48] do
  spDegree:=spDegrees[spI]+spDegrees[spK];
  if spDegree<14 then
   spImage:=ImagesRepresentative(spQuotients[spDegree+1],spLifts[spI]*spLifts[spK]);
   if Length(spPositions[spDegree+1])=0 then
    if spImage<>Zero(Range(spQuotients[spDegree+1])) then Error("nonzero empty-layer image"); fi;
   else spAction[spK]{spPositions[spDegree+1]}:=Coefficients(spQuotientBases[spDegree+1],spImage); fi;
  fi;
 od;
 ConvertToMatrixRep(spAction,2);Add(spActions,spAction);
od;
spSpace:=VectorSpace(scField,spActions);;
if Dimension(spSpace)<>48 then Error("regular action not faithful"); fi;
spRegBasis:=Basis(spSpace,spActions);;
spUnit:=Coefficients(spRegBasis,IdentityMat(48,scField));;
if spUnit=fail then Error("missing identity"); fi;
spMult:=[];;
for spI in [1..48] do
 spRow:=[];
 for spK in [1..48] do
  spCoeffs:=Coefficients(spRegBasis,spActions[spI]*spActions[spK]);
  if spCoeffs=fail then Error("regular span not closed"); fi;
  spSupport:=Filtered([1..48],i->spCoeffs[i]<>Zero(scField));
  Add(spRow,List(spSupport,i->[i,IntFFE(spCoeffs[i])]));
 od;
 Add(spMult,spRow);
od;
spOut:=OutputTextFile(spOutputPath,false);;
SetPrintFormattingStatus(spOut,false);;
PrintTo(spOut,"{\"field\":\"GF(2)\",\"GAP_version\":\"",GAPInfo.Version,"\",\"QPA_version\":\"",PackageInfo("qpa")[1].Version,"\",\"corner_opposite_multiplication\":",spMult,",\"regular_actions\":",List(spActions,m->List(m,row->List(row,IntFFE))),",\"degrees\":",spDegrees,",\"unit\":",List(spUnit,IntFFE),",\"runtime_ms\":",Runtime()-spStart,"}\n");
CloseStream(spOut);;
Print("REGULAR_COMPLETE ",Runtime()-spStart,"ms\n");
QUIT;
