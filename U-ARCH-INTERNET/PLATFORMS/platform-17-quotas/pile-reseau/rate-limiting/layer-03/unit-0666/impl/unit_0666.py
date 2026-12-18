from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0666Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0666Result:
    if not key:
        raise ValueError("E_UNIT_0666_INVALID")
    if not value:
        raise ValueError("E_UNIT_0666_INVALID")
    return Unit0666Result(key=key, value=value)
