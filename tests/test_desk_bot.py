"""The Desk watcher's gh wrapper: a read that fails with a passing network
or server fault is tried again; anything else, and every write, fails at
once. No network: subprocess.run and time.sleep are replaced.

    uv run pytest -q tests/test_desk_bot.py
"""

import importlib.util
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture
def bot(monkeypatch):
    spec = importlib.util.spec_from_file_location(
        "desk_bot", ROOT / "tools" / "desk_bot.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    waits = []
    monkeypatch.setattr(mod.time, "sleep", waits.append)
    mod.waits = waits
    return mod


def fake_run(monkeypatch, bot, results):
    """Each call to subprocess.run returns the next (returncode, stderr)."""
    calls = []

    def run(cmd, **kw):
        calls.append(cmd)
        code, err = results[len(calls) - 1]
        return subprocess.CompletedProcess(
            cmd, code, stdout="[]" if code == 0 else "", stderr=err
        )

    monkeypatch.setattr(bot.subprocess, "run", run)
    return calls


GET = ("api", "repos/o/r/pulls?state=open", "-X", "GET")


def test_read_retried_after_server_errors(monkeypatch, bot):
    calls = fake_run(
        monkeypatch, bot, [(1, "HTTP 502: Bad Gateway"), (1, "HTTP 502"), (0, "")]
    )
    assert bot.gh(*GET) == "[]"
    assert len(calls) == 3
    assert bot.waits == [5, 20]


def test_not_found_fails_at_once(monkeypatch, bot):
    calls = fake_run(monkeypatch, bot, [(1, "gh: Not Found (HTTP 404)")])
    with pytest.raises(subprocess.CalledProcessError) as e:
        bot.gh(*GET)
    assert len(calls) == 1 and bot.waits == []
    assert "HTTP 404" in str(e.value)


def test_write_never_repeated(monkeypatch, bot):
    calls = fake_run(monkeypatch, bot, [(1, "HTTP 502")])
    with pytest.raises(subprocess.CalledProcessError):
        bot.gh(
            "api",
            "repos/o/r/issues/1/comments",
            "-X",
            "POST",
            "--input",
            "-",
            data={"body": "x"},
        )
    assert len(calls) == 1 and bot.waits == []


def test_last_failure_carries_gh_message(monkeypatch, bot):
    calls = fake_run(
        monkeypatch,
        bot,
        [(1, "HTTP 503"), (1, "read: connection reset by peer"), (1, "i/o timeout")],
    )
    with pytest.raises(bot.GhError) as e:
        bot.gh(*GET)
    assert len(calls) == 3 and bot.waits == [5, 20]
    assert e.value.tries == 3
    assert str(e.value).endswith("after 3 try(ies): i/o timeout")


def test_which_calls_count_as_reads(bot):
    assert bot.is_read(("api", "x"))
    assert bot.is_read(("api", "x", "-H", "Accept: application/vnd.github.raw"))
    assert bot.is_read(GET)
    assert not bot.is_read(("api", "x", "-X", "DELETE"))
    assert not bot.is_read(("api", "x", "-f", "body=hi"))
    assert not bot.is_read(("pr", "comment", "1"))
