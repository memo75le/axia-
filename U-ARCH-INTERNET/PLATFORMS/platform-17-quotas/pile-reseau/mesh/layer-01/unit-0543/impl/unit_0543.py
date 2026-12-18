from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0543Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0543Result:
    if not key:
        raise ValueError("E_UNIT_0543_INVALID")
    if not value:
        raise ValueError("E_UNIT_0543_INVALID")
    return Unit0543Result(key=key, value=value)
