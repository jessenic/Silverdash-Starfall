"""Makes the release's assets in dist/ from the Release build (dotnet build -c Release src):

    python tools/pack.py

starfall-<version>.zip (plugin.json, plugin.dll and Assets/, as Silverdash installs them in Plugins/starfall),
silverdash-app.json (the store's manifest) and icon.png. The version is plugin.json's."""
import json
import os
import shutil
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAYOUT = os.path.join(ROOT, 'src', 'bin', 'Release', 'Plugins', 'starfall')
DIST = os.path.join(ROOT, 'dist')

plugin = json.load(open(os.path.join(LAYOUT, 'plugin.json'), encoding='utf-8'))
version = plugin['version']
shutil.rmtree(DIST, ignore_errors=True)
os.makedirs(DIST)
package = 'starfall-%s.zip' % version
with zipfile.ZipFile(os.path.join(DIST, package), 'w', zipfile.ZIP_DEFLATED) as z:
    for folder, _, names in os.walk(LAYOUT):
        for name in sorted(names):
            path = os.path.join(folder, name)
            z.write(path, os.path.relpath(path, LAYOUT).replace(os.sep, '/'))
shutil.copy(os.path.join(ROOT, 'src', 'Assets', 'icon.png'), os.path.join(DIST, 'icon.png'))
manifest = {
    'schema': 1,
    'name': 'Starfall',
    'version': version,
    'category': 'games',
    'format': 'plugin',
    'package': package,
    'summary': 'Catch the falling stars and dodge the rocks.',
    'description': 'A small arcade game that plays inside Silverdash360. Move with the left stick or the d-pad, '
                   'catch the stars and keep away from the rocks. Its page can have the game play itself.',
    'icon': 'icon.png',
    'minSilverdash': '1.0',
    'license': 'PolyForm-Noncommercial-1.0.0',
    'homepage': 'https://github.com/jessenic/Silverdash-Starfall',
}
with open(os.path.join(DIST, 'silverdash-app.json'), 'w', encoding='utf-8', newline='\n') as f:
    json.dump(manifest, f, indent=2)
    f.write('\n')
print('\n'.join(sorted(os.listdir(DIST))))
