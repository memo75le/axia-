from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0692Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0692Result:
    if not key:
        raise ValueError("E_UNIT_0692_INVALID")
    if not value:
        raise ValueError("E_UNIT_0692_INVALID")
    return Unit0692Result(key=key, value=value)
