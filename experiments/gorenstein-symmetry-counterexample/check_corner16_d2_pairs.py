"""No End conversion: exact self-Ext and the local symmetric d2 Cartan."""
from pathlib import Path
import json
import time
import argparse
import sympy as sp
import qpa


def build(case='U'):
    data=json.loads(Path('data/gorenstein-symmetry-counterexample/corner16_F5_modules.json').read_text())
    record=data['symmetric_corner']
    field=qpa.Field.prime(5)
    p=qpa.PathAlgebra(field,qpa.Quiver(record['vertices'],[tuple(x) for x in record['arrows']]))
    relations=[]
    for terms in record['relations']:
        relation=p.zero()
        for coefficient,word in terms:
            term=p.generator(word[0])
            for letter in word[1:]:term=term*p.generator(letter)
            relation=relation+term.scale_left(field.element(int(coefficient)))
        relations.append(relation)
    s=p.quotient(relations)
    if case=='E18':
        extension=json.loads(Path('data/gorenstein-symmetry-counterexample/corner16_F5_dense_extension.json').read_text())
        row=extension['selected_modules'][2]
    else:
        row=data['selected'][3 if case=='U' else 4]
    u=s.module_from_integer_matrices(row['dimension_vector'],
        [(a[2],[[int(v) for v in r] for r in matrix]) for a,matrix in zip(record['arrows'],row['arrow_matrices'],strict=True)])
    return s,u


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('case',choices=['U','V','E18'],nargs='?',default='U')
    parser.add_argument('--output-directory',type=Path,default=Path('data/gorenstein-symmetry-counterexample'))
    args=parser.parse_args()
    start=time.monotonic()
    args.output_directory.mkdir(parents=True,exist_ok=True)
    output=args.output_directory/f'corner16_d2_discriminator_{args.case}_F5.json'
    def emit(row):print(json.dumps({'elapsed_seconds':round(time.monotonic()-start,3),**row}),flush=True)
    s,u=build(args.case)
    ou=u.first_syzygy()
    l=ou.first_syzygy()
    ext1=int(u.ext1(u).dimension)
    ext2=int(ou.ext1(u).dimension)
    h=len(u.hom_basis_to(u) or [])
    sd=int(s.dimension());ud=u.dimension;ld=l.dimension
    k=(ld-ud)//sd
    assert ld-ud==k*sd
    delta=ext2-ext1
    hom_u_l=h+k*ud
    hom_l_u=hom_u_l+delta
    end_l=h+k*(ud+ld)
    predicted=sp.Matrix([[sd,ud,ld],[ud,h,hom_l_u],[ld,hom_u_l,end_l]])
    row={'field':'F5','module_label':args.case,'S_dimension':sd,'U_dimension':ud,'OmegaU_dimension':ou.dimension,
         'Omega2U_dimension':ld,'EndU_dimension':h,'Ext1UU':ext1,'Ext2UU':ext2,
         'k':k,'delta':delta,'predicted_Cartan_rows_targets':[[int(x) for x in r] for r in predicted.tolist()],
         'predicted_End_dimension':int(sum(predicted)),'determinant':int(predicted.det()),
         'local_discriminant':sd*h-ud*ud}
    emit({'stage':'structural_data',**row})
    if predicted.det():
        for name,mat in [('C_inverse_CT',predicted.inv()*predicted.T),('CT_inverse_C',predicted.T.inv()*predicted)]:
            row[name]=[[str(x) for x in r] for r in mat.tolist()]
            row[name+'_integral']=all(x.q==1 for x in mat)
    # Only three Hom spaces are needed to check the specialized Cartan formula.
    actual=[len(u.hom_basis_to(l) or []),len(l.hom_basis_to(u) or []),len(l.hom_basis_to(l) or [])]
    row['actual_Hom_U_L_Hom_L_U_End_L']=actual
    assert actual==[hom_u_l,hom_l_u,end_l],(actual,[hom_u_l,hom_l_u,end_l])
    row['elapsed_seconds']=time.monotonic()-start
    output.write_text(json.dumps(row,indent=2)+'\n')
    emit({'stage':'finished',**row})
