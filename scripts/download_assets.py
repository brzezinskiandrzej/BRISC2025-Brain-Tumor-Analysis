"""Download authenticated GitHub Release assets and verify before extraction."""
import argparse,hashlib,json,pathlib,subprocess,tarfile,shutil,tempfile
ROOT=pathlib.Path(__file__).resolve().parents[1]
def sha(path):
 h=hashlib.sha256()
 with path.open('rb') as f:
  for chunk in iter(lambda:f.read(8<<20),b''): h.update(chunk)
 return h.hexdigest()
def verify(package):
 manifest=json.loads((ROOT/f'manifests/{package}.json').read_text())
 for r in manifest['files']:
  p=ROOT/r['path']
  if not p.is_file() or p.stat().st_size!=r['size'] or sha(p)!=r['sha256']:
   raise RuntimeError(f'Brak lub uszkodzenie: {r["path"]}. Wykonaj bash download_assets.sh {package}.')
 print(f'Integralność {package}: OK ({len(manifest["files"])} plików)')
def main():
 ap=argparse.ArgumentParser();ap.add_argument('package',choices=['demo','research']);ap.add_argument('--verify-only',action='store_true');ap.add_argument('--from-dir',type=pathlib.Path);args=ap.parse_args()
 if args.verify_only: verify(args.package);return
 releases=json.loads((ROOT/'manifests/releases.json').read_text())
 cache=args.from_dir or ROOT/'.downloads';cache.mkdir(parents=True,exist_ok=True)
 assets=releases['packages'][args.package]
 if not args.from_dir:
  if not shutil.which('gh'): raise RuntimeError('Zainstaluj GitHub CLI: https://cli.github.com/, następnie gh auth login.')
  subprocess.run(['gh','auth','status'],check=True)
  for r in assets:
   subprocess.run(['gh','release','download',releases['tag'],'--repo',releases['repository'],'--pattern',r['name'],'--dir',str(cache),'--clobber'],check=True)
 # Trust checksums committed with source, never checksums from the same untrusted download alone.
 allowed={r['path']:r for r in json.loads((ROOT/f'manifests/{args.package}.json').read_text())['files']}
 seen=set()
 for r in assets:
  archive=cache/r['name']
  if archive.stat().st_size!=r['size'] or sha(archive)!=r['sha256']: raise RuntimeError('Błędna suma archiwum: '+r['name'])
  with tarfile.open(archive,'r:gz') as z:
   for m in z.getmembers():
    if not m.isfile() or m.name not in allowed or m.name in seen or m.size!=allowed[m.name]['size']: raise RuntimeError('Nieoczekiwany wpis archiwum')
    dest=ROOT/m.name
    if not dest.resolve().is_relative_to(ROOT.resolve()) or any(p.is_symlink() for p in [dest,*dest.parents]): raise RuntimeError('Niedozwolony cel rozpakowania')
    dest.parent.mkdir(parents=True,exist_ok=True)
    with z.extractfile(m) as source, tempfile.NamedTemporaryFile(dir=dest.parent,delete=False) as target:
     shutil.copyfileobj(source,target); tmp=pathlib.Path(target.name)
    if sha(tmp)!=allowed[m.name]['sha256']: tmp.unlink();raise RuntimeError('Błędna suma pliku')
    tmp.replace(dest);seen.add(m.name)
 expected_payload={k for k,v in allowed.items() if 'alias_of' not in v}
 if seen!=expected_payload: raise RuntimeError('Niepełny pakiet')
 for name,r in allowed.items():
  if 'alias_of' not in r:continue
  canonical=r['alias_of']
  if canonical not in seen or allowed[canonical]['sha256']!=r['sha256'] or allowed[canonical]['size']!=r['size']:raise RuntimeError('Błędny alias artefaktu')
  dest=ROOT/name
  if not dest.resolve().is_relative_to(ROOT.resolve()) or any(p.is_symlink() for p in [dest,*dest.parents]): raise RuntimeError('Niedozwolony cel aliasu')
  dest.parent.mkdir(parents=True,exist_ok=True)
  with tempfile.NamedTemporaryFile(dir=dest.parent,delete=False) as target:tmp=pathlib.Path(target.name)
  shutil.copyfile(ROOT/canonical,tmp);tmp.replace(dest)
 verify(args.package)
if __name__=='__main__': main()
