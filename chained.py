from __future__ import annotations
from typing import Iterable, Callable

class Chained:
    def __init__(self, base: Iterable):
        self.base = base

    def __getattr__(self, name: str) -> Callable:
        # Checking if attribute exists and is callable
        if hasattr(self.base, name):
            if callable(getattr(self.base, name)):
                # Attribute returns method that executes itself and returns self for further use
                def ret(*args, **kwargs) -> Chained:
                    getattr(self.base, name)(*args, **kwargs)
                    return self
                return ret
            
        return NotImplemented
    
    def __str__(self) -> str:
        return str(self.base)