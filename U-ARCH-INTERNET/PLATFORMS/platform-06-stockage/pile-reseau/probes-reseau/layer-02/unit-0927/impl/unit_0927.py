from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0927Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0927Result:
    if not key:
        raise ValueError("E_UNIT_0927_INVALID")
    if not value:
        raise ValueError("E_UNIT_0927_INVALID")
    return Unit0927Result(key=key, value=value)
