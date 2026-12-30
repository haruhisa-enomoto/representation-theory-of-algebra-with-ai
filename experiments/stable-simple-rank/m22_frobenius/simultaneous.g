# Stabilizer multipliers for the two full-defect simple systems.
# Loaded after the ordinary Frobenius and Green-character checks.
normalizer := Group(gd231Perms);;
sylow := PCore(normalizer, 3);;
outerGroup := Normalizer(SymmetricGroup(22), group);;
outerNormalizer := Normalizer(outerGroup, sylow);;
sigma := First(Elements(outerNormalizer), a -> not a in normalizer and Order(a) = 2);;
if sigma = fail then Error("No outer involution in the Sylow normalizer"); fi;
CheckEqual([Size(group), Size(normalizer), Size(sylow), Size(outerGroup), Size(outerNormalizer)],
           [443520,72,9,887040,144], "Mathieu and outer normalizer orders");;

basis := First(Cartesian(Elements(sylow), Elements(sylow)), pair -> Size(Group(pair)) = 9);;
coordinates := Cartesian([0..2], [0..2]);;
elements := List(coordinates, a -> basis[1]^a[1] * basis[2]^a[2]);;
W := List(gd231Perms, g -> ImmutableMatrix(field,
    List(basis, v -> coordinates[Position(elements, v^g)]) * One(field)));;

localEpimorphism := EpimorphismFromFreeGroup(normalizer);;
localGenerators := GeneratorsOfGroup(Source(localEpimorphism));;
CheckEqual(List(localGenerators, x -> Image(localEpimorphism, x)), gd231Perms,
           "Green module permutation generators");;
OuterTwist := matrices -> List(gd231Perms, g -> MappedWord(
    PreImagesRepresentative(localEpimorphism, g^sigma), localGenerators, matrices));;
signMatrices := List(fullScalars, x -> [[x]]);;
CheckEqual(OuterTwist(signMatrices), signMatrices, "Outer invariance of 55's local character");;

cyclicTwo := Group((1,2));;
linearCharacters := [];;
CharacterMatrices := map -> List(gd231Perms,
    g -> [[(-One(field))^(Order(Image(map, g)) - 1)]]);;
for values in Tuples(Elements(cyclicTwo), Length(gd231Perms)) do
    characterMap := GroupHomomorphismByImages(normalizer, cyclicTwo, gd231Perms, values);;
    if characterMap <> fail then
        Add(linearCharacters, CharacterMatrices(characterMap));;
    fi;
od;
CheckEqual(Length(linearCharacters), 4, "Number of quotient linear characters");;
eta := First(linearCharacters, c -> c <> signMatrices and not ForAll(c, IsOne));;
CheckEqual(OuterTwist(eta), Twist(eta, fullScalars), "The orbit of a remaining character");;

ResidueScalar := function(matrix)
    local n, z;
    n := Length(matrix);
    for z in Elements(field) do
        if IsZero((matrix - z * IdentityMat(n, field))^n) then
            return IntFFE(z);
        fi;
    od;
    Error("Endomorphism has no scalar residue over F3");
end;;

CheckLocalResidues := function(label, matrices)
    local targets, intertwiners, residues, intertwiner;
    targets := [Twist(matrices, fullScalars), OuterTwist(matrices),
                Twist(OuterTwist(matrices), fullScalars)];;
    intertwiners := List(targets, target -> FindIntertwiner(matrices, target));;
    residues := [];;
    for intertwiner in intertwiners do
        if intertwiner = fail then Add(residues, 0);
        else Add(residues, ResidueScalar(intertwiner^2)); fi;
    od;
    if label in ["W", "U"] then
        if fail in intertwiners then Error("Expected the full stabilizer at ", label); fi;
        Add(residues, ResidueScalar(Comm(intertwiners[1], intertwiners[2])));;
        CheckEqual(residues, [2,1,1,2], "Jointly fixed module");;
    else
        CheckEqual(residues, [0,0,1], "Orbit with cyclic stabilizer");;
    fi;
    Print("Stabilizer ", label, " ", residues, "\n");
end;;
for record in [["W",W], ["U",gd231Mats], ["eta",eta], ["D",gd49Mats], ["Ddual",gd49dualMats]] do
    CheckLocalResidues(record[1], record[2]);
od;

extensionTable := CharacterTable("2.M22.2");;
fusion := GetFusionMap(tbl, extensionTable){GetFusionMap(br, tbl)};;
OtherClass := function(i)
    local fiber;
    fiber := Positions(fusion, fusion[i]);
    if Length(fiber) = 1 then return i; fi;
    CheckEqual(Length(fiber), 2, "Index-two class fusion");
    return First(fiber, j -> j <> i);
end;;
outerClasses := List([1..Length(fusion)], OtherClass);;
brauerRows := List(Irr(br), ValuesOfClassFunction);;
outerRows := PermList(List(brauerRows, r -> Position(brauerRows, r{outerClasses})));;
CheckEqual(outerRows, (5,6)(15,16)(17,18), "Outer action on Brauer characters");;
Print("Outer Brauer row permutation ", outerRows, "\n");
