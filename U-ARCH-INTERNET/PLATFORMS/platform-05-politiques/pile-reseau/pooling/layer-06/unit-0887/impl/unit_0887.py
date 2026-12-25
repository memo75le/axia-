from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0887Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0887Result:
    if not key:
        raise ValueError("E_UNIT_0887_INVALID")
    if not value:
        raise ValueError("E_UNIT_0887_INVALID")
    return Unit0887Result(key=key, value=value)
