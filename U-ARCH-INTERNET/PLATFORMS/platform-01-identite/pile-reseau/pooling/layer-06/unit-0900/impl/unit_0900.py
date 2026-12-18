from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0900Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0900Result:
    if not key:
        raise ValueError("E_UNIT_0900_INVALID")
    if not value:
        raise ValueError("E_UNIT_0900_INVALID")
    return Unit0900Result(key=key, value=value)
