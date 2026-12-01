"""Technical launcher/test harness: executes the main notebook, no duplicated model code."""
import argparse,os,json,pathlib,time,urllib.request,zipfile,copy
ROOT=pathlib.Path(__file__).resolve().parents[1]
def load_runtime(device='cuda',smoke=True):
 os.environ.update(BRISC_PROJECT_ROOT=str(ROOT),BRISC_DEVICE=device,BRISC_LAUNCH_UI='0',BRISC_SMOKE='1' if smoke else '0')
 nb=json.loads((ROOT/'brisc2025_brain_tumor_FINAL_WSL_GPU2.ipynb').read_text());ns={'__name__':'brisc_notebook'}
 for i,c in enumerate(nb['cells']):
  if c['cell_type']=='code' and 'brisc-runtime' in c['metadata'].get('tags',[]): exec(compile(''.join(c['source']),f'notebook_cell_{i}','exec'),ns)
 return ns
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--device',choices=['cuda','cpu'],default=None);ap.add_argument('--test',action='store_true');ap.add_argument('--xai',action='store_true');ap.add_argument('--no-smoke',action='store_true',help='Tylko ręczna demonstracja; brak kontroli zgodności z VI');a=ap.parse_args()
 import torch
 n=load_runtime(a.device or ('cuda' if torch.cuda.is_available() else 'cpu'),not a.no_smoke)
 if not a.no_smoke and n['SMOKE_STATUS']!='PASS': raise RuntimeError('Smoke test wykazał różnice. Zobacz outputs/demo_6122b562cf98b9f4/smoke_test.csv; nie zmieniaj progów.')
 report={'device':n['DEVICE'],'smoke':n['SMOKE_STATUS'],'xai':{}}
 if 'SMOKE' in n:
  n['SMOKE'].to_csv(ROOT/'outputs'/f'smoke_{n["DEVICE"]}.csv',index=False)
  report['smoke_rows']=n['SMOKE'].to_dict(orient='records')
 if a.xai:
  raw=n['example_image8'](n['CASES'].image_id.iloc[0]);r=n['primary_predictions8'](raw)
  import numpy as np
  for method in ['Grad-CAM','Grad-CAM++','SHAP (grupowe)','LIME (grupowe)']:
   maps,notes=n['explanations8'](raw,r,method,False)
   assert all(v.shape==(256,256) and np.isfinite(v).all() for v in maps.values());report['xai'][method]='PASS'
  maps,notes=n['explanations8'](raw,r,'Brak',True)
  assert 'U-Net++ Occlusion' in maps and 'U-Net++ Grad-CAM' in maps
  assert not len(r['boxes']) or 'YOLO Occlusion' in maps
  assert all(np.isfinite(v).all() for v in maps.values());report['xai'].update({k:'PASS' for k in maps})
  r.update(maps=maps,notes=notes,seconds=0.)
  export=n['export8'](n['result_metadata8'](raw,r),r)
  with zipfile.ZipFile(export) as z: assert z.testzip() is None and {'result.json','mask_256.png','xai_maps.npz'}<=set(z.namelist())
  report['export']='PASS'
 demo=n['make_ui8']();_,url,_=demo.launch(server_name='127.0.0.1',share=False,inline=False,inbrowser=False,prevent_thread_lock=True,allowed_paths=[str(n['EXPORT_DIR'])],blocked_paths=[str(n['RUN_ROOT']),str(n['ROOT']),str(n['PREPARED'])],max_file_size=25*1024**2)
 try:
  assert urllib.request.urlopen(url,timeout=30).status==200;report['gradio_http']='PASS'
  if a.test:
   target=ROOT/'outputs'/f'verification_{n["DEVICE"]}.json';target.write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
  else:
   print('Demonstrator:',url,'| Zatrzymaj Ctrl+C')
   while True: time.sleep(1)
 except KeyboardInterrupt: pass
 finally: demo.close()
if __name__=='__main__': main()
