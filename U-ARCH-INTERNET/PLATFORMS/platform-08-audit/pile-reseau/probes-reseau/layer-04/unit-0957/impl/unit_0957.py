from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0957Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0957Result:
    if not key:
        raise ValueError("E_UNIT_0957_INVALID")
    if not value:
        raise ValueError("E_UNIT_0957_INVALID")
    return Unit0957Result(key=key, value=value)
