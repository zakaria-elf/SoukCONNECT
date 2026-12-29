"""Codes promotionnels et adaptation au pattern Strategy."""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from soukconnect.exceptions import CodePromoInvalide
from soukconnect.outils import arrondir


@dataclass(frozen=True)
class CodePromo:
    code: str
    pourcentage: int
    expire_le: date | None = None
    montant_minimum: Decimal = Decimal("0")

    def __post_init__(self) -> None:
        code_normalise = self.code.strip().upper()
        object.__setattr__(self, "code", code_normalise)

        if not 4 <= len(code_normalise) <= 20 or not re.fullmatch(r"[A-Z0-9]+", code_normalise):
            raise ValueError("Code promo invalide")
        if isinstance(self.pourcentage, bool) or not isinstance(self.pourcentage, int):
            raise ValueError("Pourcentage invalide")
        if not 1 <= self.pourcentage <= 50:
            raise ValueError("Pourcentage invalide")

        if not isinstance(self.montant_minimum, Decimal):
            raise ValueError("Montant minimum invalide")
        if self.montant_minimum < 0:
            raise ValueError("Montant minimum invalide")

    def remise(self, sous_total: Decimal, aujourd_hui: date) -> Decimal:
        if self.expire_le is not None and aujourd_hui > self.expire_le:
            raise CodePromoInvalide("Code promo expiré")
        if sous_total < self.montant_minimum:
            raise CodePromoInvalide("Montant minimum non atteint")

        taux = Decimal(self.pourcentage) / Decimal("100")
        return arrondir(sous_total * taux)


class RemiseCodePromo:
    """Adapte un CodePromo au contrat PolitiqueRemise."""

    def __init__(self, code: CodePromo, aujourd_hui: date):
        self._code = code
        self._aujourd_hui = aujourd_hui

    def appliquer(self, montant: Decimal) -> Decimal:
        remise = self._code.remise(montant, self._aujourd_hui)
        return arrondir(montant - remise)
