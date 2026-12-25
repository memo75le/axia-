from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0964Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0964Result:
    if not key:
        raise ValueError("E_UNIT_0964_INVALID")
    if not value:
        raise ValueError("E_UNIT_0964_INVALID")
    return Unit0964Result(key=key, value=value)
