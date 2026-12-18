from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0611Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0611Result:
    if not key:
        raise ValueError("E_UNIT_0611_INVALID")
    if not value:
        raise ValueError("E_UNIT_0611_INVALID")
    return Unit0611Result(key=key, value=value)
