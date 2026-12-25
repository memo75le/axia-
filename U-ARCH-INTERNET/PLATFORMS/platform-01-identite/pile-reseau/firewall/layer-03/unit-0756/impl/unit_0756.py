from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0756Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0756Result:
    if not key:
        raise ValueError("E_UNIT_0756_INVALID")
    if not value:
        raise ValueError("E_UNIT_0756_INVALID")
    return Unit0756Result(key=key, value=value)
