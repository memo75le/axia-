from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0742Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0742Result:
    if not key:
        raise ValueError("E_UNIT_0742_INVALID")
    if not value:
        raise ValueError("E_UNIT_0742_INVALID")
    return Unit0742Result(key=key, value=value)
