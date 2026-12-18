from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0383Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0383Result:
    if not key:
        raise ValueError("E_UNIT_0383_INVALID")
    if not value:
        raise ValueError("E_UNIT_0383_INVALID")
    return Unit0383Result(key=key, value=value)
