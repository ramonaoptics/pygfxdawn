# ruff: noqa

from PyInstaller.utils.hooks import collect_data_files

hiddenimports = ["pygfxdawn.data_files"]
datas = []
datas += collect_data_files("pygfxdawn.data_files")
datas += collect_data_files("pygfxdawn.renderers.wgpu.wgsl")
