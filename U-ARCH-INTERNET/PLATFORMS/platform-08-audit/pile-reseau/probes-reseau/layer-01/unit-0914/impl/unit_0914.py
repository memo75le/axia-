from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0914Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0914Result:
    if not key:
        raise ValueError("E_UNIT_0914_INVALID")
    if not value:
        raise ValueError("E_UNIT_0914_INVALID")
    return Unit0914Result(key=key, value=value)
