from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0686Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0686Result:
    if not key:
        raise ValueError("E_UNIT_0686_INVALID")
    if not value:
        raise ValueError("E_UNIT_0686_INVALID")
    return Unit0686Result(key=key, value=value)
