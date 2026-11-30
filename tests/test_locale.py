from __future__ import annotations

import locale

import pytest
from pytest_mock import MockerFixture

from piptools import _initialize_locale


def test_locale_warning_goes_to_stderr(
    capsys: pytest.CaptureFixture[str], mocker: MockerFixture
) -> None:
    mocker.patch("locale.setlocale", side_effect=locale.Error("unsupported locale"))

    _initialize_locale()

    result = capsys.readouterr()
    assert result.out == ""
    assert result.err == "Ignoring error when setting locale: unsupported locale\n"
