# ruff: noqa

from PyInstaller.utils.hooks import collect_data_files

hiddenimports = ["pygfxdawn.data_files"]
datas = []
datas += collect_data_files("pygfxdawn.data_files")
datas += collect_data_files("pygfxdawn.renderers.wgpu.wgsl")

# wgpudawn reads its version from this file at runtime.
datas += collect_data_files(
    "wgpudawn", include_py_files=True, includes=["_static_version.py"]
)
