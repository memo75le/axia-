"""Génériques de services sandbox pour les 20 plateformes AXIA.

Chaque plateforme dispose d'un service sandbox en mémoire, construit sur son contrat de domaine
(`backend/app/platforms/mpXX/domain.py`) ou sur le contrat générique de sa plateforme.
Ces services ne persistent rien, n'appellent aucun service externe et n'activent aucune opération
réelle (règle AGENTS.md : aucun paiement, aucune action sensible, aucun secret).

État : ``SPECIFIED`` au sens des gates de complétion — le code existe et est testé
(`backend/tests/test_platforms_sandbox_services.py`), mais aucune mise en production.
"""
from __future__ import annotations

import secrets
from dataclasses import dataclass, field
from datetime import datetime, timezone
from threading import RLock
from typing import Any

from .. import noop  # type: ignore  # placeholder attrape-tout, remplacé ci-dessous
