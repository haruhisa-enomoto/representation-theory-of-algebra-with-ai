if LoadPackage("qpa")<>true then Error("QPA unavailable"); fi;
for scName in ["old11","images14"] do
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
  scPower:=scE;;scDimensions:=[];;scBlocks:=[];;scDiagonalPowers:=[];;
  while true do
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
