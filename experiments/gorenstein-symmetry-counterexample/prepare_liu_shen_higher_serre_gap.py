"""Serialize actual rational modules to a denominator-safe GAP/QPA prime test."""
import hashlib
import json
import argparse
import resource
import subprocess
from pathlib import Path

parser=argparse.ArgumentParser(description='Serialize denominator-safe F101 inputs; --run completes the three GAP/QPA pair tests')
parser.add_argument('--run',action='store_true')
parser.add_argument('--work-dir',type=Path,default=Path('.research-scratch/gorenstein-symmetry-counterexample/higher-serre-replay'))
args=parser.parse_args()
folder = args.work_dir
bundle_path = folder/'higher_serre_modules.json'
bundle = json.loads(bundle_path.read_text())
prime = 101
names = [f'a{i}' for i in range(1,5)]+[f'b{i}' for i in range(1,6)]
arrows = [[1,2,a] for a in names[:4]]+[[2,3,b] for b in names[4:]]
denominators = set()
lines = ['LoadPackage("qpa");;',f'k:=GF({prime});;',
         'Q:=Quiver(3,'+json.dumps(arrows)+');;','KQ:=PathAlgebra(k,Q);;']
relations = []
for terms in bundle['relations']:
    relations.append('+'.join(f'({c})*One(k)*KQ.a{i}*KQ.b{j}' for c,j,i in terms))
lines += ['A:=KQ/['+','.join(relations)+'];;',
          'if Dimension(A)<>25 then Error("algebra dimension"); fi;',
          'Print("START QPA ",PackageInfo("qpa")[1].Version," field101 dimension25\\n");']
for kind,prefix in [('positive','positiveSource'),('negative','negativeTarget')]:
    for name,record in bundle[kind].items():
        matrices = []
        for arrow,matrix in zip(names,record['matrices'],strict=True):
            reduced=[]
            for row in matrix:
                values=[]
                for num,den in row:
                    num,den=int(num),int(den)
                    denominators.add(den)
                    assert den % prime != 0
                    values.append(num*pow(den,-1,prime)%prime)
                reduced.append(values)
            matrices.append('['+json.dumps(arrow)+',List('+json.dumps(reduced)+',r->List(r,x->x*One(k)))'+']')
        lines.append(prefix+name+':=RightModuleOverPathAlgebra(A,'+json.dumps(record['dimension_vector'])+',['+','.join(matrices)+']);;')
        lines.append('if '+prefix+name+'=fail then Error("module input"); fi;')
for source,target,euler in [('G','G',3976),('F','E',1224),('E','E',5248)]:
    lines += [f'Print("PAIR {source},{target} starting\\n");',
              f'h:=Length(HomOverAlgebra(positiveSource{source},negativeTarget{target}));;',
              f'Print("HOM {source},{target} ",h,"\\n");',
              f'x:=Length(ExtOverAlgebra(positiveSource{source},negativeTarget{target})[2]);;',
              f'Print("EXT {source},{target} ",[h,x,{euler}-h+x],"\\n");',
              'if h<>0 or x<>0 then Error("purity fails"); fi;',
              'GASMAN("collect");;']
lines += ['Print("COMPLETE three pending pairs vanish in degrees0,1\\n");','QUIT;']
script_path=folder/'higher_serre_pending101.g'
script_path.write_text('\n'.join(lines)+'\n')
manifest={'prime':prime,'denominators':sorted(denominators),
          'module_bundle_sha256':hashlib.sha256(bundle_path.read_bytes()).hexdigest(),
          'script_sha256':hashlib.sha256(script_path.read_bytes()).hexdigest(),
          'pairs':['G,G','F,E','E,E'],'expected_Ext2':[3976,1224,5248]}
(folder/'higher_serre_specialization_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps(manifest))
if args.run:
    def memory_guard():
        resource.setrlimit(resource.RLIMIT_CORE,(0,0))
        resource.setrlimit(resource.RLIMIT_AS,(32*1024**3,32*1024**3))
    with (folder/'higher_serre_pending101.log').open('w') as log:
        process=subprocess.Popen(['gap','-q','-o','24g',str(script_path)],
            stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,preexec_fn=memory_guard)
        for line in process.stdout:
            log.write(line)
            log.flush()
            print(line,end='',flush=True)
        status=process.wait()
    completed=(folder/'higher_serre_pending101.log').read_text()
    if status or 'COMPLETE three pending pairs vanish in degrees0,1' not in completed:
        raise SystemExit('GAP/QPA did not complete every requested pair; inspect the preserved log')
