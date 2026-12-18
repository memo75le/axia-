from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0166Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0166Result:
    if not key:
        raise ValueError("E_UNIT_0166_INVALID")
    if not value:
        raise ValueError("E_UNIT_0166_INVALID")
    return Unit0166Result(key=key, value=value)
