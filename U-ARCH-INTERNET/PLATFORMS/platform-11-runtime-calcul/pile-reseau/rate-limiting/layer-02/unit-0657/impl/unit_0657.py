from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0657Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0657Result:
    if not key:
        raise ValueError("E_UNIT_0657_INVALID")
    if not value:
        raise ValueError("E_UNIT_0657_INVALID")
    return Unit0657Result(key=key, value=value)
