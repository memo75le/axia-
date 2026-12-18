from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0878Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0878Result:
    if not key:
        raise ValueError("E_UNIT_0878_INVALID")
    if not value:
        raise ValueError("E_UNIT_0878_INVALID")
    return Unit0878Result(key=key, value=value)
