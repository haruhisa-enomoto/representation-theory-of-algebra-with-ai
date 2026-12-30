# Cross-check the translation algebra in original GAP/QPA over Q and GF(3).
if LoadPackage("qpa") = fail then QUIT_GAP(1); fi;
CheckTranslation := function(k)
    local q, path, x, y, rel, i, j, a, b, c, algebra, target, slopes,
          targets, current, cover, kernel, degree, row, expected, characteristic;
    q := Quiver(2, [[1,2,"x0"],[1,2,"y0"],[2,1,"x1"],[2,1,"y1"]]);
    path := PathAlgebra(k,q);
    x := [path.x0,path.x1]; y := [path.y0,path.y1]; rel := [];
    for i in [1,2] do
        j := 3-i;
        Append(rel,[x[i]*x[j]+(i-1)*x[i]*y[j],y[i]*x[j]+x[i]*y[j],y[i]*y[j]]);
        for a in [x[i],y[i]] do
            for b in [x[j],y[j]] do
                for c in [x[i],y[i]] do Add(rel,a*b*c); od;
            od;
        od;
    od;
    algebra := path/rel;
    if Dimension(algebra) <> 8 then return false; fi;
    target := s -> RightModuleOverPathAlgebra(algebra,[1,1],
        [["x0",[[-s*One(k)]]],["y0",[[One(k)]]],["x1",[[Zero(k)]]],["y1",[[Zero(k)]]]]);
    slopes := [0,1,2,-1]; targets := List(slopes,target); current := targets[1];
    for degree in [0..18] do
        if degree=0 then
            row := List(targets,t->Length(HomOverAlgebra(current,t)));
        else
            cover := ProjectiveCover(current); kernel := Kernel(cover);
            row := List(targets,t->Length(HomOverAlgebra(kernel,t))
                -Length(HomOverAlgebra(Source(cover),t))+Length(HomOverAlgebra(current,t)));
            current := kernel;
        fi;
        expected := List(slopes,s->Number([QuoInt(degree,2)*One(k)],value->value=s*One(k)));
        if row<>expected then Print("Ext mismatch ",degree," ",row,"\n"); return false; fi;
    od;
    return true;
end;
if not CheckTranslation(Rationals) or not CheckTranslation(GF(3)) then QUIT_GAP(1); fi;
Print("Checked Q and GF(3) through degree 18 with GAP ",GAPInfo.Version,
      " and QPA ",PackageInfo("qpa")[1].Version,".\n");
QUIT_GAP(0);
