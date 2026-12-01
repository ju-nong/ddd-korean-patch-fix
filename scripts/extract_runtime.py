import sys,struct,zlib,os
data=open(sys.argv[1],'rb').read(); out=sys.argv[2]
i=0;n=0;names=[]
while True:
    i=data.find(b'PK\x03\x04',i)
    if i<0: break
    try:
        ver,flag,meth,t,d,crc,cs,us,fl,el=struct.unpack('<HHHHHIIIHH',data[i+4:i+30])
        name=data[i+30:i+30+fl].decode('utf8')
        body=data[i+30+fl+el:i+30+fl+el+cs]
        blob=zlib.decompress(body,-15) if meth==8 else body
        if len(blob)!=us or meth not in (0,8): raise Exception()
    except Exception: i+=4; continue
    dst=os.path.normpath(os.path.join(out,name))
    if not dst.startswith(os.path.normpath(out)) or name.endswith('/'): i+=4; continue
    os.makedirs(os.path.dirname(dst),exist_ok=True); open(dst,'wb').write(blob); names.append((i,name))
    i+=30+fl+el+cs
for off,nm in names:
    if '/' not in nm or nm.startswith(('semantic','DLLs')): print(hex(off),nm)
print(len(names))
