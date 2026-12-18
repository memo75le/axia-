from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0523Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0523Result:
    if not key:
        raise ValueError("E_UNIT_0523_INVALID")
    if not value:
        raise ValueError("E_UNIT_0523_INVALID")
    return Unit0523Result(key=key, value=value)
