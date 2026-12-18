from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0757Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0757Result:
    if not key:
        raise ValueError("E_UNIT_0757_INVALID")
    if not value:
        raise ValueError("E_UNIT_0757_INVALID")
    return Unit0757Result(key=key, value=value)
