from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0904Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0904Result:
    if not key:
        raise ValueError("E_UNIT_0904_INVALID")
    if not value:
        raise ValueError("E_UNIT_0904_INVALID")
    return Unit0904Result(key=key, value=value)
