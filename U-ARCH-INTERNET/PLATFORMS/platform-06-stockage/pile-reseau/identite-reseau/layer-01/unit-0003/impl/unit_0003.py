from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0003Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0003Result:
    if not key:
        raise ValueError("E_UNIT_0003_INVALID")
    if not value:
        raise ValueError("E_UNIT_0003_INVALID")
    return Unit0003Result(key=key, value=value)
