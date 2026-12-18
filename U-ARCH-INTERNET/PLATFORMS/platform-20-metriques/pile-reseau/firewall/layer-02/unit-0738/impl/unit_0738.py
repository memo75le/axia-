from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0738Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0738Result:
    if not key:
        raise ValueError("E_UNIT_0738_INVALID")
    if not value:
        raise ValueError("E_UNIT_0738_INVALID")
    return Unit0738Result(key=key, value=value)
