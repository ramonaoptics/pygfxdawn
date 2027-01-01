import subprocess
import sys

import pytest

import pygfxdawn as gfx


SCRIPT = """
import wgpudawn
wgpudawn.preconfigure_default_device(
    "test", preferred_features={"implicit-device-synchronization"}
)
import pygfxdawn
device = pygfxdawn.renderers.wgpu.get_shared().device
assert "implicit-device-synchronization" in device.features, device.features
assert "float32-filterable" in device.features, device.features
"""


def test_preferred_feature_reaches_the_shared_device():
    adapter = gfx.renderers.wgpu.get_shared().adapter
    if "implicit-device-synchronization" not in adapter.features:
        pytest.skip("The adapter has no implicit-device-synchronization")
    # In a new process: the device of this one is already created
    subprocess.run([sys.executable, "-c", SCRIPT], check=True)
