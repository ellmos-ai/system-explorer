"""Repository-level pytest configuration."""

from __future__ import annotations

import pytest


def pytest_configure(config: pytest.Config) -> None:
    """Anchor the temp base at the repository root unless the caller chose one.

    A relative ``--basetemp`` in ``addopts`` resolves against the caller's working
    directory, and pytest clears that directory on startup.
    """
    if not config.option.basetemp:
        config.option.basetemp = str(config.rootpath / ".pytest_temp")
