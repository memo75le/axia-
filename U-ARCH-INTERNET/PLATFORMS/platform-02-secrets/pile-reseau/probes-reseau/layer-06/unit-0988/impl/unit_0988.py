from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0988Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0988Result:
    if not key:
        raise ValueError("E_UNIT_0988_INVALID")
    if not value:
        raise ValueError("E_UNIT_0988_INVALID")
    return Unit0988Result(key=key, value=value)
