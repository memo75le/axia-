from dataclasses import dataclass

@dataclass(frozen=True)
class Unit0299Result:
    key: str
    value: str

def apply(key: str, value: str) -> Unit0299Result:
    if not key:
        raise ValueError("E_UNIT_0299_INVALID")
    if not value:
        raise ValueError("E_UNIT_0299_INVALID")
    return Unit0299Result(key=key, value=value)
