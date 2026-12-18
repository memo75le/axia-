from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0403Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0403Result:
    if not key:
        raise ValueError("E_UNIT_0403_INVALID")
    if not value:
        raise ValueError("E_UNIT_0403_INVALID")
    return Unit0403Result(key=key, value=value)
