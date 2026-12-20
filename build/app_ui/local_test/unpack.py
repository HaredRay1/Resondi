import json,base64,sys,io,tarfile
out=sys.argv[1]; b=''.join(json.load(open(p,encoding='utf-8'))['stdout'].strip().splitlines()[-1] for p in sys.argv[2:])
d=base64.b64decode(b); t=tarfile.open(fileobj=io.BytesIO(d),mode='r:xz'); t.extractall(out,filter='data'); print(len(d),len(t.getnames()))
