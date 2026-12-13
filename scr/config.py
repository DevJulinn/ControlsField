
import os
import ctypes
import sys

APP_VERSION = '1.0 Alpha'
APP_BUILD = 'Build 1'
APP_NAME = 'ControlsField'

# Diretório principal do projeto
BASE_DIR = (
    os.path.dirname(sys.executable)
    if getattr(sys, "frozen", False)
    else os.path.dirname(os.path.abspath(__file__))
)

# Dependências externas
ADB = os.path.join(BASE_DIR, 'req', 'platform-tools', 'adb.exe')
SCRCPY = os.path.join(BASE_DIR, 'req', 'scrcpy', 'scrcpy.exe')

# Assets
ICON = os.path.join(BASE_DIR, 'assets', 'icon.ico')
PNG = os.path.join(BASE_DIR, 'assets', 'iconpng.png')

# Fonte
SHARE_TECH_MONO_REGULAR = os.path.join(
    BASE_DIR, 'assets', 'fonts', 'ShareTechMono-Regular.ttf'
)

# Registrar fonte, caso exista
if os.path.exists(SHARE_TECH_MONO_REGULAR):
    ctypes.windll.gdi32.AddFontResourceExW(
        SHARE_TECH_MONO_REGULAR,
        0x10,
        0
    )
