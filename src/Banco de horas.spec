# -*- mode: python ; coding: utf-8 -*-
# ============================================================
#  Banco de Horas — PyInstaller .spec
#  Gerado para garantir compatibilidade total com oracledb
#  (incluindo conexão real com Oracle Database)
# ============================================================

block_cipher = None

# ------------------------------------------------------------------
# Hidden imports: módulos que o PyInstaller não detecta sozinho
# mas que o oracledb e suas dependências exigem em tempo de execução
# ------------------------------------------------------------------
hidden_imports = [
    # Biblioteca padrão usada pelo oracledb
    'asyncio',
    'asyncio.base_events',
    'asyncio.base_futures',
    'asyncio.base_tasks',
    'asyncio.coroutines',
    'asyncio.events',
    'asyncio.exceptions',
    'asyncio.futures',
    'asyncio.locks',
    'asyncio.log',
    'asyncio.protocols',
    'asyncio.queues',
    'asyncio.runners',
    'asyncio.selector_events',
    'asyncio.streams',
    'asyncio.subprocess',
    'asyncio.tasks',
    'asyncio.transports',
    'asyncio.trsock',
    'asyncio.unix_events',
    'asyncio.windows_events',     # necessário no Windows
    'asyncio.windows_utils',      # necessário no Windows
    'uuid',
    'hashlib',
    'hmac',
    'ssl',
    'socket',
    'secrets',
    'struct',
    'decimal',
    'datetime',
    'enum',
    'threading',
    'queue',
    'time',
    'logging',
    'logging.handlers',
    'collections',
    'collections.abc',
    'functools',
    'itertools',
    'inspect',
    'weakref',
    'traceback',
    'codecs',
    'encodings',
    'encodings.utf_8',
    'encodings.utf_16',
    'encodings.latin_1',
    'encodings.ascii',

    # Módulos do oracledb
    'oracledb',
    'oracledb.base_impl',
    'oracledb.thin_impl',
    'oracledb.thick_impl',
    'oracledb.connection',
    'oracledb.connect_params',
    'oracledb.pool',
    'oracledb.pool_params',
    'oracledb.cursor',
    'oracledb.var',
    'oracledb.lob',
    'oracledb.dbobject',
    'oracledb.subscr',
    'oracledb.aq',
    'oracledb.soda',
    'oracledb.errors',
    'oracledb.exceptions',
    'oracledb.defaults',
    'oracledb.utils',
    'oracledb.driver_mode',
]

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=[],
    hiddenimports=hidden_imports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(
    a.pure,
    a.zipped_data,
    cipher=block_cipher,
)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='Banco de Horas',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,       # Sem janela de console (equivalente ao --noconsole)
    disable_windowed_traceback=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
