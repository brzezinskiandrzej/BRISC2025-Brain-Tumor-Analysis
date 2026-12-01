"""Explicit inference-only re-evaluation using evaluator definitions in the final notebook."""
import argparse,ast,copy,datetime,hashlib,json,pathlib,textwrap
from run_demo import load_runtime,ROOT
from download_assets import verify
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--task',choices=['all','classification','detection','segmentation'],default='all');ap.add_argument('--candidate',help='Nazwa konfiguracji w freeze.json');ap.add_argument('--subset',choices=['test','val'],default='test');ap.add_argument('--limit',type=int,default=4,help='Domyślnie po jednym obrazie z każdej klasy. 0 oznacza pełny podzbiór.');ap.add_argument('--device',choices=['cuda','cpu'],default='cuda');a=ap.parse_args()
 if a.limit not in [0] and a.limit<4: ap.error('--limit musi wynosić 0 lub co najmniej 4')
 verify('research');n=load_runtime(a.device,smoke=False)
 n.update(EVAL_TORCH_BATCH_CAP=4,EVAL_YOLO_BATCH_CAP=4)
 nb=json.loads((ROOT/'brisc2025_brain_tumor_FINAL_WSL_GPU2.ipynb').read_text())
 # Extract only imports, definitions and the two normalization constants. No research orchestration executes.
 for i in [108,109,116,117]:
  src=textwrap.dedent(''.join(nb['cells'][i]['source']).split('\n',1)[1])
  src=src.replace('device=0,',"device=(0 if DEVICE=='cuda' else 'cpu'),").replace('enabled=True',"enabled=(DEVICE=='cuda')")
  src=src.replace("Path('/content/brisc_stage5_yolo_'+V5.name.removeprefix('optimization_')+('_clahe' if clahe else '_raw'))", "OUTPUT_ROOT/'unused_training_export'")
  t=ast.parse(src);nodes=[]
  for node in t.body:
   if isinstance(node,(ast.Import,ast.ImportFrom,ast.FunctionDef,ast.ClassDef)): nodes.append(node)
   elif i==116 and isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name) and node.targets[0].id.startswith('IMAGENET_'):nodes.append(node)
  exec(compile(ast.Module(body=nodes,type_ignores=[]),f'notebook_definitions_{i}','exec'),n)
 pd=n['pd'];np=n['np'];df={};old_root=next(p for p in pathlib.Path(n['TABLE'].path.iloc[0]).parents if p.name=='classification_task').parent
 for task in n['FREEZE']['policy']:
  d=pd.read_csv(ROOT/f'assets/prepared/{task}.csv')
  for col in ['path','mask_path','seg_image_path']:
   d[col]=d[col].map(lambda p:str(n['ROOT']/pathlib.Path(p).relative_to(old_root)) if pd.notna(p) else p)
  for col in ['boxes','component_areas']:d[col]=d[col].map(json.loads)
  d=d[d.subset.eq(a.subset)].copy()
  if a.limit:
   first=d.groupby('label',sort=False).head(1);d=pd.concat([first,d.drop(first.index)]).head(a.limit)
  df[task]=d.reset_index(drop=True)
 out=ROOT/'outputs'/('reevaluation_'+datetime.datetime.now().strftime('%Y%m%d_%H%M%S_%f'));out.mkdir()
 policy=copy.deepcopy(n['FREEZE']['policy'])
 for models in policy.values():
  for p in models.values():
   p['weight']=n['relocate_weight'](p['weight']);assert n['sha256_file'](pathlib.Path(p['weight']))==p['sha256']
 n.update(POLICY=policy,DF=df,TEST=df,V5=n['RUN_ROOT']/'optimization_a43ff90a8d76e776',V6=out,TEST_HASH=n['FREEZE']['test_file_hash'],test_tables=n['FREEZE']['test_table_hash'],EVAL_TORCH_BATCH_CAP=4,EVAL_YOLO_BATCH_CAP=4)
 evaluators={'classification':n['cls6'],'segmentation':n['seg6'],'detection':n['det6']}
 def clean(v):
  if isinstance(v,dict): return {str(k):clean(x) for k,x in v.items()}
  if isinstance(v,(list,tuple)): return [clean(x) for x in v]
  if isinstance(v,np.generic): return clean(v.item())
  if isinstance(v,float) and not np.isfinite(v):return None
  return v
 for task,models in policy.items():
  if a.task not in ['all',task]: continue
  if a.candidate and a.candidate not in models: raise ValueError(f'Nieznany kandydat {task}/{a.candidate}')
  for key,p in models.items():
   if a.candidate and key!=a.candidate:continue
   folder=out/task/key;folder.mkdir(parents=True)
   print('Inferencja:',task,key,'n=',len(df[task]),flush=True)
   table,metrics=evaluators[task](p,folder);table.to_csv(folder/'per_image.csv',index=False)
   (folder/'metrics.json').write_text(json.dumps(clean(metrics),ensure_ascii=False,indent=2,allow_nan=False)+'\n')
 (out/'run.json').write_text(json.dumps({'freeze_id':n['FREEZE_ID'],'training_performed':False,'subset':a.subset,'limit':a.limit,'device':a.device,'full_evaluation':a.limit==0,'original_reports_modified':False},indent=2)+'\n')
 print('Nowe wyniki:',out)
if __name__=='__main__':main()
