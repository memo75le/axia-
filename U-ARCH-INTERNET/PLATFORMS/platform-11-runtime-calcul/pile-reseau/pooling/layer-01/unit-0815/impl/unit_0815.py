from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0815Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0815Result:
    if not key:
        raise ValueError("E_UNIT_0815_INVALID")
    if not value:
        raise ValueError("E_UNIT_0815_INVALID")
    return Unit0815Result(key=key, value=value)
