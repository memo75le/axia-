from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0386Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0386Result:
    if not key:
        raise ValueError("E_UNIT_0386_INVALID")
    if not value:
        raise ValueError("E_UNIT_0386_INVALID")
    return Unit0386Result(key=key, value=value)
