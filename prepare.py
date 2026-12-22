"""Prepare an isolated C792 working directory from a licensed J-Flash 6.40 folder."""
# SPDX-License-Identifier: MIT
from pathlib import Path
from hashlib import sha256
import argparse
import shutil

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source',type=Path,help='Folder containing the supplied JFlash.exe')
    parser.add_argument('--loader',type=Path,help='Separate HW32L003F8.FLM path')
    parser.add_argument('--out',type=Path,default=Path('C792-JFlash'))
    args=parser.parse_args()
    root=Path(__file__).resolve().parent
    flm=Path('Devices/HW32/HW32L003F8.FLM')
    files={Path(name):args.source/name for name in ['JFlash.exe','JLinkARM.dll','Doc/LicenseIncGUI.txt']}
    files[flm]=args.loader or args.source/flm
    for name in ['C792.jflash','JLinkDevices.xml']:
        files[Path(name)]=root/name
    for src in files.values():
        if not src.is_file():
            parser.error(f'Missing {src}. Use the matching licensed Windows package.')
    if sha256(files[flm].read_bytes()).hexdigest()!='9c1160c98c35ec51fb1ed6fa395b15b85894f90cc83f172de5aa0bedb64ee59a':
        parser.error('Unexpected flash loader. Check the board and device pack.')
    if args.out.exists():
        parser.error('Choose a new output directory. Never overwrite an installed device database.')
    args.out.mkdir()
    for name,src in files.items():
        dst=args.out/name
        dst.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(src,dst)
        if dst.read_bytes()!=src.read_bytes():
            raise IOError(f'Copy verification failed for {name}')
    print('Files verified. No device accessed. Start JFlash.exe and open C792.jflash.')
if __name__=='__main__':
    main()
