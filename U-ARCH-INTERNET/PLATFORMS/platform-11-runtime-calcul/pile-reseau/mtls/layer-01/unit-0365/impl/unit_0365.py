from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0365Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0365Result:
    if not key:
        raise ValueError("E_UNIT_0365_INVALID")
    if not value:
        raise ValueError("E_UNIT_0365_INVALID")
    return Unit0365Result(key=key, value=value)
