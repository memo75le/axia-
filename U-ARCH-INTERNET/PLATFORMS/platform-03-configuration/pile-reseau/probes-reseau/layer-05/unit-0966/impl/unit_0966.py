from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0966Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0966Result:
    if not key:
        raise ValueError("E_UNIT_0966_INVALID")
    if not value:
        raise ValueError("E_UNIT_0966_INVALID")
    return Unit0966Result(key=key, value=value)
