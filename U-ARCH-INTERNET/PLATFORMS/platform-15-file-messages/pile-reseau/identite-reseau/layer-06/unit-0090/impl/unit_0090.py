from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0090Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0090Result:
    if not key:
        raise ValueError("E_UNIT_0090_INVALID")
    if not value:
        raise ValueError("E_UNIT_0090_INVALID")
    return Unit0090Result(key=key, value=value)
