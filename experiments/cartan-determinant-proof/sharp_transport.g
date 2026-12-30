if LoadPackage("qpa")<>true then Error("QPA unavailable"); fi;
spStart:=Runtime();; spQuotient:=fail;; spCoeffs:=[];;
Read(spInputPath);;
for spMatrix in Concatenation(scEndBasis,scDiagonalRadical,scProjectors) do ConvertToMatrixRep(spMatrix,2); od;
spE:=AlgebraWithOne(scField,scEndBasis,"basis");;
if Dimension(VectorSpace(scField,scEndBasis))<>242 then Error("End basis rank incorrect"); fi;
spJ:=Subspace(spE,Concatenation(List(scOffdiagonalPositions,i->scEndBasis[i]),scDiagonalRadical),"basis");;
if Dimension(VectorSpace(scField,Concatenation(List(scOffdiagonalPositions,i->scEndBasis[i]),scDiagonalRadical)))<>228 then Error("radical basis rank incorrect"); fi;
spPowers:=[spE,spJ];;
while Dimension(Last(spPowers))>0 do Add(spPowers,ProductSpace(Last(spPowers),spJ)); od;
if List(spPowers,Dimension)<>[242,228,202,171,140,109,83,61,42,27,17,9,4,1,0] then Error("radical powers disagree"); fi;
Print("Radical powers ready at ",Runtime()-spStart,"ms\n");
spIdem:=Sum(scProjectors{[1..4]});;
spTargets:=Concatenation(scProjectors,[spIdem]);;
spObjects:=[];;
for spTarget in spTargets do
 spSpaces:=[];
 for spPower in spPowers do
  spVectors:=List(BasisVectors(Basis(spPower)),r->spIdem*r*spTarget);
  if Length(spVectors)=0 then spVectors:=[Zero(spIdem)]; fi;
  Add(spSpaces,VectorSpace(scField,spVectors));
 od;
 spQuotients:=[];spQuotientBases:=[];spLifts:=[];spDegrees:=[];spPositions:=[];
 for spDegree in [0..13] do
  spQuotient:=NaturalHomomorphismBySubspace(spSpaces[spDegree+1],spSpaces[spDegree+2]);
  spQuotientBasis:=Basis(Range(spQuotient));
  Add(spQuotients,spQuotient);Add(spQuotientBases,spQuotientBasis);
  spLiftLayer:=List(BasisVectors(spQuotientBasis),b->PreImagesRepresentative(spQuotient,b));
  Add(spPositions,[Length(spLifts)+1..Length(spLifts)+Length(spLiftLayer)]);
  Append(spLifts,spLiftLayer);Append(spDegrees,List(spLiftLayer,b->spDegree));
 od;
 if Length(spLifts)<>Dimension(spSpaces[1]) then Error("graded dimension mismatch"); fi;
 Add(spObjects,rec(spaces:=spSpaces,quotients:=spQuotients,quotientbases:=spQuotientBases,lifts:=spLifts,degrees:=spDegrees,positions:=spPositions));
od;
if List(spObjects,x->Length(x.lifts))<>[15,14,12,7,1,1,13,1,11,1,6,2,3,2,48] then Error("sharp dimensions incorrect"); fi;
Print("Layer quotient bases ready at ",Runtime()-spStart,"ms\n");
spB:=spObjects[15];;spActions:=[];;
for spObject in spObjects do
 spObjectActions:=[];spSize:=Length(spObject.lifts);
 for spIndex in [1..48] do
  spAction:=NullMat(spSize,spSize,scField);
  for spVectorIndex in [1..spSize] do
   spDegree:=spB.degrees[spIndex]+spObject.degrees[spVectorIndex];
   if spDegree<14 then
    spProduct:=spB.lifts[spIndex]*spObject.lifts[spVectorIndex];
    spImage:=ImagesRepresentative(spObject.quotients[spDegree+1],spProduct);
    if Length(spObject.positions[spDegree+1])=0 then
     if spImage<>Zero(Range(spObject.quotients[spDegree+1])) then Error("nonzero image in zero layer"); fi;
     spCoordinates:=[];
    else spCoordinates:=Coefficients(spObject.quotientbases[spDegree+1],spImage); fi;
    spAction[spVectorIndex]{spObject.positions[spDegree+1]}:=spCoordinates;
   fi;
  od;
  ConvertToMatrixRep(spAction,2);Add(spObjectActions,spAction);
 od;
 Add(spActions,spObjectActions);
od;
Print("Graded regular and sharp actions ready at ",Runtime()-spStart,"ms\n");
# The total graded Hom(S0,P0) has dimension one.  Record its
# corner-comparison map, obtained by right multiplication on e gr(Gamma) e_S0.
spMorphSpaces:=[];;
for spPower in spPowers do
 spVectors:=List(BasisVectors(Basis(spPower)),r->scProjectors[5]*r*scProjectors[1]);
 if Length(spVectors)=0 then spVectors:=[Zero(spIdem)]; fi;
 Add(spMorphSpaces,VectorSpace(scField,spVectors));
od;
if Dimension(spMorphSpaces[1])<>1 then Error("source witness Hom dimension incorrect"); fi;
spMorphDegree:=Maximum(Filtered([0..13],d->Dimension(spMorphSpaces[d+1])=1));;
spMorphLift:=BasisVectors(Basis(spMorphSpaces[1]))[1];;
spComparison:=NullMat(1,15,scField);;
spTargetDegree:=spObjects[5].degrees[1]+spMorphDegree;;
if spTargetDegree<14 then
 spImage:=ImagesRepresentative(spObjects[1].quotients[spTargetDegree+1],spObjects[5].lifts[1]*spMorphLift);
 if Length(spObjects[1].positions[spTargetDegree+1])=0 then
  if spImage<>Zero(Range(spObjects[1].quotients[spTargetDegree+1])) then Error("nonzero witness in empty layer"); fi;
 else
  spComparison[1]{spObjects[1].positions[spTargetDegree+1]}:=Coefficients(spObjects[1].quotientbases[spTargetDegree+1],spImage);
 fi;
fi;
ConvertToMatrixRep(spComparison,2);;
spRegular:=spActions[15];;
spRegSpace:=VectorSpace(scField,spRegular);;
if Dimension(spRegSpace)<>48 then Error("regular action not faithful"); fi;
spRegBasis:=Basis(spRegSpace,spRegular);;
spCornerOpp:=AlgebraWithOne(scField,spRegular,"basis");;
spUnitCoords:=Coefficients(spRegBasis,IdentityMat(48,scField));;
if spUnitCoords=fail then Error("no identity in regular span"); fi;
spMulCoefficients:=[];;
for spI in [1..48] do
 spRow:=[];
 for spK in [1..48] do
  spCoeffs:=Coefficients(spRegBasis,spRegular[spI]*spRegular[spK]);
  if spCoeffs=fail then Error("regular span not multiplicatively closed"); fi;
  spSupport:=Filtered([1..48],r->spCoeffs[r]<>Zero(scField));
  Add(spRow,List(spSupport,r->[r,IntFFE(spCoeffs[r])]));
  for spObjectIndex in [1..14] do
   spObjectActions:=spActions[spObjectIndex];
   if Length(spSupport)=0 then spExpected:=Zero(spObjectActions[1]);
   else spExpected:=Sum(List(spSupport,r->spCoeffs[r]*spObjectActions[r])); fi;
   if spObjectActions[spI]*spObjectActions[spK]<>spExpected then Error("sharp action violates corner multiplication"); fi;
  od;
 od;
 Add(spMulCoefficients,spRow);
od;
for spObjectIndex in [1..14] do
 spSupport:=Filtered([1..48],r->spUnitCoords[r]<>Zero(scField));
 spUnitAction:=Sum(List(spSupport,r->spUnitCoords[r]*spActions[spObjectIndex][r]));
 if spUnitAction<>IdentityMat(Length(spObjects[spObjectIndex].lifts),scField) then Error("sharp unit action incorrect"); fi;
od;
spIntegerActions:=List(spActions,actions->List(actions,matrix->List(matrix,row->List(row,IntFFE))));;
spOutput:=OutputTextFile(spOutputPath,false);;
SetPrintFormattingStatus(spOutput,false);;
PrintTo(spOutput,"{\"field\":\"GF(2)\",\"GAP_version\":\"",GAPInfo.Version,"\",\"QPA_version\":\"",PackageInfo("qpa")[1].Version,
 "\",\"radical_dimensions\":",List(spPowers,Dimension),",\"object_degrees\":",List(spObjects,x->x.degrees),
 ",\"sharp_actions\":",spIntegerActions{[1..14]},",\"regular_actions\":",spIntegerActions[15],
 ",\"corner_opposite_multiplication\":",spMulCoefficients,",\"corner_opposite_unit\":",List(spUnitCoords,IntFFE),
 ",\"all_action_relations_checked\":true,\"witness_source_radical_dimensions\":",List(spMorphSpaces,Dimension),
 ",\"witness_morphism_degree\":",spMorphDegree,",\"witness_comparison_matrix\":",List(spComparison,row->List(row,IntFFE)),
 ",\"witness_comparison_rank\":",RankMat(spComparison),",\"runtime_ms\":",Runtime()-spStart,"}\n");
CloseStream(spOutput);;
Print("SHARP_CONSTRUCTION_COMPLETE at ",Runtime()-spStart,"ms\n");
QUIT;
