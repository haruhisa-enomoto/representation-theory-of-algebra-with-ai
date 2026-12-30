LoadPackage("ctbllib");;
SizeScreen([160, 40]);;
Read("inputs.g");;
field := GF(3);;

CheckEqual := function(value, expected, description)
    if value <> expected then Error(description, " failed with ", value); fi;
end;;

# Solve all simultaneous intertwining equations and test the finite solution space.
FindIntertwiner := function(left, right)
    local n, id, units, equations, kernel, combination, row, matrix;
    n := Length(left[1]);
    id := IdentityMat(n, field);
    units := List(Cartesian([1..n], [1..n]), ij ->
        TransposedMat([id[ij[1]]]) * [id[ij[2]]]);
    equations := List(units, e -> Concatenation(List([1..Length(left)],
        i -> Concatenation(left[i] * e - e * right[i]))));
    kernel := NullspaceMat(equations);
    if IsEmpty(kernel) then return fail; fi;
    for combination in Tuples(Elements(field), Length(kernel)) do
        row := combination * kernel;
        matrix := List([1..n], j -> row{[(j-1)*n+1..j*n]});
        if RankMat(matrix) = n then return matrix; fi;
    od;
    return fail;
end;;

IsomorphicOverF3 := function(left, right)
    return FindIntertwiner(left, right) <> fail;
end;;

group := Group(d55Perms);;
CheckEqual(Size(group), 443520, "Order of M22");;
freeMap := EpimorphismFromFreeGroup(group);;
freeGenerators := GeneratorsOfGroup(Source(freeMap));;
CheckEqual(List(freeGenerators, x -> Image(freeMap, x)), d55Perms, "M22 generators");;
d55Image := g -> MappedWord(PreImagesRepresentative(freeMap, g), freeGenerators, d55Mats);;

# H-hat^0(Q,D55) is fixed points modulo the image of the group norm.
TateCharacter := function(perms, expectedOrder)
    local normalizer, q, pMatrices, nMatrices, n, fixed, norm, normBasis, v;
    normalizer := Group(perms);
    q := PCore(normalizer, 3);
    CheckEqual([Size(normalizer), Size(q)], [72, expectedOrder], "Local group orders");
    pMatrices := List(GeneratorsOfGroup(q), d55Image);
    nMatrices := List(perms, d55Image);
    n := Length(d55Mats[1]);
    fixed := NullspaceMat(TransposedMat(Concatenation(List(pMatrices,
        a -> TransposedMat(a - IdentityMat(n, field))))));
    norm := Sum(Elements(q), d55Image);
    normBasis := BaseMat(norm);
    CheckEqual(Length(fixed) - Length(normBasis), 1, "Dimension of Tate cohomology");
    v := First(fixed, w -> RankMat(Concatenation(normBasis, [w])) > Length(normBasis));
    return List(nMatrices, a -> First(Elements(field), x ->
        RankMat(Concatenation(normBasis, [v*a - x*v])) = Length(normBasis)));
end;;

Twist := function(matrices, scalars)
    return List([1..Length(matrices)], i -> scalars[i]*matrices[i]);
end;;

CheckEqual(gd49Perms, gd49dualPerms, "Generators for the dual 49s");;
CheckEqual(gd49Perms, gd231Perms, "Generators for 231");;
CheckEqual(gd21Perms, gd210Perms, "Generators for 21 and 210");;
fullScalars := TateCharacter(gd49Perms, 9);;
cyclicScalars := TateCharacter(gd21Perms, 3);;
CheckEqual(List(fullScalars, IntFFE), [1,2,2], "Sylow-normalizer character");;
CheckEqual(List(cyclicScalars, IntFFE), [1,1,1,1,1,1], "Cyclic-normalizer character");;

for pair in [[gd49Mats, gd49dualMats], [gd49dualMats, gd49Mats]] do
    subject := Twist(pair[1], fullScalars);;
    CheckEqual(IsomorphicOverF3(subject, pair[1]), false, "A 49 is not fixed");;
    CheckEqual(IsomorphicOverF3(subject, pair[2]), true, "The 49s are interchanged");;
od;
CheckEqual(IsomorphicOverF3(Twist(gd231Mats, fullScalars), gd231Mats), true, "231 is fixed");;
CheckEqual(IsomorphicOverF3(gd21Mats, gd210Mats), false, "Distinct cyclic Green correspondents");;

tbl := CharacterTable("2.M22");;
ordinary := Irr(tbl);;
br := BrauerTable(tbl, 3);;
simple := Irr(br);;
CheckEqual(ordinary[13]^2, ordinary[4]+ordinary[5], "Square of the first 10");;
CheckEqual(ordinary[14]^2, ordinary[3]+ordinary[5], "Square of the other 10");;
CheckEqual(List([3,4,5], i -> ordinary[i][1]), [45,45,55], "Ordinary constituents");;
CheckEqual(List(BlocksInfo(br){[3,4]}, b -> b.defect), [0,0], "Projective 45s");;
positive := List(Filtered(BlocksInfo(br), b -> b.defect>0), b -> b.modchars);;
CheckEqual(positive, [[1,5,6,7,10],[2,9],[11,12,13,17,18],[14,19]], "Positive block labels");;
frob := PermList(List(simple, c -> Position(simple, List(c, x -> GaloisCyc(x, 3)))));;
CheckEqual(frob, (3,4)(11,12)(17,18), "Frobenius on the Brauer table");;
decomp := DecompositionMatrix(br);;
cartan := TransposedMat(decomp)*decomp;;
for block in positive do
    CheckEqual(ForAll(Flat(cartan{block}{block}), entry -> entry>0), true, "Positive Cartan entries");;
od;

# The faithful full-defect action follows from its four faithful linear Green
# correspondents and its unique two-dimensional faithful one (see results/stable-simple-rank/m22_frobenius.md).
tensor := (1,7)(5,6)(11,12)(17,18);;
for i in [1..4] do
    block := positive[i];;
    opposite := positive[[3,4,1,2][i]];;
    n := Length(Cycles(frob*tensor, block));;
    target := Length(Cycles(frob, opposite));;
    CheckEqual(n, target, "Frobenius orbit count against the opposite sector");;
    Print("Block ", List(simple{block}, c -> c[1]), " gives ", n, " = ", target, "\n");
od;
Print("GAP ", GAPInfo.Version, ", CTblLib ", PackageInfo("ctbllib")[1].Version,
      ". Local characters ", List(fullScalars, IntFFE), " and ", List(cyclicScalars, IntFFE), ".\n");
if IsReadableFile("simultaneous.g") then Read("simultaneous.g"); fi;
QUIT;
