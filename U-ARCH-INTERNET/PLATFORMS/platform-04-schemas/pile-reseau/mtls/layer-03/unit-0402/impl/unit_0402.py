from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0402Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0402Result:
    if not key:
        raise ValueError("E_UNIT_0402_INVALID")
    if not value:
        raise ValueError("E_UNIT_0402_INVALID")
    return Unit0402Result(key=key, value=value)
