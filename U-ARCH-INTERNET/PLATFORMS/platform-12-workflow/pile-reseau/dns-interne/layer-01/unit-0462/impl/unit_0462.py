from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0462Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0462Result:
    if not key:
        raise ValueError("E_UNIT_0462_INVALID")
    if not value:
        raise ValueError("E_UNIT_0462_INVALID")
    return Unit0462Result(key=key, value=value)
