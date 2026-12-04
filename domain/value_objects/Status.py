from abc import ABC, abstractmethod

class Status(ABC):

    @abstractmethod
    def ready():
        raise NotImplementedError
    
    @abstractmethod
    def deliver():
        raise NotImplementedError

    @abstractmethod
    def cancel(self):
        raise NotImplementedError

class PendingStatus(Status):
    def __init__(self):
        self.value = 'PENDENTE'

    def ready(self, order):
        order.set_state(ReadyState())

    def deliver(self, order):
        raise Exception('O pedido ainda nao ta pronto')

    def cancel(self, order):
        order.set_state(CancelledStatus())

class CancelledStatus(Status):
    def __init__(self):
        self.value = 'CANCELADO'

    def ready(self, order):
        raise Exception('O pedido ja foi cancelado')

    def deliver(self, order):
        raise Exception('O pedido ja foi cancelado')

    def cancel(self, order):
        raise Exception('O pedido ja foi cancelado')

    

class DiliveredState(Status):
    def __init__(self):
        self.value = 'ENTREGUE'

    def ready(self, order):
        raise Exception('O pedido ja foi Entregue')

    def deliver(self, order):
        raise Exception('O pedido ja foi Entregue')

    def cancel(self, order):
        raise Exception('Nao pode cancelar um pedido entregue')

class ReadyState(Status):
    def __init__(self):
        self.value = 'PRONTO'

    def ready(self, order):
        raise Exception('O pedido ja esta pronto')

    def deliver(self, order):
        order.set_state(DiliveredState())

    def cancel(self, order):
        order.set_state(CancelledStatus())
