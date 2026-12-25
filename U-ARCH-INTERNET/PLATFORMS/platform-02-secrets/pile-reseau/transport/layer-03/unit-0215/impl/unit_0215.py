from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0215Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0215Result:
    if not key:
        raise ValueError("E_UNIT_0215_INVALID")
    if not value:
        raise ValueError("E_UNIT_0215_INVALID")
    return Unit0215Result(key=key, value=value)
