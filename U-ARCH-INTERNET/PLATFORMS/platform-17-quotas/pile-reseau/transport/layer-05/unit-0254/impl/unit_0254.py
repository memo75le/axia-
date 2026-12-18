from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0254Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0254Result:
    if not key:
        raise ValueError("E_UNIT_0254_INVALID")
    if not value:
        raise ValueError("E_UNIT_0254_INVALID")
    return Unit0254Result(key=key, value=value)
