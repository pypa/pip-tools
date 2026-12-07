from __future__ import annotations

import locale

from click import secho


def _initialize_locale() -> None:
    # Needed for locale.getpreferredencoding(False) to work
    # in pip._internal.utils.encoding.auto_decode
    try:
        locale.setlocale(locale.LC_ALL, "")
    except locale.Error as e:
        secho(f"Ignoring error when setting locale: {e}", fg="red", err=True)


_initialize_locale()
