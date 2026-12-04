from dataclasses import dataclass
from model.stazione import Stazione


@dataclass
class Tratta:
    id : int
    stazione1 : Stazione
    stazione2 : Stazione
    anno : int

    def __str__(self):
        pass