from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0569Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0569Result:
    if not key:
        raise ValueError("E_UNIT_0569_INVALID")
    if not value:
        raise ValueError("E_UNIT_0569_INVALID")
    return Unit0569Result(key=key, value=value)
