from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0826Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0826Result:
    if not key:
        raise ValueError("E_UNIT_0826_INVALID")
    if not value:
        raise ValueError("E_UNIT_0826_INVALID")
    return Unit0826Result(key=key, value=value)
