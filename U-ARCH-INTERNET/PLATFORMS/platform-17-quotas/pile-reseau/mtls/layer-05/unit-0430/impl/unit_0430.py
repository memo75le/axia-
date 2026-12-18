from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0430Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0430Result:
    if not key:
        raise ValueError("E_UNIT_0430_INVALID")
    if not value:
        raise ValueError("E_UNIT_0430_INVALID")
    return Unit0430Result(key=key, value=value)
