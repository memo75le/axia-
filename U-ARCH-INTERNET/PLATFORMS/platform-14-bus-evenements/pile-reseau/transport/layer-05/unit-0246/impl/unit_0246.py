from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0246Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0246Result:
    if not key:
        raise ValueError("E_UNIT_0246_INVALID")
    if not value:
        raise ValueError("E_UNIT_0246_INVALID")
    return Unit0246Result(key=key, value=value)
