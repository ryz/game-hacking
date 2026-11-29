"""emu.run_forked: results in order, errors raised, a killed job process stops the run instead of hanging."""
import os, signal, sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import emu  # noqa: E402


def square(x):
    return x * x


def fail(x):
    if x == 2:
        raise ValueError("two")
    return x


def die(x):
    if x == 1:
        os.kill(os.getpid(), signal.SIGKILL)
    return x


def leave(x):
    raise SystemExit("refused %d" % x)


def test_order_and_new_process_per_job():
    assert list(emu.run_forked(square, list(range(7)), 3)) == [x * x for x in range(7)]
    pids = list(emu.run_forked(lambda _: os.getpid(), [0, 1, 2, 3], 2))
    assert len(set(pids)) == 4 and os.getpid() not in pids


def test_error_is_raised():
    with pytest.raises(RuntimeError, match="two"):
        list(emu.run_forked(fail, [0, 1, 2, 3], 2))


def test_killed_job_stops_the_run():
    with pytest.raises(SystemExit, match="died without a result.*-9"):
        list(emu.run_forked(die, [0, 1, 2], 2))


def test_system_exit_passes_through():
    with pytest.raises(SystemExit, match="refused 0"):
        list(emu.run_forked(leave, [0], 1))
