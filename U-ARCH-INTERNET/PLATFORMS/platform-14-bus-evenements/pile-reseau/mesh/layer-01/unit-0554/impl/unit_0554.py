from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0554Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0554Result:
    if not key:
        raise ValueError("E_UNIT_0554_INVALID")
    if not value:
        raise ValueError("E_UNIT_0554_INVALID")
    return Unit0554Result(key=key, value=value)
