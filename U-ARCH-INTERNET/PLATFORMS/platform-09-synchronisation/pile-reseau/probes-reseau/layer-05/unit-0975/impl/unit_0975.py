from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0975Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0975Result:
    if not key:
        raise ValueError("E_UNIT_0975_INVALID")
    if not value:
        raise ValueError("E_UNIT_0975_INVALID")
    return Unit0975Result(key=key, value=value)
