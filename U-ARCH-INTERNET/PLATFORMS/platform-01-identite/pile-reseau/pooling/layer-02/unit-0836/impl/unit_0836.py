from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0836Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0836Result:
    if not key:
        raise ValueError("E_UNIT_0836_INVALID")
    if not value:
        raise ValueError("E_UNIT_0836_INVALID")
    return Unit0836Result(key=key, value=value)
