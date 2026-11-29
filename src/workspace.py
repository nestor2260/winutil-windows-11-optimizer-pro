# -*- coding: utf-8 -*-
"""WinUtil Windows 11 Optimizer (v3.6.6) — Windows x64 Workspace Configuration."""
from dataclasses import dataclass


@dataclass(frozen=True)
class WorkspaceProfile:
    name: str = "WinUtil Windows 11 Optimizer"
    version: str = "v3.6.6"
    platform: str = "Windows-10-11-x64"
    portable: bool = True
