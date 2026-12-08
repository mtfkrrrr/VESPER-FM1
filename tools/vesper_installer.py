# SPDX-License-Identifier: GPL-3.0-only
# Derived from AMB-1's tools/make_pages.py; retains original updater.
import json, shutil, sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'web'))
from make_site import product_of, strip_module
pkg=root/'build/amb-0.2-vesper.fwsc'
raw=pkg.read_bytes(); product=product_of(raw)
if product!='FM-1_7000200' or b'FELUCCA-LOADER-1' not in raw: raise SystemExit('Unexpected firmware package')
out=root/'build/vesper-site'; out.mkdir(parents=True,exist_ok=True)
shutil.copyfile(pkg,out/'vesper.fwsc')
page=(root/'web/amb_installer.html').read_text(); lib='\n'.join(strip_module((root/'web'/f).read_text()) for f in ('fm1pkg.js','fm1ota.js'))
page=page.replace('/*LIB*/',lib).replace('/*META*/',json.dumps(dict(version='0.2',product=product,pkg='vesper.fwsc'))).replace('AMB-1','VESPER')
(out/'index.html').write_text(page)
print('Installer generated in',out)
