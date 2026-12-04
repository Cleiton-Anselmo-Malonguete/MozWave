from datalayer.sql.base import Base
from sqlalchemy import String ,Column,DateTime, ForeignKey
from datalayer.sql.models.order_item_model import OrderItemModel
from sqlalchemy.orm import relationship
from domain.value_objects.Status import PendingStatus, DiliveredState, ReadyState, CancelledStatus

from domain.entities.Order import Order


class OrderModel(Base):
    __tablename__ = 'orders'
    id = Column(String, primary_key=True)
    customer_id = Column(String, ForeignKey('users.id'))
    customer_number = Column(String, nullable=False)
    created_at = Column(DateTime, nullable=False)
    status = Column(String(50), nullable=False)
    items = relationship('OrderItemModel', cascade='all, delete')

    def to_domain(self):
        status = None
        if self.status == "PENDENTE":
            status = PendingStatus()

        elif self.status == "ENTREGUE":
            status = DiliveredState()

        if self.status == "PRONTO":
            status = ReadyState()

        if self.status == "CANCELADO":
            status = CancelledStatus()
            
        return Order(
            id=self.id,
            customer_id=self.customer_id,
            customer_number=self.customer_number,
            created_at=self.created_at,
            status = status,
            items=self.items
        )