from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0916Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0916Result:
    if not key:
        raise ValueError("E_UNIT_0916_INVALID")
    if not value:
        raise ValueError("E_UNIT_0916_INVALID")
    return Unit0916Result(key=key, value=value)
