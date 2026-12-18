from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0413Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0413Result:
    if not key:
        raise ValueError("E_UNIT_0413_INVALID")
    if not value:
        raise ValueError("E_UNIT_0413_INVALID")
    return Unit0413Result(key=key, value=value)
