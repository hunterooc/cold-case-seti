"""The cutout budget in coldcase/remote.py: no download when the cache is
over its cap or the disk is short of free space; what is cached is always
served. No network: the data folder is a temporary one and the disk's free
space is replaced.

    uv run pytest -q tests/test_remote_budget.py
"""

import json
import shutil
from collections import namedtuple

import numpy as np
import pytest

from coldcase import remote

URL = "https://example.invalid/blc00_guppi_58000_00000_HIP1_0001.0000.h5"
Usage = namedtuple("Usage", "total used free")


@pytest.fixture
def data(monkeypatch, tmp_path):
    monkeypatch.setattr(remote, "DATA", tmp_path)
    (tmp_path / "cutouts").mkdir()
    remote._cache_size.update(t=-1e9, bytes=0, warned=False)
    yield tmp_path
    remote._cache_size.update(t=-1e9, bytes=0, warned=False)


def free_gb(monkeypatch, gb):
    monkeypatch.setattr(
        shutil, "disk_usage", lambda p: Usage(500e9, 500e9 - gb * 1e9, gb * 1e9)
    )


def no_network(monkeypatch):
    def fail(*a, **kw):
        raise AssertionError("tried to download")

    monkeypatch.setattr(remote, "_counted", fail)


def no_sleep(monkeypatch):
    def fail(*a, **kw):
        raise AssertionError("retried a refusal")

    monkeypatch.setattr(remote.time, "sleep", fail)


def test_low_disk_refuses_download(monkeypatch, data):
    free_gb(monkeypatch, remote.MIN_FREE_GB - 1)
    no_network(monkeypatch)
    no_sleep(monkeypatch)
    with pytest.raises(remote.CacheFull, match="GB free"):
        remote.read_cutout(URL, 1500.0, 5)


def test_refusal_is_not_retried_and_stops_the_run(monkeypatch, data):
    from coldcase import investigate

    free_gb(monkeypatch, remote.MIN_FREE_GB - 1)
    no_network(monkeypatch)
    no_sleep(monkeypatch)
    # the whole-chunk read has its own retry loop
    with pytest.raises(remote.CacheFull):
        remote.read_chunk(URL, 1500.0)
    with pytest.raises(remote.CacheFull):
        remote.read_wide(URL, 1500.0)
    # and the fetch of a case does not turn it into a scan with an error
    with pytest.raises(remote.CacheFull):
        investigate._fetch((URL, 1500.0, 5))


def test_full_cache_refuses_download(monkeypatch, data):
    free_gb(monkeypatch, 200)
    no_network(monkeypatch)
    monkeypatch.setattr(
        remote, "cutout_cache_bytes", lambda: (remote.CACHE_CAP_GB + 1) * 1e9
    )
    with pytest.raises(remote.CacheFull, match="cap"):
        remote.read_cutout(URL, 1500.0, 5)


def test_cached_cutout_served_over_cap(monkeypatch, data):
    free_gb(monkeypatch, 1)
    monkeypatch.setattr(
        remote, "cutout_cache_bytes", lambda: (remote.CACHE_CAP_GB + 1) * 1e9
    )
    path = remote._cache_path(URL, 1500.0, 5)
    info = {"url": URL, "fch1": 1499.995, "foff": 2.79e-6, "tsamp": 18.25}
    np.savez_compressed(path, data=np.ones((16, 8), np.float32), info=json.dumps(info))
    c = remote.read_cutout(URL, 1500.0, 5)
    assert c["cached"] and c["data"].shape == (16, 8)


def test_cache_size_counted(data):
    (data / "cutouts" / "a.npz").write_bytes(b"x" * 1000)
    (data / "cutouts" / "b.npz").write_bytes(b"x" * 500)
    assert remote.cutout_cache_bytes() == 1500
