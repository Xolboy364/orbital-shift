import os, re
app_id = os.environ.get('ADMOB_APP_ID') or 'ca-app-pub-3940256099942544~3347511713'
code = os.environ.get('VERSION_CODE', '1')
name = os.environ.get('VERSION_NAME', '1.0.' + code)

mp = 'android/app/src/main/AndroidManifest.xml'
m = open(mp).read()
if 'gms.ads.APPLICATION_ID' not in m:
    m = m.replace('</application>', '    <meta-data android:name="com.google.android.gms.ads.APPLICATION_ID" android:value="%s"/>\n    </application>' % app_id)
    open(mp, 'w').write(m)

vp = 'android/variables.gradle'
v = open(vp).read()
v = re.sub(r'((?:compileSdkVersion|targetSdkVersion)\s*=\s*)(\d+)', lambda x: x.group(1) + str(max(int(x.group(2)), 36)), v)
open(vp, 'w').write(v)

gp = 'android/app/build.gradle'
g = open(gp).read()
g, n1 = re.subn(r'versionCode\s*=?\s*\d+', 'versionCode = ' + code, g, 1)
g, n2 = re.subn(r'versionName\s*=?\s*"[^"]*"', 'versionName = "%s"' % name, g, 1)
if os.environ.get('KEYSTORE_PASSWORD'):
    g, n3 = re.subn(r'(buildTypes\s*\{\s*release\s*\{)', r'\1\n            signingConfig signingConfigs.release', g, 1)
    sc = '''android {
    signingConfigs {
        release {
            storeFile file("release.keystore")
            storePassword System.getenv("KEYSTORE_PASSWORD")
            keyAlias System.getenv("KEY_ALIAS")
            keyPassword System.getenv("KEY_PASSWORD")
        }
    }'''
    g = g.replace('android {', sc, 1)
    print('signing patched:', n3)
open(gp, 'w').write(g)
print('version patched:', n1, n2, '| admob app id:', app_id)
