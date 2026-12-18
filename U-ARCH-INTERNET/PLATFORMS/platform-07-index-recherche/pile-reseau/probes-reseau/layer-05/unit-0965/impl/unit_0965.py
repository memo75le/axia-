from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0965Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0965Result:
    if not key:
        raise ValueError("E_UNIT_0965_INVALID")
    if not value:
        raise ValueError("E_UNIT_0965_INVALID")
    return Unit0965Result(key=key, value=value)
