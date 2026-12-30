"""Finite-poset Boolean search and solver-free certificate checking.

Nodes have integer set masks and supplied ranks; ordering is set inclusion.
The caller certifies that these describe the intended graded poset.
"""

def complete_rank_four_boolean(wide, skeleton):
 """Extend a fixed full Boolean block, or return None if it cannot extend.

 None does not refute a decomposition with a different full block.
 """
 import z3
 left=[i for i,x in enumerate(wide) if x['rank']==1 and i not in skeleton];right=[i for i,x in enumerate(wide) if x['rank']==3 and i not in skeleton];middle=[i for i,x in enumerate(wide) if x['rank']==2 and i not in skeleton]
 assert len(left)==len(right)
 le=lambda i,j:wide[i]['mask']&wide[j]['mask']==wide[i]['mask']
 sol=z3.Solver();edges={};inc_left={i:[] for i in left};inc_right={i:[] for i in right};inc_mid={i:[] for i in middle};choices={}
 for i in left:
  for j in right:
   interval=[m for m in middle if le(i,m) and le(m,j)]
   if len(interval)<2:continue
   e=z3.Bool(f'e{i}_{j}');edges[i,j]=e;inc_left[i].append(e);inc_right[j].append(e)
   local=[]
   for m in interval:
    q=z3.Bool(f'q{i}_{j}_{m}');choices[i,j,m]=q;local.append(q);inc_mid[m].append(q)
   sol.add(z3.Sum([z3.If(q,1,0) for q in local])==2*z3.If(e,1,0))
 for ls in list(inc_left.values())+list(inc_right.values()):
  if not ls:return None
  sol.add(z3.PbEq([(q,1) for q in ls],1))
 for ls in inc_mid.values():
  if ls:sol.add(z3.PbLe([(q,1) for q in ls],1))
 if sol.check()!=z3.sat:return None
 model=sol.model();blocks=[list(skeleton)];used=set(skeleton)
 for (i,j),e in edges.items():
  if z3.is_true(model.eval(e)):
   ms=[m for m in middle if (i,j,m) in choices and z3.is_true(model.eval(choices[i,j,m]))];assert len(ms)==2
   block=[i,*ms,j];blocks.append(block);used.update(block)
 blocks.extend([[m] for m in middle if m not in used]);assert sorted(sum(blocks,[]))==list(range(len(wide)))
 return blocks


def check_decomposition(wide, blocks, rank):
    assert sorted(i for block in blocks for i in block) == list(range(len(wide)))
    le = lambda i, j: wide[i]["mask"] & wide[j]["mask"] == wide[i]["mask"]
    # This also proves that comparable nodes with consecutive ranks are covers.
    assert all(wide[i]["rank"] < wide[j]["rank"]
               for i in range(len(wide)) for j in range(len(wide))
               if i != j and le(i, j))
    for block in blocks:
        size = len(block)
        assert size and size & (size - 1) == 0
        dimension = size.bit_length() - 1
        assert dimension <= rank and (rank - dimension) % 2 == 0
        offset = (rank - dimension) // 2
        for mask, node in enumerate(block):
            assert wide[node]["rank"] == offset + mask.bit_count()
            for bit in range(dimension):
                if not mask & (1 << bit):
                    assert le(node, block[mask | (1 << bit)])
