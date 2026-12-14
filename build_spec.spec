# -*- mode: python ; coding: utf-8 -*-
"""
Paint Formulation ML - tek dosya EXE (PyInstaller)
=================================================
Kullanıcının bilgisayarında Python gerekmez: Python ve tüm kütüphaneler EXE'nin içindedir.

    pyinstaller --noconfirm --clean build_spec.spec      →  dist/PaintFormulationML.exe

- Kullanıcı verileri (veritabanı, modeller, ayarlar, loglar) EXE'nin yanına değil
  %LOCALAPPDATA%\\PaintFormulationML klasörüne yazılır (bkz. app/main.py).
- İkon/açılış ekranı görselleri: python scripts/make_icons.py
- Paket doğrulaması: PaintFormulationML.exe --self-test rapor.txt  (bkz. app/self_test.py)
"""

import os
import sys

ROOT_DIR = os.path.dirname(os.path.abspath(SPEC))
sys.path.insert(0, ROOT_DIR)
from src.version import APP_NAME, VERSION, AUTHOR, COPYRIGHT, HOMEPAGE  # noqa: E402

ICON = os.path.join(ROOT_DIR, 'assets', 'icons', 'app_icon.ico')
SPLASH = os.path.join(ROOT_DIR, 'assets', 'icons', 'splash.png')

# Çalışma anında okunan dosyalar (EXE içine gömülür)
datas = [
    ('lang', 'lang'),                    # arayüz çevirileri
    ('assets/icons', 'assets/icons'),    # pencere ikonu
]

excludes = [
    # Uygulamanın kullanmadığı büyük kütüphaneler (EXE boyutunu düşürür)
    'xgboost',            # ~90 MB; ML scikit-learn ile çalışıyor
    'PyQt5', 'PyQt6', 'PySide2', 'PySide6', 'wx', 'gi',   # matplotlib'in diğer arayüz eklentileri
    'IPython', 'jupyter', 'notebook', 'pytest',
    # Not: scipy (scikit-learn), pandas (Excel), matplotlib (grafikler) KULLANILIYOR, çıkarmayın.
]

a = Analysis(
    ['app/main.py'],
    pathex=[ROOT_DIR],
    binaries=[],
    datas=datas,
    hiddenimports=['app.self_test'],
    hookspath=[],
    hooksconfig={'matplotlib': {'backends': ['TkAgg', 'Agg']}},
    runtime_hooks=[],
    excludes=excludes,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data)

# Tek dosya EXE açılırken kendini geçici klasöre çıkarır (10-20 sn); bu sürede açılış ekranı göster
splash = Splash(
    SPLASH,
    binaries=a.binaries,
    datas=a.datas,
    text_pos=None,
    always_on_top=False,
)

# Dosya Özellikleri > Ayrıntılar'da görünen sürüm bilgisi
version_info = None
if sys.platform == 'win32':
    from PyInstaller.utils.win32.versioninfo import (
        VSVersionInfo, FixedFileInfo, StringFileInfo, StringTable, StringStruct, VarFileInfo, VarStruct)
    nums = tuple(int(x) for x in (VERSION.split('.') + ['0'] * 4)[:4])
    version_info = VSVersionInfo(
        ffi=FixedFileInfo(filevers=nums, prodvers=nums),
        kids=[
            StringFileInfo([StringTable('041F04B0', [
                StringStruct('CompanyName', AUTHOR),
                StringStruct('FileDescription', APP_NAME),
                StringStruct('FileVersion', VERSION),
                StringStruct('InternalName', 'PaintFormulationML'),
                StringStruct('OriginalFilename', 'PaintFormulationML.exe'),
                StringStruct('ProductName', APP_NAME),
                StringStruct('ProductVersion', VERSION),
                StringStruct('LegalCopyright', COPYRIGHT),
                StringStruct('Comments', f'{APP_NAME} - {AUTHOR} - {HOMEPAGE}'),
            ])]),
            VarFileInfo([VarStruct('Translation', [0x041F, 1200])]),
        ],
    )

exe = EXE(
    pyz,
    a.scripts,
    splash,
    splash.binaries,
    a.binaries,
    a.datas,
    [],
    name='PaintFormulationML',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,           # UPX numpy/sklearn DLL'lerini bozabiliyor, antivirüs yanlış alarmını artırıyor
    runtime_tmpdir=None,
    console=False,       # konsol penceresi yok
    disable_windowed_traceback=False,
    icon=ICON,
    version=version_info,
)
