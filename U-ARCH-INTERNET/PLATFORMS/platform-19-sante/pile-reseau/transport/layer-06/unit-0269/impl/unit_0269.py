from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0269Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0269Result:
    if not key:
        raise ValueError("E_UNIT_0269_INVALID")
    if not value:
        raise ValueError("E_UNIT_0269_INVALID")
    return Unit0269Result(key=key, value=value)
