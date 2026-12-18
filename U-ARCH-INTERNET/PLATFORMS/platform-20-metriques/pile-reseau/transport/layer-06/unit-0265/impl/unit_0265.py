from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0265Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0265Result:
    if not key:
        raise ValueError("E_UNIT_0265_INVALID")
    if not value:
        raise ValueError("E_UNIT_0265_INVALID")
    return Unit0265Result(key=key, value=value)
