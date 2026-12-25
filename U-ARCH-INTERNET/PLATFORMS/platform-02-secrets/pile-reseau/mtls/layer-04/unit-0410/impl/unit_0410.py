from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0410Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0410Result:
    if not key:
        raise ValueError("E_UNIT_0410_INVALID")
    if not value:
        raise ValueError("E_UNIT_0410_INVALID")
    return Unit0410Result(key=key, value=value)
