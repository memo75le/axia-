from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0044Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0044Result:
    if not key:
        raise ValueError("E_UNIT_0044_INVALID")
    if not value:
        raise ValueError("E_UNIT_0044_INVALID")
    return Unit0044Result(key=key, value=value)
