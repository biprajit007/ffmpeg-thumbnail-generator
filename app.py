#!/usr/bin/env python3
"""Generate thumbnails and preview sprites from videos."""
import argparse, shutil, subprocess
from pathlib import Path

def require(x):
    if shutil.which(x) is None: raise SystemExit(f'Missing required binary: {x}')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('input'); p.add_argument('output_dir'); p.add_argument('--interval',type=int,default=10); p.add_argument('--sprite',action='store_true'); p.add_argument('--dry-run',action='store_true')
    a=p.parse_args(); require('ffmpeg'); out=Path(a.output_dir); out.mkdir(parents=True, exist_ok=True)
    c1=['ffmpeg','-y','-i',a.input,'-vf',f'fps=1/{a.interval},scale=320:-1',str(out/'thumb_%04d.jpg')]
    print(' '.join(c1))
    if not a.dry_run: subprocess.check_call(c1)
    if a.sprite:
        c2=['ffmpeg','-y','-pattern_type','glob','-i',str(out/'thumb_*.jpg'),'-filter_complex','tile=5x5',str(out/'sprite.jpg')]
        print(' '.join(c2))
        if not a.dry_run: subprocess.check_call(c2)
if __name__ == '__main__': main()
