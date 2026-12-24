"""Fetch only a requested CC0 pack, verified against a pinned public revision."""
from pathlib import Path
import urllib.request, hashlib, tempfile, os, zipfile
COMMIT="60adf8de20ecd979e2480c5894ff48a634da7475"
BASE=f"https://raw.githubusercontent.com/roshansingh-21/meme-skeleton-animation-studio/{COMMIT}/resources/assets-pack/"
PACKS={
"CC0-Furniture-Props.zip":"951c0365aee670500c918d286cbb44040bd649c4e5c486967b39a5bb8174f276",
"CC0-Materials-and-Sky.zip":"7a4f363ab14fa3de655b6d2a3d2b7f9271cf3181e417d3bdc5164d48bf763192",
"CC0-Models-and-Foliage.zip":"ac306b73e9b8738882bbeb7badc43b2be86437fe2bc059554adec21f40fffca3"}
def digest(p):
    h=hashlib.sha256()
    with p.open("rb") as f:
        for b in iter(lambda:f.read(1<<20),b""):h.update(b)
    return h.hexdigest()
def get_pack(name, cache, existing=None):
    expected=PACKS[name]
    cache=Path(cache);cache.mkdir(parents=True,exist_ok=True)
    for d in [existing,cache]:
        if d is not None:
            p=Path(d)/name
            if p.is_file() and digest(p)==expected:return p
    with tempfile.NamedTemporaryFile(dir=cache,delete=False) as f:
        tmp=Path(f.name)
        try:
            with urllib.request.urlopen(BASE+name,timeout=60) as response:
                for b in iter(lambda:response.read(1<<20),b""):f.write(b)
            f.flush()
            if digest(tmp)!=expected:raise ValueError("asset digest mismatch")
            with zipfile.ZipFile(tmp) as z:
                if z.testzip():raise ValueError("invalid asset archive")
            os.replace(tmp,cache/name)
        finally:
            tmp.unlink(missing_ok=True)
    return cache/name
