"""Recover prepared data from the preserved split; never run EDA or training."""
import argparse,csv,json,pathlib,hashlib,shutil
ROOT=pathlib.Path(__file__).resolve().parents[1]
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(4<<20),b''): h.update(b)
 return h.hexdigest()
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--source',type=pathlib.Path,help='Istniejący katalog zawierający manifest.csv i classification_task');ap.add_argument('--copy',action='store_true',help='Skopiuj dataset do data/brisc2025, bez zmieniania źródła');a=ap.parse_args()
 cfg=json.loads((ROOT/'config/dataset.json').read_text())
 if a.source: data=a.source.resolve()
 else:
  import kagglehub
  source=pathlib.Path(kagglehub.dataset_download(cfg['handle']))
  candidates=[p.parent for p in source.rglob('classification_task') if (p.parent/'manifest.csv').is_file()]
  if len(candidates)!=1: raise RuntimeError('Nie znaleziono jednoznacznego katalogu wersji 6.')
  data=candidates[0]
 if sha(data/'manifest.csv')!=cfg['manifest_sha256']: raise RuntimeError('Niezgodny manifest. Wymagana dokładnie wersja 6.')
 # Verify all 15,586 files. No EXIF values or credentials are read or printed.
 checked=0
 with (data/'manifest.csv').open() as f:
  for row in csv.DictReader(f):
   rel=row['relative_path'].replace('\\','/').lstrip('./')
   for part in ['classification_task/','segmentation_task/']:
    if part in rel: rel=part+rel.split(part,1)[1];break
   p=(data/rel).resolve()
   if not p.is_relative_to(data.resolve()) or sha(p)!=row['sha256'].strip().lower(): raise RuntimeError('Błędny plik datasetu: '+rel)
   checked+=1
 if a.copy:
  target=ROOT/'data/brisc2025'
  if target.exists(): raise RuntimeError('Katalog data/brisc2025 już istnieje; nie zostanie nadpisany.')
  shutil.copytree(data,target);data=target
 import pandas as pd
 table=pd.read_csv(ROOT/'assets/prepared/classification.csv')
 actual=hashlib.sha256(table[['image_id','subset']].sort_values('image_id').to_csv(index=False).encode()).hexdigest()
 if actual!=cfg['split_fingerprint']: raise RuntimeError('Niezgodny zachowany podział danych.')
 local=ROOT/'config/local.json';local.write_text(json.dumps({'dataset_root':str(data.resolve())},indent=2)+'\n')
 print(f'Dataset v6: {checked} plików OK; zachowany podział OK. Konfiguracja: config/local.json. Bez treningu.')
if __name__=='__main__': main()
