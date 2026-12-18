from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0794Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0794Result:
    if not key:
        raise ValueError("E_UNIT_0794_INVALID")
    if not value:
        raise ValueError("E_UNIT_0794_INVALID")
    return Unit0794Result(key=key, value=value)
