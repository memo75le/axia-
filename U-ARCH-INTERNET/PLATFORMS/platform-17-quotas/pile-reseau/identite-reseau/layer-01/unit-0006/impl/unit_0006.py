from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0006Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0006Result:
    if not key:
        raise ValueError("E_UNIT_0006_INVALID")
    if not value:
        raise ValueError("E_UNIT_0006_INVALID")
    return Unit0006Result(key=key, value=value)
