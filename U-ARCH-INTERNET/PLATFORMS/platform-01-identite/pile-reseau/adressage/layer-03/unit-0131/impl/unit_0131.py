from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0131Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0131Result:
    if not key:
        raise ValueError("E_UNIT_0131_INVALID")
    if not value:
        raise ValueError("E_UNIT_0131_INVALID")
    return Unit0131Result(key=key, value=value)
