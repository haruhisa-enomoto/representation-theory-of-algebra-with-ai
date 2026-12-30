# Print a JSON certificate for the two regular degree-four slot groups.
# GAP 4.11.1, Polycyclic 2.15.1. No input file or third-party JSON writer.
if LoadPackage("polycyclic") <> true then Error("Polycyclic is required"); fi;
Reset(GlobalMersenneTwister, 1);;
Reset(GlobalRandomSource, 1);;

BinaryTuplesFour := List(Tuples([0,1], 4), bits ->
    Set(Concatenation(List([0..3], i ->
        [4*i+1+bits[i+1], 4*i+3+bits[i+1]]))));;

SlotPermutationFour := function(g)
    return PermList(List([0..3], i -> 1+QuoInt((4*i+1)^g-1, 4)));
end;;

# Count regular conjugacy classes for every character of the Schur multiplier
# of the ambient group, restricted to each group in 'stabilizers'.
ProjectiveClassCountsFour := function(ambient, stabilizers)
    local iso, extension, multiplier, basis, orders, exponent, weights,
          counts, stabilizer, class, element, lift, centralizer, vectors,
          character, i;
    iso := IsomorphismPcpGroup(ambient);
    extension := SchurExtensionEpimorphism(Range(iso));
    multiplier := TorsionSubgroup(Kernel(extension));
    basis := Pcp(multiplier, "snf");
    orders := RelativeOrdersOfPcp(basis);
    if Product(orders) <> Size(multiplier) or
       not ForAll([1..Length(orders)], i -> Order(basis[i])=orders[i]) then
        Error("Schur coordinates are not a direct cyclic product");
    fi;
    exponent := 1;
    if Length(orders)>0 then exponent:=Lcm(orders); fi;
    weights := Cartesian(List(orders, n -> [0..n-1]));
    counts := List(weights, w -> 0);
    for stabilizer in stabilizers do
        for class in ConjugacyClasses(stabilizer) do
            element := Representative(class);
            lift := PreImagesRepresentative(extension, Image(iso,element));
            centralizer := GeneratorsOfGroup(Centralizer(stabilizer,element));
            vectors := Set(List(centralizer, h -> ExponentsByPcp(basis,
                Comm(lift,PreImagesRepresentative(extension, Image(iso,h))))));
            for i in [1..Length(weights)] do
                character := weights[i];
                if ForAll(vectors, v -> Sum([1..Length(orders)],
                    j -> v[j]*character[j]*(exponent/orders[j])) mod exponent=0) then
                    counts[i] := counts[i]+1;
                fi;
            od;
        od;
    od;
    if counts[1] <> Sum(stabilizers, NrConjugacyClasses) then
        Error("the zero Schur character disagrees with the ordinary class count");
    fi;
    return [orders,counts];
end;;

CheckLiftFour := function(group, slotGroup)
    local projection, even, kept, orbit, stabilizer, partner, untwisted,
          countData, odd, orders, number, generators;
    projection := GroupHomomorphismByFunction(group, SymmetricGroup(4),
                                               SlotPermutationFour);
    if Image(projection)<>slotGroup then Error("incorrect slot image"); fi;
    even := PreImage(projection, Intersection(slotGroup,AlternatingGroup(4)));
    if Index(group,even)<>2 then Error("the factor sign is trivial"); fi;
    kept := [];
    untwisted := 0;
    for orbit in Orbits(even,BinaryTuplesFour,OnSets) do
        stabilizer := Stabilizer(even,orbit[1],OnSets);
        untwisted := untwisted+NrConjugacyClasses(stabilizer);
        partner := PositionProperty(kept, old ->
            Size(old)=Size(stabilizer) and IsConjugate(group,old,stabilizer));
        if partner=fail then Add(kept,stabilizer); else Remove(kept,partner); fi;
    od;
    if not IsEvenInt(untwisted) then Error("odd untwisted count"); fi;
    orders := [];
    number := 0;
    if Length(kept)>0 then
        countData := ProjectiveClassCountsFour(group,kept);
        orders := countData[1];
        number := Length(countData[2]);
        odd := PositionProperty(countData[2],IsOddInt);
        if odd<>fail then Error("odd twisted count at character ",odd); fi;
    fi;
    # Enough input to recheck this row independently of complement enumeration.
    generators := List(GeneratorsOfGroup(group), g -> List([1..16], i->i^g));
    return [Size(group),generators,untwisted,Length(kept),orders,number,0];
end;;

SlotCaseFour := function(expected)
    local translations, rotation, mirror, slots, fullGroup, subgroups,
          stable, kernel, quotient, image, normal, complements, complement,
          lifted, row, rows, paired, characters, count;
    translations := Group(List([0..3], i->CycleFromList([4*i+1..4*i+4])));
    rotation := PermList(List([1..16], j->1+((j-1+4) mod 16)));
    if expected=8 then mirror:=Product([1..4],j->(j,8+j));
    else mirror:=Product([1..4],j->(j,4+j)); fi;
    slots := Group(SlotPermutationFour(rotation),SlotPermutationFour(mirror));
    fullGroup := ClosureGroup(translations,Group(rotation,mirror));
    if Size(slots)<>expected or Size(fullGroup)<>256*expected then
        Error("incorrect ambient wreath product");
    fi;
    subgroups := AllSubgroups(translations);
    stable := Filtered(subgroups, d->IsNormal(fullGroup,d));
    rows := [];
    for kernel in stable do
        quotient := NaturalHomomorphismByNormalSubgroup(fullGroup,kernel);
        image := Image(quotient);
        normal := Image(quotient,translations);
        if IsTrivial(normal) then complements:=[image];
        else complements:=ComplementClassesRepresentatives(image,normal); fi;
        for complement in complements do
            lifted := PreImage(quotient,complement);
            if Intersection(lifted,translations)<>kernel then
                Error("unsafe complement lift");
            fi;
            row := CheckLiftFour(lifted,slots);
            Add(rows,row);
        od;
    od;
    paired := Number(rows, row->row[4]=0);
    characters := Sum(rows,row->row[6]);
    count := [Length(rows),paired,characters];
    if (expected=8 and count<>[109,9,1559]) or
       (expected=24 and count<>[25,2,130]) then
        Error("unexpected coverage ",expected," ",count);
    fi;
    return [expected,Length(subgroups),Length(stable),count,rows];
end;;

# Full regularity for the trivial multiplier of C2 x C2; only the identity class
# is regular in its nontrivial multiplier, giving one matrix block of degree 2.
controlFour := Group((1,2),(3,4));;
if Set(ProjectiveClassCountsFour(controlFour,[controlFour])[2])<>[1,4] then
    Error("Klein four control failed");
fi;
dihedralFour := SlotCaseFour(8);;
symmetricFour := SlotCaseFour(24);;
jsonFour := OutputTextUser();;
SetPrintFormattingStatus(jsonFour,false);;
PrintTo(jsonFour,"{\"gap\":\"",GAPInfo.Version,"\",\"polycyclic\":\"",
      PackageInfo("polycyclic")[1].Version,"\",\"rank_control\":[1,4],",
      "\"case_columns\":[\"slot_order\",\"translation_subgroups\",",
      "\"stable_translation_subgroups\",\"coverage\",\"lifts\"],",
      "\"coverage_columns\":[\"lifts\",\"canceled\",\"characters_checked\"],",
      "\"lift_columns\":[\"group_order\",\"generator_image_lists\",",
      "\"untwisted_count\",\"unpaired_stabilizers\",\"schur_orders_if_checked\",",
      "\"characters_checked\",\"odd_characters\"],",
      "\"cases\":", [dihedralFour,symmetricFour],"}\n");
QUIT;
