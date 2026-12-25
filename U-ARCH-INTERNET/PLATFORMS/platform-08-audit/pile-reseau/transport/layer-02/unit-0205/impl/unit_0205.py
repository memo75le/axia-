from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0205Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0205Result:
    if not key:
        raise ValueError("E_UNIT_0205_INVALID")
    if not value:
        raise ValueError("E_UNIT_0205_INVALID")
    return Unit0205Result(key=key, value=value)
