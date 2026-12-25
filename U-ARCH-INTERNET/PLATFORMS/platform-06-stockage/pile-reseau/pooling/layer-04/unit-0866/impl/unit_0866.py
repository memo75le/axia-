from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0866Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0866Result:
    if not key:
        raise ValueError("E_UNIT_0866_INVALID")
    if not value:
        raise ValueError("E_UNIT_0866_INVALID")
    return Unit0866Result(key=key, value=value)
