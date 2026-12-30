"""Generate/replay a faithful-brick certificate with total tau defect two.

The fixed canonical57-module certificate supplies representation finiteness
and split-residue scalar extension. It is hash-linked, not knitted again.
This standalone script imports only QPA and Python's standard library.
"""
import argparse
import hashlib
import importlib.metadata
import json
from pathlib import Path
import time
import qpa

FINITE_CERTIFICATE='data/brick-conjectures/loop-branch-faithful-brick.certificate.json'
FINITE_SHA256='2515bfc7ae6ca7bf89aa8b719337ede3d1f9d0de3662ec4f40608ddf8e76cc71'
INPUT={'vertices':['0','1','2','3'],
       'arrows':[['0','0','x'],['1','0','u'],['2','0','v'],['1','3','w']],
       'relations':[['x','x'],['v','x']],
       'module':{'dimension_vector':[3,2,1,1],
                 'arrow_matrices':[[[0,1,1],[0,0,0],[0,0,0]],[[0,1,0],[1,0,0]],[[0,0,1]],[[1],[0]]]}}

def compute(finite_path):
    raw=finite_path.read_bytes();assert hashlib.sha256(raw).hexdigest()==FINITE_SHA256, 'Finite-type certificate hash mismatch'
    finite=json.loads(raw);assert finite['field']=='F5' and len(finite['modules'])==57
    assert all(m['endomorphism_dimension']-m['radical_endomorphism_dimension']==1 for m in finite['modules'])
    assert all(finite['input'][key]==INPUT[key] for key in ['vertices','arrows','relations'])
    p=qpa.PathAlgebra(qpa.Field.prime(5),qpa.Quiver(INPUT['vertices'],[tuple(a) for a in INPUT['arrows']]))
    x=p.generator('x');v=p.generator('v');A=p.quotient([x*x,v*x])
    def module(row):
        return A.module_from_integer_matrices(row['dimension_vector'],[(a[2],m) for a,m in zip(INPUT['arrows'],row['arrow_matrices'])])
    M=module(INPUT['module']);assert M.isomorphic_to(module(finite['modules'][20]))
    simples=A.simple_modules();d=list(M.dimension_vector)
    t=list(M.top().dimension_vector);s=list(M.socle().dimension_vector)
    e=[M.ext1(S).dimension for S in simples];f=[S.ext1(M).dimension for S in simples]
    a=len(M.hom_basis_to(M.d_tr()) or []);b=len(M.tr_d().hom_basis_to(M) or [])
    U=sum(dd*(ss-ee) for dd,ss,ee in zip(d,s,e));V=sum(dd*(tt-ff) for dd,tt,ff in zip(d,t,f))
    expected={'algebra_dimension':int(A.dimension()),'dimension':M.dimension,'d':d,
              'endomorphism_dimension':len(M.hom_basis_to(M)),'annihilator_dimension':len(M.annihilator()),
              'self_ext1':M.ext1(M).dimension,'s':s,'t':t,'e':e,'f':f,
              'a':a,'b':b,'tau_defect_sum':a+b,'U':U,'V':V,
              'socle_margins':[ss-ee for ss,ee in zip(s,e)],'top_margins':[tt-ff for tt,ff in zip(t,f)],
              'isomorphic_to_finite_certificate_module_20':True}
    assert (expected['algebra_dimension'],expected['endomorphism_dimension'],expected['annihilator_dimension'],expected['self_ext1'])==(9,1,0,0)
    assert (a,b,U,V)==(0,2,3,-3)
    assert expected['socle_margins']==[1,0,0,0] and expected['top_margins']==[-1,0,0,0]
    assert U+V==2-a-b
    return expected

def main():
    pa=argparse.ArgumentParser(description=__doc__)
    mode=pa.add_mutually_exclusive_group(required=True)
    mode.add_argument('--generate',type=Path,help='write the fixed minimal witness certificate')
    mode.add_argument('--verify',type=Path,help='replay the fixed minimal witness certificate')
    pa.add_argument('--finite-type-certificate',type=Path,default=Path(FINITE_CERTIFICATE))
    pa.add_argument('--output',type=Path,help='write a replay report')
    args=pa.parse_args();start=time.monotonic()
    expected=compute(args.finite_type_certificate)
    certificate={'schema':'faithful-tau-defect-two-v1','field':'F5','module_side':'right','path_product':'traversal order; row action',
                 'input':INPUT,
                 'finite_type_proof_input':{'path':FINITE_CERTIFICATE,'sha256':FINITE_SHA256,'module_index':20,
                     'scope':'Previously verified complete57-module AR closure with split End residues, hence finite type over F5bar'},
                 'expected':expected}
    if args.generate:
        args.generate.write_text(json.dumps(certificate,indent=2)+'\n');path=args.generate
    else:
        path=args.verify;assert json.loads(path.read_text())==certificate, 'Witness certificate does not match the exact QPA checks'
    report={'verified':True,'certificate':str(path),'certificate_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
            'verifier_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'engine':'qpa-rust',
            'engine_version':importlib.metadata.version('qpa-rust'),'finite_type_certificate':str(args.finite_type_certificate),
            'finite_type_certificate_sha256':FINITE_SHA256,'finite_type_census_rerun':False,
            'scope':'Exact F5 module calculation; the linked split census and base change give the finite-type example over F5bar',
            'checks':expected,'seconds':time.monotonic()-start}
    if args.output:args.output.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))

if __name__=='__main__':main()
