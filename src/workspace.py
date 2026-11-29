# -*- coding: utf-8 -*-
"""Spicetify CLI (v1.0.8) — Windows x64 Workspace Configuration."""
from dataclasses import dataclass


@dataclass(frozen=True)
class WorkspaceProfile:
    name: str = "Spicetify CLI"
    version: str = "v1.0.8"
    platform: str = "Windows-10-11-x64"
    portable: bool = True
