from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0071Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0071Result:
    if not key:
        raise ValueError("E_UNIT_0071_INVALID")
    if not value:
        raise ValueError("E_UNIT_0071_INVALID")
    return Unit0071Result(key=key, value=value)
