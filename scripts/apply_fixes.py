"""추출한 패처 런타임 폴더의 두 파일에 수정 사항을 적용한다.

사용법: python apply_fixes.py <추출한 런타임 폴더>
이미 적용된 파일은 건너뛴다. 원본은 *.orig 로 남긴다.
"""
import pathlib
import shutil
import sys

FIXES = {
    'semantic154.py': (
        """   if kind=='s':
    if at+4>len(raw):raise ValueError('serialized string length field is truncated at '+str(at))
    z=struct.unpack_from('<I',raw,at)[0];end=at+4+z
    if z>16777216 or end>len(raw):raise ValueError('serialized string cannot be read at '+str(at)+'; length='+str(z))
    raw[at+4:end].decode('utf8');at=(end+3)&~3""",
        """   if kind=='s':
    if at+4>len(raw):raise ValueError('serialized string length field is truncated at '+str(at))
    z=struct.unpack_from('<I',raw,at)[0];end=at+4+z
    try:
     if z>16777216 or end>len(raw):raise ValueError('serialized string cannot be read at '+str(at)+'; length='+str(z))
     raw[at+4:end].decode('utf8');at=(end+3)&~3
    except (ValueError,UnicodeDecodeError):
     # Recipe tokenizer mistook binary bytes (e.g. a PPtr) for a short string; keep its fixed width.
     if not op['keep']:raise
     at+=n""",
    ),
    'input_engine156.py': (
        """     if len(hits)!=1:hits=model.loose.get(b,[])
     if len(hits)!=1:raise""",
        """     if len(hits)!=1:hits=model.loose.get(b,[])
     if len(hits)!=1:
      # Object moved to another parent in a game update: match class+script+name+GameObject name+ordinal.
      hits=[h for k,hs in model.loose.items() if len(k)==5 and k[0]==b[0] and k[1]==b[1] and k[2]==b[2] and k[4]==b[4] and k[3][-1:]==b[3][-1:] for h in hs]
     if len(hits)!=1:raise""",
    ),
}


def main(runtime_dir):
    root = pathlib.Path(runtime_dir)
    for name, (old, new) in FIXES.items():
        path = root / name
        text = path.read_text(encoding='utf-8').replace('\r\n', '\n')
        if new in text:
            print('이미 적용됨:', name)
            continue
        if text.count(old) != 1:
            sys.exit('수정할 위치를 찾지 못함 (패처 버전이 다를 수 있음): ' + name)
        backup = path.with_name(name + '.orig')
        if not backup.exists():
            shutil.copy2(path, backup)
        path.write_text(text.replace(old, new), encoding='utf-8', newline='\n')
        print('적용 완료:', name)


if __name__ == '__main__':
    main(sys.argv[1])
