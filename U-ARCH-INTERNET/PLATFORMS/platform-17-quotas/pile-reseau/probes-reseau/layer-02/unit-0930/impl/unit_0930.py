from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0930Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0930Result:
    if not key:
        raise ValueError("E_UNIT_0930_INVALID")
    if not value:
        raise ValueError("E_UNIT_0930_INVALID")
    return Unit0930Result(key=key, value=value)
