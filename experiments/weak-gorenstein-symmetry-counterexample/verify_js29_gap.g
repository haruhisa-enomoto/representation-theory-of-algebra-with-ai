# Original GAP/QPA compatibility check over Q for the JS29 certificate.
# Run: gap -q -T experiments/weak-gorenstein-symmetry-counterexample/verify_js29_gap.g
if LoadPackage("qpa") = fail then QUIT_GAP(1); fi;
q := Quiver(2,Concatenation(List(["t","u","v","x","y","z"],n->[2,2,n]),[[2,1,"a"],[2,1,"b"]]));;
p := PathAlgebra(Rationals,q);;
t:=p.t;;u:=p.u;;v:=p.v;;x:=p.x;;y:=p.y;;z:=p.z;;a:=p.a;;b:=p.b;;
gs:=[t,u,v,x,y,z];;
rels:=[];;
for i in [1..6] do
 for j in [i+1..6] do
  Add(rels,gs[i]*gs[j]-gs[j]*gs[i]);
 od;
od;
Append(rels,[z*z,u*z-t*x-2*u*v,u*u,y*z+v*y,u*y,y*y-t*x-u*v,
 x*z+2*v*x,u*x,x*y,x*x-t*x-t*v,t*z+t*y+2*v*x,t*u,t*y-v*x+t*v,
 t*t+3*u*v-v*y,v*v,v*a+y*b,2*x*a+z*b]);;
A:=p/rels;;
if Dimension(A) <> 29 then QUIT_GAP(1); fi;
Print("GAP=",GAPInfo.Version," QPA=",PackageInfo("qpa")[1].Version," field=Q\n");
Print("dimension=",Dimension(A),"\n");
wgZero:=[[0,0],[0,0]];;wgEps:=[[0,1],[0,0]];;
acts:=List(["t","u"],n->[n,wgZero]);;
Append(acts,List(["v","x","y","z"],n->[n,wgEps]));;
Append(acts,[["a",[[1,0],[0,0]]],["b",[[0,1],[0,0]]]]);;
wgWitness:=RightModuleOverPathAlgebra(A,[2,2],acts);;
ev:=FromIdentityToDoubleStarHomomorphism(wgWitness);;
if DimensionVector(Kernel(ev)) <> [1,0] or DimensionVector(Range(ev)) <> [3,2] then QUIT_GAP(1); fi;
Print("evaluation kernel=",DimensionVector(Kernel(ev))," double dual=",DimensionVector(Range(ev)),"\n");
ps:=IndecProjectiveModules(A);;
c:=ProjectiveCover(wgWitness);;o:=Kernel(c);;
wgExt:=List(ps,P->Length(HomOverAlgebra(o,P))-Length(HomOverAlgebra(Source(c),P))+Length(HomOverAlgebra(wgWitness,P)));;
if wgExt <> [0,0] then QUIT_GAP(1); fi;
Print("Ext1=",wgExt,"\nverified=true; scope=listed finite facts\n");
QUIT_GAP(0);
