from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0777Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0777Result:
    if not key:
        raise ValueError("E_UNIT_0777_INVALID")
    if not value:
        raise ValueError("E_UNIT_0777_INVALID")
    return Unit0777Result(key=key, value=value)
