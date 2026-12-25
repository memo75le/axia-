from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0411Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0411Result:
    if not key:
        raise ValueError("E_UNIT_0411_INVALID")
    if not value:
        raise ValueError("E_UNIT_0411_INVALID")
    return Unit0411Result(key=key, value=value)
