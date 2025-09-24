from abc import ABC, abstractmethod

class Pagamento(ABC):
    def __init__(self, valor: float):
        self.valor = valor

    @abstractmethod
    def processar_pagamento(self):
        pass


class PagamentoPix(Pagamento):
    def processar_pagamento(self):
        return f"Processando pagamento de R$ {self.valor:.2f} via Pix."


class PagamentoDinheiro(Pagamento):
    def processar_pagamento(self):
        return f"Processando pagamento de R$ {self.valor:.2f} em Dinheiro."
