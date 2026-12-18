from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0189Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0189Result:
    if not key:
        raise ValueError("E_UNIT_0189_INVALID")
    if not value:
        raise ValueError("E_UNIT_0189_INVALID")
    return Unit0189Result(key=key, value=value)
