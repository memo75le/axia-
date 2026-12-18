from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0546Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0546Result:
    if not key:
        raise ValueError("E_UNIT_0546_INVALID")
    if not value:
        raise ValueError("E_UNIT_0546_INVALID")
    return Unit0546Result(key=key, value=value)
