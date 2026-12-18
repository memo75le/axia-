from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0069Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0069Result:
    if not key:
        raise ValueError("E_UNIT_0069_INVALID")
    if not value:
        raise ValueError("E_UNIT_0069_INVALID")
    return Unit0069Result(key=key, value=value)
