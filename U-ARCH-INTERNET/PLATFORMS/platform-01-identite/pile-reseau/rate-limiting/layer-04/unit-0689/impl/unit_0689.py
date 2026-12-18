from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0689Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0689Result:
    if not key:
        raise ValueError("E_UNIT_0689_INVALID")
    if not value:
        raise ValueError("E_UNIT_0689_INVALID")
    return Unit0689Result(key=key, value=value)
