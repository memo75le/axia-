from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0108Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0108Result:
    if not key:
        raise ValueError("E_UNIT_0108_INVALID")
    if not value:
        raise ValueError("E_UNIT_0108_INVALID")
    return Unit0108Result(key=key, value=value)
