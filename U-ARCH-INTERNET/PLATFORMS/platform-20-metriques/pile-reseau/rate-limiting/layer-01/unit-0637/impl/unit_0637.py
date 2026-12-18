from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0637Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0637Result:
    if not key:
        raise ValueError("E_UNIT_0637_INVALID")
    if not value:
        raise ValueError("E_UNIT_0637_INVALID")
    return Unit0637Result(key=key, value=value)
