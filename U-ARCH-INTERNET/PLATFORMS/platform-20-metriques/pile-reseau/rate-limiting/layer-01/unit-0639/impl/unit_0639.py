from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0639Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0639Result:
    if not key:
        raise ValueError("E_UNIT_0639_INVALID")
    if not value:
        raise ValueError("E_UNIT_0639_INVALID")
    return Unit0639Result(key=key, value=value)
