from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0795Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0795Result:
    if not key:
        raise ValueError("E_UNIT_0795_INVALID")
    if not value:
        raise ValueError("E_UNIT_0795_INVALID")
    return Unit0795Result(key=key, value=value)
