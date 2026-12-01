"""Build standalone Release packages from verified manifests; no MRI is added."""
import pathlib,json,hashlib,tarfile,gzip,sys
from download_assets import ROOT,verify,sha
def main():
 output=ROOT/'release_assets';output.mkdir(exist_ok=True)
 release={'tag':'v1.0.0','repository':'brzezinskiandrzej/BRISC2025-Brain-Tumor-Analysis','packages':{}}
 for package in ['demo','research']:
  verify(package);manifest_path=ROOT/f'manifests/{package}.json';manifest=json.loads(manifest_path.read_text());seen={}
  for r in manifest['files']:
   token=(r['sha256'],r['size'])
   if token in seen:r['alias_of']=seen[token]
   else:seen[token]=r['path'];r.pop('alias_of',None)
  manifest_path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
  files=[r for r in manifest['files'] if 'alias_of' not in r];groups=[[]];size=0
  # Raw payload <=1.4 GB keeps every compressed tar safely below GitHub's 2 GiB limit.
  for r in files:
   if size+r['size']>1_400_000_000 and groups[-1]:groups.append([]);size=0
   groups[-1].append(r);size+=r['size']
  assets=[]
  for i,group in enumerate(groups,1):
   name=f'brisc2025-{package}-v1.0.0'+(f'-part{i:02d}' if len(groups)>1 else '')+'.tar.gz';p=output/name
   with p.open('wb') as f,gzip.GzipFile(filename='',fileobj=f,mode='wb',mtime=0,compresslevel=1) as gz,tarfile.open(fileobj=gz,mode='w|') as z:
    for r in group:
     source=ROOT/r['path'];info=z.gettarinfo(str(source),arcname=r['path']);info.uid=info.gid=0;info.uname=info.gname='';info.mtime=0;info.mode=0o644
     with source.open('rb') as f:z.addfile(info,f)
   assert p.stat().st_size<2*1024**3
   assets.append({'name':name,'size':p.stat().st_size,'sha256':sha(p)});print(name,p.stat().st_size,flush=True)
  release['packages'][package]=assets
 (ROOT/'manifests/releases.json').write_text(json.dumps(release,indent=2)+'\n')
 (output/'SHA256SUMS').write_text(''.join(f'{r["sha256"]}  {r["name"]}\n' for assets in release['packages'].values() for r in assets))
if __name__=='__main__':main()
