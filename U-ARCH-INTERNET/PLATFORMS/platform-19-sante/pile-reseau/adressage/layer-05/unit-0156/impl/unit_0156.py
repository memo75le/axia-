from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0156Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0156Result:
    if not key:
        raise ValueError("E_UNIT_0156_INVALID")
    if not value:
        raise ValueError("E_UNIT_0156_INVALID")
    return Unit0156Result(key=key, value=value)
