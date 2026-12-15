"""Configure an actual public origin, public contact and optional Search Console verification."""
import argparse,json,re,subprocess,sys
from pathlib import Path
from urllib.parse import urlsplit
root=Path(__file__).resolve().parent.parent
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--site-url',required=True);p.add_argument('--contact-email',required=True);p.add_argument('--google-verification',default='');p.add_argument('--enable-indexing',action='store_true');a=p.parse_args()
base=a.site_url.rstrip('/');u=urlsplit(base)
if u.scheme!='https' or not u.hostname or u.path or u.query or u.fragment or u.username or u.password or not re.fullmatch(r'https://[A-Za-z0-9.-]+',base):p.error('Provide the exact HTTPS origin, without a path.')
if not re.fullmatch(r'[^\s@<>]+@[^\s@<>]+\.[^\s@<>]+',a.contact_email):p.error('Provide a valid public contact email.')
if a.google_verification and not re.fullmatch(r'[A-Za-z0-9_-]+',a.google_verification):p.error('Provide only the Search Console verification token, not an HTML tag.')
f=root/'config.json';conf=json.loads(f.read_text());conf.update(site_url=base,contact_email=a.contact_email,indexing_enabled=a.enable_indexing,google_site_verification=a.google_verification);f.write_text(json.dumps(conf,indent=2)+'\n');subprocess.run([sys.executable,str(root/'build.py')],check=True,cwd=root);print('Configured and rebuilt locally. Commit the complete site directory and verify actual hosting before submission.')
