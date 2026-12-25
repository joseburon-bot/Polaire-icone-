import re
import shutil
from pathlib import Path

root = Path('.')

mf = root / 'android/app/src/main/AndroidManifest.xml'
if mf.exists():
    t = mf.read_text()
    if 'com.azzura.polaire.MainActivity' not in t:
        t = t.replace('com.getcapacitor.BridgeActivity', 'com.azzura.polaire.MainActivity')
        mf.write_text(t)

gf = root / 'android/app/build.gradle'
if gf.exists():
    g = gf.read_text()
    block = """
    signingConfigs {
        debug {
            storeFile file('../../skipper.keystore')
            storePassword 'skipper123'
            keyAlias 'skipper'
            keyPassword 'skipper123'
            storeType 'pkcs12'
        }
    }
"""
    if 'signingConfigs' not in g:
        g = re.sub(r'(\nandroid\s*\{)', lambda m: m.group(1) + block, g, count=1)
        gf.write_text(g)

res_dir = root / 'android/app/src/main/res'
for density in ('mdpi', 'hdpi', 'xhdpi', 'xxhdpi', 'xxxhdpi'):
    d = res_dir / f'mipmap-{density}'
    if d.exists():
        for name in ('ic_launcher.png', 'ic_launcher_round.png'):
            src = root / name
            if src.exists():
                shutil.copy(src, d / name)

# Evite le conflit Duplicate resources avec les icones adaptatives XML
for xml_name in ('ic_launcher.xml', 'ic_launcher_round.xml'):
    for anydpi in res_dir.glob('mipmap-anydpi*'):
        xml_path = anydpi / xml_name
        if xml_path.exists():
            xml_path.unlink()

print('patch ok')
