from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0720Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0720Result:
    if not key:
        raise ValueError("E_UNIT_0720_INVALID")
    if not value:
        raise ValueError("E_UNIT_0720_INVALID")
    return Unit0720Result(key=key, value=value)
