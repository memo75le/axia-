from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0633Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0633Result:
    if not key:
        raise ValueError("E_UNIT_0633_INVALID")
    if not value:
        raise ValueError("E_UNIT_0633_INVALID")
    return Unit0633Result(key=key, value=value)
