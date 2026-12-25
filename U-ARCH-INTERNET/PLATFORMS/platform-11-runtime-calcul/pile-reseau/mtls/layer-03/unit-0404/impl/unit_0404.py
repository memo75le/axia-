from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0404Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0404Result:
    if not key:
        raise ValueError("E_UNIT_0404_INVALID")
    if not value:
        raise ValueError("E_UNIT_0404_INVALID")
    return Unit0404Result(key=key, value=value)
