from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0353Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0353Result:
    if not key:
        raise ValueError("E_UNIT_0353_INVALID")
    if not value:
        raise ValueError("E_UNIT_0353_INVALID")
    return Unit0353Result(key=key, value=value)
