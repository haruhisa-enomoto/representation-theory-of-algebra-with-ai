#!/usr/bin/env python3
"""Fixed QPA input certificate for the Ext-index coefficient-extension example."""
import argparse
import importlib.metadata
import json
from pathlib import Path
import qpa

def require(condition, message):
    if not condition:
        raise AssertionError(message)

def calculate():
    names=[f'u{i}' for i in range(1,6)]
    P=qpa.PathAlgebra(qpa.Field.rational(),qpa.Quiver.indexed(1,[(1,1,s) for s in names]))
    u=[P.generator(s) for s in names]
    a,b,c,d,e=u
    rel=[a*c+a*c+b*c,a*d+b*d,c*c+a*e+a*e-b*e,d*d+a*e-b*e,
         a*a,b*b,c*d,c*e,d*e,e*e]
    rel += [u[i]*u[j]-u[j]*u[i] for i in range(5) for j in range(i+1,5)]
    A=P.quotient(rel)
    require(A.dimension()=='12','Incorrect dimension of the rational input')
    proj=A.indecomposable_projectives()
    require(len(proj)==1,'Input is not a one-simple algebra')
    regular=proj[0]
    layers=regular.radical_series()
    require(layers==[[1],[5],[5],[1]],'Incorrect radical layers')
    require(regular.socle().dimension==1,'Input is not local Frobenius')
    # A is commutative, so its right-action matrices also express left
    # multiplication. These block matrices are the row-vector expression
    # of the paper's column matrix [[u1,u3],[u4,u2]].
    m1,m2,m3,m4,m5=regular.arrow_matrices
    blocks=[m1[i]+m4[i] for i in range(12)] + [m3[i]+m2[i] for i in range(12)]
    free=qpa.MatrixModule.direct_sum([regular,regular])
    M=free.homomorphism_to(free,[blocks]).image_module()
    require(M.dimension==12,'Incorrect dimension of image module M')
    # T_4=A/(u1-u2,u1-16u3,u1-u4,u5), expressed in basis (1,u3).
    J=lambda coefficient:[[0,coefficient],[0,0]]
    T=A.module_from_integer_matrices([2],list(zip(names,[J(16),J(16),J(1),J(16),J(0)])))
    ext=[]
    X=M
    for degree in range(1,7):
        ext.append(X.ext1(T).dimension)
        if degree<6:
            X=X.first_syzygy()
    require(ext==[0,0,1,1,0,0],'Incorrect fixed Ext degrees for q=4')
    return {
        'schema':1,
        'engine':{'name':'qpa-rust','version':importlib.metadata.version('qpa-rust')},
        'field':'Q','module_side':'right; input algebra commutative',
        'vertices':1,'loop_names':names,'alpha':2,
        'commutative_relations':['2u1u3+u2u3','u1u4+u2u4','u3^2+2u1u5-u2u5','u4^2+u1u5-u2u5',
          'u1^2','u2^2','u3u4','u3u5','u4u5','u5^2'],
        'all_pairwise_commutators_added':True,
        'dimension':12,'radical_layers':layers,'socle_dimension':1,
        'M_dimension':M.dimension,'T_parameter_q':4,
        'T_arrow_matrices':[[[str(z) for z in row] for row in matrix] for matrix in T.arrow_matrices],
        'Ext_degrees':list(range(1,7)),'Ext_dimensions':ext,
        'scope':'fixed rational algebra and Ext degrees 1 through 6 at q=4 only; infinite ranges and noetherian extension are symbolic'
    }

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',type=Path)
    parser.add_argument('certificate',type=Path,nargs='?')
    args=parser.parse_args()
    require(bool(args.write)!=bool(args.certificate),'Use --write PATH or CERTIFICATE')
    actual=calculate()
    if args.write:
        args.write.write_text(json.dumps(actual,indent=2)+'\n')
        print(json.dumps({'status':'GENERATED','certificate':str(args.write),'Ext_dimensions':actual['Ext_dimensions']}))
    else:
        require(actual==json.loads(args.certificate.read_text()),'Certificate mismatch')
        print(json.dumps({'status':'PASS','field':'Q','dimension':12,'Ext_dimensions':actual['Ext_dimensions'],'engine':actual['engine']}))

if __name__=='__main__':
    main()
