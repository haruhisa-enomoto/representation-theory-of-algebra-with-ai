# Exact relation and deformation ranks for three-layer, source-to-sink quadratic quivers.
# The Python experiment supplies the integer presentations and marked matrices.
if LoadPackage("qpa") = fail then QUIT_GAP(1); fi;

SixVertexOffsets := function(widths)
    local offsets, total, width;
    offsets := []; total := 0;
    for width in widths do Add(offsets, total); total := total + width; od;
    return offsets;
end;

SixVertexExt := function(field, arrows, relations, source, target)
    local a, b, i, j, h, u, r, s, t, mid, term, coeff, m, n, ma, na,
          zero, one, dims0, dims1, dims2, o0, o1, o2, d0, d1,
          ix, iy, entry, rank0, rank1;
    m := source[1]; n := target[1]; ma := source[2]; na := target[2];
    zero := Zero(field); one := One(field);
    dims0 := List([1..Length(m)], i -> m[i]*n[i]);
    dims1 := List(arrows, a -> m[a[1]]*n[a[2]]);
    dims2 := List(relations, r -> m[r[1]]*n[r[2]]);
    o0 := SixVertexOffsets(dims0); o1 := SixVertexOffsets(dims1);
    o2 := SixVertexOffsets(dims2);
    d0 := NullMat(Sum(dims0), Sum(dims1), field);
    d1 := NullMat(Sum(dims1), Sum(dims2), field);
    # Gauge differential along a:s->t is M_a Z_t - Z_s N_a.
    for a in [1..Length(arrows)] do
        s := arrows[a][1]; t := arrows[a][2];
        for h in [1..m[s]] do for j in [1..n[t]] do
            iy := o1[a] + (h-1)*n[t] + j;
            for u in [1..m[t]] do
                ix := o0[t] + (u-1)*n[t] + j;
                d0[ix][iy] := d0[ix][iy] + ma[a][h][u];
            od;
            for u in [1..n[s]] do
                ix := o0[s] + (h-1)*n[s] + u;
                d0[ix][iy] := d0[ix][iy] - na[a][u][j];
            od;
        od; od;
    od;
    # The differential at a composable length-two word a b is M_a X_b + X_a N_b.
    for r in [1..Length(relations)] do
        s := relations[r][1]; t := relations[r][2];
        for term in relations[r][3] do
            coeff := term[1]*one; a := term[2]; b := term[3]; mid := arrows[a][2];
            for h in [1..m[s]] do for j in [1..n[t]] do
                iy := o2[r] + (h-1)*n[t] + j;
                for u in [1..m[mid]] do
                    ix := o1[b] + (u-1)*n[t] + j;
                    d1[ix][iy] := d1[ix][iy] + coeff*ma[a][h][u];
                od;
                for u in [1..n[mid]] do
                    ix := o1[a] + (h-1)*n[mid] + u;
                    d1[ix][iy] := d1[ix][iy] + coeff*na[b][u][j];
                od;
            od; od;
        od;
    od;
    if not IsZero(d0*d1) then Error("the relation differential is not a complex"); fi;
    rank0 := RankMat(d0); rank1 := RankMat(d1);
    return [Sum(dims0)-rank0, Sum(dims1)-rank0-rank1, Sum(dims2)-rank1];
end;

SixVertexWindow := function(label, prime, arrows, relations, marks, pairs)
    local field, quiver, path, gens, walks, i, j, pos, m, r, q, v, t, c, n,
          board, rows, polynomial, coords, index, dim, max, scalarMarks, h,
          dims, matrices, pair, groups;
    field := GF(prime);
    quiver := Quiver(6, arrows); path := PathAlgebra(field, quiver);
    gens := List(arrows, a -> path.(a[3]));
    walks := []; index := [];
    for i in [1..Length(arrows)] do for j in [1..Length(arrows)] do
        if arrows[i][2]=arrows[j][1] then
            if IsZero(gens[i]*gens[j]) then Error("QPA path orientation mismatch"); fi;
            Add(walks, [i,j]); index[(i-1)*Length(arrows)+j] := Length(walks);
        fi;
    od; od;
    rows := NullMat(Length(relations), Length(walks), field);
    for r in [1..Length(relations)] do
        for t in relations[r][3] do
            pos := index[(t[2]-1)*Length(arrows)+t[3]];
            rows[r][pos] := rows[r][pos]+t[1]*One(field);
        od;
    od;
    dim := 6 + Length(arrows) + Length(walks) - RankMat(rows);
    Print("DIM ",label," ",prime," ",dim,"\n");
    # Since all relations go from sources to sinks, their ideal equals their span.
    # The normalized three-term projective bimodule presentation has no overlap term.
    scalarMarks := [];
    for h in [1..Length(marks)] do
        dims := marks[h][1]; matrices := [];
        for m in marks[h][2] do
            Add(matrices, List(m, row -> List(row, x -> x*One(field))));
        od;
        Add(scalarMarks, [dims,matrices]);
    od;
    for pair in pairs do
        groups := SixVertexExt(field, arrows, relations, scalarMarks[pair[1]], scalarMarks[pair[2]]);
        Print("PAIR ",label," ",prime," ",pair[3]," ",pair[4]," ",
              groups[1]," ",groups[2]," ",groups[3],"\n");
    od;
end;
