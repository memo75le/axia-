from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0842Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0842Result:
    if not key:
        raise ValueError("E_UNIT_0842_INVALID")
    if not value:
        raise ValueError("E_UNIT_0842_INVALID")
    return Unit0842Result(key=key, value=value)
