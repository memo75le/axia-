from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0981Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0981Result:
    if not key:
        raise ValueError("E_UNIT_0981_INVALID")
    if not value:
        raise ValueError("E_UNIT_0981_INVALID")
    return Unit0981Result(key=key, value=value)
