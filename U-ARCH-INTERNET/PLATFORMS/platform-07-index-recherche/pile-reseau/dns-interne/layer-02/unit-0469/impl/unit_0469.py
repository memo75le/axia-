from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0469Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0469Result:
    if not key:
        raise ValueError("E_UNIT_0469_INVALID")
    if not value:
        raise ValueError("E_UNIT_0469_INVALID")
    return Unit0469Result(key=key, value=value)
