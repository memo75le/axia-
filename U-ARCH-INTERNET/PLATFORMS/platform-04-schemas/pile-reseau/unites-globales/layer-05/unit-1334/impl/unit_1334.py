from dataclasses import dataclass

@dataclass(frozen=True)
class Unit1334Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit1334Result:
    if not key:
        raise ValueError("E_UNIT_1334_INVALID")
    if not value:
        raise ValueError("E_UNIT_1334_INVALID")
    return Unit1334Result(key=key, value=value)
