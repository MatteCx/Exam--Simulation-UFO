from dataclasses import dataclass


@dataclass
class State:
    id: str
    nome: str
    lat: float
    lng: float

def __str__(self):
    return f'{self.id} {self.nome} {self.lat} {self.lng}'

def __repr__(self):
    return f'{self.id} {self.nome} {self.lat} {self.lng}'