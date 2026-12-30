# GAP/QPA verification of the Gorsky--Williams counterexample.
#
# Run with a standard GAP installation containing QPA:
#
#   gap -q experiments/paper-conjecture-resolutions/verify-gorsky-williams-counterexample-gap.g
#
# To run only selected fields, preassign GWFields; for example:
#
#   gap -q -c 'GWFields := ["Q","4"];; Read("experiments/paper-conjecture-resolutions/verify-gorsky-williams-counterexample-gap.g");'
#
if LoadPackage("qpa") = fail then
    Error("the GAP package QPA is required");
fi;

GWRequire := function(condition, message)
    if not condition then
        Error(Concatenation("verification failed: ", message));
    fi;
end;

GWBuildAlgebra := function(field)
    local Q, kQ;

    Q := Quiver(
        4,
        [
            [1, 2, "a"],
            [1, 3, "b"],
            [1, 4, "c"],
            [2, 3, "d"]
        ]
    );
    kQ := PathAlgebra(field, Q);
    return kQ / [kQ.a * kQ.d];
end;

GWExplicitIndecomposableCatalog := function(A, field)
    local module;

    module := function(dimensionVector, maps)
        local fieldMaps;

        fieldMaps := List(
            maps,
            entry -> [
                entry[1],
                List(
                    entry[2],
                    row -> List(row, scalar -> scalar * One(field))
                )
            ]
        );
        return RightModuleOverPathAlgebra(A, dimensionVector, fieldMaps);
    end;
    return [
        module([1,0,0,0], []),
        module([0,1,0,0], []),
        module([0,0,1,0], []),
        module([0,0,0,1], []),
        module([1,1,0,0], [["a", [[1]]]]),
        module([1,0,1,0], [["b", [[1]]]]),
        module([1,0,0,1], [["c", [[1]]]]),
        module([0,1,1,0], [["d", [[1]]]]),
        module([1,1,0,1], [["a", [[1]]], ["c", [[1]]]]),
        module([1,1,1,0], [["b", [[1]]], ["d", [[1]]]]),
        module([1,1,1,0], [["a", [[1]]], ["b", [[1]]]]),
        module([1,0,1,1], [["b", [[1]]], ["c", [[1]]]]),
        module(
            [1,2,1,0],
            [["a", [[1,0]]], ["b", [[1]]], ["d", [[0],[1]]]]
        ),
        module(
            [1,1,1,1],
            [["a", [[1]]], ["b", [[1]]], ["c", [[1]]]]
        ),
        module(
            [1,1,1,1],
            [["b", [[1]]], ["c", [[1]]], ["d", [[1]]]]
        ),
        module(
            [2,1,1,1],
            [
                ["a", [[1],[0]]],
                ["b", [[0],[1]]],
                ["c", [[1],[1]]]
            ]
        ),
        module(
            [1,2,1,1],
            [
                ["a", [[0,1]]],
                ["b", [[1]]],
                ["c", [[1]]],
                ["d", [[1],[0]]]
            ]
        ),
        module(
            [2,2,1,1],
            [
                ["a", [[1,0],[0,0]]],
                ["b", [[0],[1]]],
                ["c", [[1],[1]]],
                ["d", [[0],[1]]]
            ]
        ),
        module(
            [2,2,2,1],
            [
                ["a", [[0,0],[1,0]]],
                ["b", [[1,0],[0,1]]],
                ["c", [[1],[1]]],
                ["d", [[0,0],[0,1]]]
            ]
        )
    ];
end;

GWModuleClassIndex := function(modules, candidate)
    local i;

    for i in [1 .. Length(modules)] do
        if DimensionVector(modules[i]) = DimensionVector(candidate)
           and IsomorphicModules(modules[i], candidate) then
            return i;
        fi;
    od;
    return fail;
end;

GWAddModuleClass := function(modules, candidate)
    if Dimension(candidate) = 0 then
        return;
    fi;
    if GWModuleClassIndex(modules, candidate) = fail then
        Add(modules, candidate);
    fi;
end;

GWIndecomposableCatalog := function(A)
    local modules, family, module, cursor, morphisms, candidates, translated,
          candidate;

    modules := [];
    for family in [
        IndecProjectiveModules(A),
        IndecInjectiveModules(A),
        SimpleModules(A)
    ] do
        for module in family do
            GWAddModuleClass(modules, module);
        od;
    od;

    cursor := 1;
    while cursor <= Length(modules) do
        module := modules[cursor];
        candidates := [];

        # QPA's decomposition of the zero radical has no summands.  Avoid
        # asking for irreducible maps in precisely that boundary case.
        if not (IsProjectiveModule(module) and Dimension(module) = 1) then
            morphisms := IrreducibleMorphismsEndingIn(module);
            Append(candidates, List(morphisms, Source));
        fi;
        if not (IsInjectiveModule(module) and Dimension(module) = 1) then
            morphisms := IrreducibleMorphismsStartingIn(module);
            Append(candidates, List(morphisms, Range));
        fi;

        translated := DTr(module);
        if Dimension(translated) > 0 then
            Append(candidates, DecomposeModule(translated));
        fi;
        translated := TrD(module);
        if Dimension(translated) > 0 then
            Append(candidates, DecomposeModule(translated));
        fi;

        for candidate in candidates do
            GWAddModuleClass(modules, candidate);
            GWRequire(
                Length(modules) <= 64,
                "Auslander--Reiten closure exceeded the safety bound"
            );
        od;
        cursor := cursor + 1;
    od;

    return modules;
end;

GWModuleSignature := function(module)
    return [
        DimensionVector(module),
        DimensionVector(TopOfModule(module)),
        DimensionVector(SocleOfModule(module))
    ];
end;

GWEndomorphismLocalityCertifiesIndecomposable := function(module)
    local endomorphisms, radical;

    endomorphisms := EndOverAlgebra(module);
    radical := RadicalOfAlgebra(endomorphisms);
    return Dimension(endomorphisms) - Dimension(radical) = 1;
end;

GWSignatureModuleIndex := function(modules, signature)
    local matches;

    matches := Filtered(
        [1 .. Length(modules)],
        i -> GWModuleSignature(modules[i]) = signature
    );
    GWRequire(Length(matches) = 1, "module signature is not unique");
    return matches[1];
end;

GWContains := function(big, small)
    return ForAll(small, x -> x in big);
end;

GWStrictlyContains := function(big, small)
    return Length(big) > Length(small) and GWContains(big, small);
end;

GWSupportTauTiltingData := function(A, modules)
    local n, rank, projectives, tauModules, homTauZero, projectiveHomZero,
          i, j, moduleCount, moduleIndices, shiftedCount, shiftedVertices,
          states, terms, memberships, members, x;

    n := Length(modules);
    projectives := IndecProjectiveModules(A);
    rank := Length(projectives);
    tauModules := List(modules, DTr);

    homTauZero := List(
        [1 .. n],
        i -> List(
            [1 .. n],
            j -> Length(HomOverAlgebra(modules[i], tauModules[j])) = 0
        )
    );
    projectiveHomZero := List(
        [1 .. rank],
        i -> List(
            [1 .. n],
            j -> Length(HomOverAlgebra(projectives[i], modules[j])) = 0
        )
    );

    states := [];
    for moduleCount in [0 .. rank] do
        shiftedCount := rank - moduleCount;
        for moduleIndices in Combinations([1 .. n], moduleCount) do
            if ForAll(
                moduleIndices,
                i -> ForAll(moduleIndices, j -> homTauZero[i][j])
            ) then
                for shiftedVertices in Combinations([1 .. rank], shiftedCount) do
                    if ForAll(
                        shiftedVertices,
                        i -> ForAll(
                            moduleIndices,
                            j -> projectiveHomZero[i][j]
                        )
                    ) then
                        terms := Set(
                            Concatenation(
                                moduleIndices,
                                List(shiftedVertices, i -> n + i)
                            )
                        );
                        Add(
                            states,
                            rec(
                                modules := ShallowCopy(moduleIndices),
                                shifted := ShallowCopy(shiftedVertices),
                                terms := terms
                            )
                        );
                    fi;
                od;
            fi;
        od;
    od;

    memberships := [];
    for i in [1 .. Length(states)] do
        if Length(states[i].modules) = 0 then
            Add(memberships, []);
        else
            members := [];
            for x in [1 .. n] do
                if ForAll(
                    states[i].modules,
                    j -> homTauZero[x][j]
                ) and ForAll(
                    states[i].shifted,
                    j -> projectiveHomZero[j][x]
                ) then
                    Add(members, x);
                fi;
            od;
            Add(memberships, members);
        fi;
    od;

    GWRequire(
        Length(Set(memberships)) = Length(states),
        "distinct support tau-tilting pairs have the same Fac class"
    );

    return rec(
        projectives := projectives,
        states := states,
        memberships := memberships
    );
end;

GWHasseEdges := function(memberships)
    local edges, top, bottom, middle;

    edges := [];
    for top in [1 .. Length(memberships)] do
        for bottom in [1 .. Length(memberships)] do
            if top <> bottom
               and GWStrictlyContains(memberships[top], memberships[bottom])
               and not ForAny(
                   [1 .. Length(memberships)],
                   middle -> GWStrictlyContains(
                       memberships[top], memberships[middle]
                   ) and GWStrictlyContains(
                       memberships[middle], memberships[bottom]
                   )
               ) then
                Add(edges, [top, bottom]);
            fi;
        od;
    od;
    return edges;
end;

GWAllMaximalChains := function(top, bottom, edges, vertexCount)
    local downward, edge, chains, visit;

    downward := List([1 .. vertexCount], i -> []);
    for edge in edges do
        Add(downward[edge[1]], edge[2]);
    od;
    chains := [];
    visit := function(vertex, path)
        local target;

        if vertex = bottom then
            Add(chains, path);
            return;
        fi;
        for target in downward[vertex] do
            visit(target, Concatenation(path, [target]));
        od;
    end;
    visit(top, [top]);
    return chains;
end;

GWPathAlongFace := function(source, sink, first, orientedEdges)
    local path, current, options;

    path := [source, first];
    current := first;
    while current <> sink do
        options := List(
            Filtered(orientedEdges, edge -> edge[1] = current),
            edge -> edge[2]
        );
        GWRequire(Length(options) = 1, "a polygon side branches");
        current := options[1];
        Add(path, current);
    od;
    return path;
end;

GWRankTwoFaces := function(states, edges)
    local rank, commonSets, state, common, vertices, faceEdges, degrees,
          orientedEdges, sources, sinks, source, sink, firstVertices, paths,
          faces;

    rank := Length(states[1].terms);
    commonSets := [];
    for state in states do
        for common in Combinations(state.terms, rank - 2) do
            AddSet(commonSets, common);
        od;
    od;

    faces := [];
    for common in commonSets do
        vertices := Filtered(
            [1 .. Length(states)],
            i -> GWContains(states[i].terms, common)
        );
        faceEdges := Filtered(
            edges,
            edge -> edge[1] in vertices and edge[2] in vertices
        );
        degrees := List(
            vertices,
            vertex -> Number(
                faceEdges,
                edge -> vertex = edge[1] or vertex = edge[2]
            )
        );
        GWRequire(
            Length(vertices) >= 4 and ForAll(degrees, degree -> degree = 2),
            "a candidate does not have polygon form"
        );

        orientedEdges := faceEdges;
        sources := Filtered(
            vertices,
            vertex -> not ForAny(
                orientedEdges,
                edge -> edge[2] = vertex
            )
        );
        sinks := Filtered(
            vertices,
            vertex -> not ForAny(
                orientedEdges,
                edge -> edge[1] = vertex
            )
        );
        GWRequire(
            Length(sources) = 1 and Length(sinks) = 1,
            "a polygon has no unique source and sink"
        );
        source := sources[1];
        sink := sinks[1];
        firstVertices := List(
            Filtered(orientedEdges, edge -> edge[1] = source),
            edge -> edge[2]
        );
        GWRequire(Length(firstVertices) = 2, "a polygon has fewer than two sides");
        paths := List(
            firstVertices,
            first -> GWPathAlongFace(source, sink, first, orientedEdges)
        );
        GWRequire(
            Length(Intersection(paths[1]{[2 .. Length(paths[1]) - 1]},
                                paths[2]{[2 .. Length(paths[2]) - 1]})) = 0,
            "polygon sides meet before the sink"
        );
        Add(
            faces,
            rec(common := common, left := paths[1], right := paths[2])
        );
    od;
    return faces;
end;

GWReplacements := function(chain, old, new)
    local replacements, start, oldLength, prefix, suffix;

    replacements := [];
    oldLength := Length(old);
    for start in [1 .. Length(chain) - oldLength + 1] do
        if chain{[start .. start + oldLength - 1]} = old then
            prefix := chain{[1 .. start - 1]};
            suffix := chain{[start + oldLength .. Length(chain)]};
            Add(replacements, Concatenation(prefix, new, suffix));
        fi;
    od;
    return replacements;
end;

GWUnionFindRoot := function(parent, item)
    local current, next;

    current := item;
    while parent[current] <> current do
        current := parent[current];
    od;
    while parent[item] <> item do
        next := parent[item];
        parent[item] := current;
        item := next;
    od;
    return current;
end;

GWUnionFindJoin := function(parent, left, right)
    local leftRoot, rightRoot;

    leftRoot := GWUnionFindRoot(parent, left);
    rightRoot := GWUnionFindRoot(parent, right);
    if leftRoot <> rightRoot then
        parent[rightRoot] := leftRoot;
    fi;
end;

GWQuotientMaximalGreenSequences := function(states, chains, faces)
    local squares, oriented, unoriented, face, leftLength, rightLength,
          parent, i, replacement, target, roots, classes, summandSets,
          class, summands, deformationEdges, sourceClass, targetClass,
          orientedFace;

    squares := [];
    oriented := [];
    unoriented := [];
    for face in faces do
        leftLength := Length(face.left) - 1;
        rightLength := Length(face.right) - 1;
        if leftLength = 2 and rightLength = 2 then
            Add(squares, [face.left, face.right]);
        elif leftLength = 2 and rightLength > 2 then
            Add(oriented, [face.right, face.left]);
        elif rightLength = 2 and leftLength > 2 then
            Add(oriented, [face.left, face.right]);
        else
            GWRequire(
                leftLength > 2 and rightLength > 2,
                "invalid polygon side lengths"
            );
            Add(unoriented, [face.left, face.right]);
        fi;
    od;

    parent := [1 .. Length(chains)];
    for i in [1 .. Length(chains)] do
        for face in squares do
            for replacement in GWReplacements(chains[i], face[1], face[2]) do
                target := Position(chains, replacement);
                GWRequire(target <> fail, "square replacement is not maximal");
                GWUnionFindJoin(parent, i, target);
            od;
            for replacement in GWReplacements(chains[i], face[2], face[1]) do
                target := Position(chains, replacement);
                GWRequire(target <> fail, "square replacement is not maximal");
                GWUnionFindJoin(parent, i, target);
            od;
        od;
    od;

    roots := Set(
        List([1 .. Length(chains)], i -> GWUnionFindRoot(parent, i))
    );
    classes := List(
        [1 .. Length(chains)],
        i -> Position(roots, GWUnionFindRoot(parent, i))
    );

    summandSets := List([1 .. Length(roots)], i -> fail);
    for i in [1 .. Length(chains)] do
        class := classes[i];
        summands := Set(
            Concatenation(List(chains[i], vertex -> states[vertex].terms))
        );
        if summandSets[class] = fail then
            summandSets[class] := summands;
        else
            GWRequire(
                summandSets[class] = summands,
                "square equivalence changed the summand set"
            );
        fi;
    od;

    deformationEdges := [];
    for i in [1 .. Length(chains)] do
        sourceClass := classes[i];
        for orientedFace in oriented do
            for replacement in GWReplacements(
                chains[i], orientedFace[1], orientedFace[2]
            ) do
                target := Position(chains, replacement);
                GWRequire(target <> fail, "polygon replacement is not maximal");
                targetClass := classes[target];
                AddSet(deformationEdges, [sourceClass, targetClass]);
            od;
        od;
    od;

    return rec(
        classes := classes,
        summandSets := summandSets,
        squares := squares,
        oriented := oriented,
        unoriented := unoriented,
        deformationEdges := deformationEdges
    );
end;

GWUsedModuleSignatures := function()
    return rec(
        labels := [0, 2, 3, 4, 6, 7, 8, 10, 11, 13, 15],
        signatures := [
            [[1,0,0,0], [1,0,0,0], [1,0,0,0]],
            [[0,0,1,0], [0,0,1,0], [0,0,1,0]],
            [[0,0,0,1], [0,0,0,1], [0,0,0,1]],
            [[1,1,0,0], [1,0,0,0], [0,1,0,0]],
            [[1,0,0,1], [1,0,0,0], [0,0,0,1]],
            [[0,1,1,0], [0,1,0,0], [0,0,1,0]],
            [[1,1,0,1], [1,0,0,0], [0,1,0,1]],
            [[1,1,1,0], [1,0,0,0], [0,1,1,0]],
            [[1,0,1,1], [1,0,0,0], [0,0,1,1]],
            [[1,1,1,1], [1,0,0,0], [0,1,1,1]],
            [[2,1,1,1], [2,0,0,0], [0,1,1,1]]
        ]
    );
end;

GWLabelModuleIndex := function(label, labels, moduleIndices)
    local position;

    position := Position(labels, label);
    GWRequire(position <> fail, "unknown witness module label");
    return moduleIndices[position];
end;

GWWitnessRecords := function()
    return rec(
        source := [
            [[2,3,7,13], []],
            [[2,3,11,13], []],
            [[3,8,11,13], []],
            [[8,10,11,13], []],
            [[8,10,11,15], []],
            [[4,8,10,15], []],
            [[4,6,8,15], []],
            [[4,6,8], [2]],
            [[0,4,6], [2]],
            [[0,4], [2,3]],
            [[0], [1,2,3]],
            [[], [0,1,2,3]]
        ],
        target := [
            [[2,3,7,13], []],
            [[2,7,10,13], []],
            [[2,7,10], [3]],
            [[2,7], [0,3]],
            [[2], [0,1,3]],
            [[], [0,1,2,3]]
        ]
    );
end;

GWStateFromWitnessRecord := function(record, states, labels, moduleIndices)
    local wantedModules, wantedShifted, matches;

    wantedModules := Set(
        List(
            record[1],
            label -> GWLabelModuleIndex(label, labels, moduleIndices)
        )
    );
    wantedShifted := Set(List(record[2], vertex -> vertex + 1));
    matches := Filtered(
        [1 .. Length(states)],
        i -> states[i].modules = wantedModules
             and states[i].shifted = wantedShifted
    );
    GWRequire(Length(matches) = 1, "witness state did not match uniquely");
    return matches[1];
end;

GWReachableFrom := function(source, edges)
    local reached, changed, edge;

    reached := [source];
    changed := true;
    while changed do
        changed := false;
        for edge in edges do
            if edge[1] in reached and not edge[2] in reached then
                AddSet(reached, edge[2]);
                changed := true;
            fi;
        od;
    od;
    return reached;
end;

GWVerifyField := function(field, fieldName, compareARClosure)
    local A, modules, finiteType, signatures, labels, moduleIndices, data,
          states, memberships, edges, top, bottom, chains, faces, quotient,
          witnesses, sourceChain, targetChain, sourcePosition, targetPosition,
          sourceClass, targetClass, reachable, sourceSummands, targetSummands,
          lengthFourClasses, hnMaximumClass, classesReachingHNMaximum, i;

    Print("Verifying ", fieldName, " with GAP ", GAPInfo.Version,
          " and QPA ", PackageInfo("qpa")[1].Version, "\n");
    A := GWBuildAlgebra(field);
    GWRequire(Dimension(A) = 8, "algebra dimension is not eight");
    finiteType := IsFiniteTypeAlgebra(A);
    GWRequire(finiteType = true, "QPA did not certify finite representation type");

    modules := GWExplicitIndecomposableCatalog(A, field);
    GWRequire(Length(modules) = 19, "indecomposable module count is not 19");
    GWRequire(
        ForAll(modules, GWEndomorphismLocalityCertifiesIndecomposable),
        "the module catalog contains a decomposable module"
    );
    GWRequire(
        Length(Set(List(modules, GWModuleSignature))) = Length(modules),
        "the module signatures are not pairwise distinct"
    );
    if compareARClosure then
        GWRequire(
            ForAll(
                GWIndecomposableCatalog(A),
                module -> GWModuleClassIndex(modules, module) <> fail
            ),
            "the explicit catalog does not contain the AR closure"
        );
    fi;

    signatures := GWUsedModuleSignatures();
    labels := signatures.labels;
    moduleIndices := List(
        signatures.signatures,
        signature -> GWSignatureModuleIndex(modules, signature)
    );

    data := GWSupportTauTiltingData(A, modules);
    states := data.states;
    memberships := data.memberships;
    GWRequire(Length(states) = 64, "support tau-tilting pair count is not 64");
    edges := GWHasseEdges(memberships);
    GWRequire(Length(edges) = 128, "Hasse edge count is not 128");
    GWRequire(
        ForAll(
            edges,
            edge -> Length(
                Intersection(states[edge[1]].terms, states[edge[2]].terms)
            ) = 3
        ),
        "a Hasse edge is not a mutation"
    );

    top := PositionProperty(memberships, members -> Length(members) = 19);
    bottom := PositionProperty(memberships, IsEmpty);
    GWRequire(top <> fail and bottom <> fail, "top or bottom state is missing");
    chains := GWAllMaximalChains(top, bottom, edges, Length(states));
    GWRequire(Length(chains) = 698, "maximal green sequence count is not 698");

    faces := GWRankTwoFaces(states, edges);
    GWRequire(Length(faces) = 83, "polygon count is not 83");
    quotient := GWQuotientMaximalGreenSequences(states, chains, faces);
    GWRequire(Length(quotient.squares) = 35, "square count is not 35");
    GWRequire(Length(quotient.oriented) = 44, "oriented polygon count is not 44");
    GWRequire(Length(quotient.unoriented) = 4, "unoriented polygon count is not 4");
    GWRequire(Length(quotient.summandSets) = 70, "equivalence class count is not 70");
    GWRequire(
        Length(quotient.deformationEdges) = 112,
        "increasing elementary polygonal deformation count is not 112"
    );
    lengthFourClasses := Set(
        List(
            Filtered([1 .. Length(chains)], i -> Length(chains[i]) = 5),
            i -> quotient.classes[i]
        )
    );
    GWRequire(
        Length(lengthFourClasses) = 1,
        "the length-four maximum is not unique up to squares"
    );
    hnMaximumClass := lengthFourClasses[1];
    classesReachingHNMaximum := Filtered(
        [1 .. Length(quotient.summandSets)],
        i -> hnMaximumClass in GWReachableFrom(
            i, quotient.deformationEdges
        )
    );
    GWRequire(
        Length(classesReachingHNMaximum) = 69,
        "the deformation/HN separation count is not one"
    );

    witnesses := GWWitnessRecords();
    sourceChain := List(
        witnesses.source,
        record -> GWStateFromWitnessRecord(
            record, states, labels, moduleIndices
        )
    );
    targetChain := List(
        witnesses.target,
        record -> GWStateFromWitnessRecord(
            record, states, labels, moduleIndices
        )
    );
    sourcePosition := Position(chains, sourceChain);
    targetPosition := Position(chains, targetChain);
    GWRequire(sourcePosition <> fail, "source witness is not maximal");
    GWRequire(targetPosition <> fail, "target witness is not maximal");

    sourceClass := quotient.classes[sourcePosition];
    targetClass := quotient.classes[targetPosition];
    sourceSummands := quotient.summandSets[sourceClass];
    targetSummands := quotient.summandSets[targetClass];
    GWRequire(
        GWContains(sourceSummands, targetSummands),
        "the witness does not satisfy summand inclusion"
    );
    reachable := GWReachableFrom(sourceClass, quotient.deformationEdges);
    GWRequire(Length(reachable) = 9, "source reachability count is not nine");
    GWRequire(
        not targetClass in reachable,
        "[G] <=_pentagon [G'] unexpectedly holds"
    );

    Print("  indecomposables: 19\n");
    Print("  support tau-tilting pairs: 64\n");
    Print("  maximal green sequences: 698\n");
    Print("  equivalence classes: 70\n");
    Print("  classes reaching the canonical HN maximum: 69\n");
    Print("  classes missing the canonical HN maximum: 1\n");
    Print("  S_tau(G) properly contains S_tau(G'): true\n");
    Print("  [G] <=_pentagon [G']: false\n");
    Print(fieldName, " verified.\n\n");
end;

if not IsBound(GWFields) then
    GWFields := [
        "Q", "2", "3", "4", "5", "7", "8", "9", "11", "101", "1009"
    ];
fi;
GWShouldVerifyField := function(label)
    return label in GWFields;
end;

if GWShouldVerifyField("Q") then
    GWVerifyField(Rationals, "Q", false);
fi;
if GWShouldVerifyField("2") then
    GWVerifyField(GF(2), "GF(2)", true);
fi;
if GWShouldVerifyField("3") then
    GWVerifyField(GF(3), "GF(3)", true);
fi;
if GWShouldVerifyField("4") then
    GWVerifyField(GF(4), "GF(4)", true);
fi;
if GWShouldVerifyField("5") then
    GWVerifyField(GF(5), "GF(5)", true);
fi;
if GWShouldVerifyField("7") then
    GWVerifyField(GF(7), "GF(7)", true);
fi;
if GWShouldVerifyField("8") then
    GWVerifyField(GF(8), "GF(8)", false);
fi;
if GWShouldVerifyField("9") then
    GWVerifyField(GF(9), "GF(9)", false);
fi;
if GWShouldVerifyField("11") then
    GWVerifyField(GF(11), "GF(11)", false);
fi;
if GWShouldVerifyField("101") then
    GWVerifyField(GF(101), "GF(101)", false);
fi;
if GWShouldVerifyField("1009") then
    GWVerifyField(GF(1009), "GF(1009)", false);
fi;
Print("All selected field checks passed.\n");

QUIT;
