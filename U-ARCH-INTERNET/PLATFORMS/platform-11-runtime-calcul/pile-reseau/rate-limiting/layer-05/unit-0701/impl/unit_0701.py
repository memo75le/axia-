from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0701Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0701Result:
    if not key:
        raise ValueError("E_UNIT_0701_INVALID")
    if not value:
        raise ValueError("E_UNIT_0701_INVALID")
    return Unit0701Result(key=key, value=value)
