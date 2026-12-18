from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0179Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0179Result:
    if not key:
        raise ValueError("E_UNIT_0179_INVALID")
    if not value:
        raise ValueError("E_UNIT_0179_INVALID")
    return Unit0179Result(key=key, value=value)
