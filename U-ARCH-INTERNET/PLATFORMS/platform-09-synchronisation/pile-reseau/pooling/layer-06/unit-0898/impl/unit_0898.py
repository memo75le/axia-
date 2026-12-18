from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0898Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0898Result:
    if not key:
        raise ValueError("E_UNIT_0898_INVALID")
    if not value:
        raise ValueError("E_UNIT_0898_INVALID")
    return Unit0898Result(key=key, value=value)
