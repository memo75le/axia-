from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0171Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0171Result:
    if not key:
        raise ValueError("E_UNIT_0171_INVALID")
    if not value:
        raise ValueError("E_UNIT_0171_INVALID")
    return Unit0171Result(key=key, value=value)
