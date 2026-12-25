from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0929Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0929Result:
    if not key:
        raise ValueError("E_UNIT_0929_INVALID")
    if not value:
        raise ValueError("E_UNIT_0929_INVALID")
    return Unit0929Result(key=key, value=value)
