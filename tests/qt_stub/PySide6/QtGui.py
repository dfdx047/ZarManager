# SPDX-License-Identifier: LicenseRef-ZarManager-NonCommercial
# Copyright (c) 2026 DFD (dfdx047)

from PySide6._core import Any, make


def __getattr__(name):
    return make(name)
