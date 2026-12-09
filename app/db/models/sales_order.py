from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    Numeric,
    String,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class SalesOrder(Base):
    __tablename__ = "sales_orders"

    __table_args__ = (
    CheckConstraint(
        "status IN ('DRAFT', 'CONFIRMED', 'DISPATCHED', 'CANCELLED')",
        name="ck_sales_order_status",
    ),
    Index("ix_sales_status_created", "status", "created_at"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    customer_id: Mapped[int] = mapped_column(
        ForeignKey("customers.id"), nullable=False
    )

    warehouse_id: Mapped[int] = mapped_column(
        ForeignKey("warehouses.id"), nullable=False
    )

    status: Mapped[str] = mapped_column(
        String(30), default="DRAFT", nullable=False
    )

    created_by: Mapped[int] = mapped_column(
        ForeignKey("users.id"), nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=func.utc_timestamp(),
        nullable=False,
    )


class SalesOrderItem(Base):
    __tablename__ = "sales_order_items"

    __table_args__ = (
        CheckConstraint("quantity > 0", name="ck_sales_qty_positive"),
        CheckConstraint("unit_price >= 0", name="ck_sales_price_nonnegative"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    order_id: Mapped[int] = mapped_column(
        ForeignKey("sales_orders.id"), nullable=False
    )

    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id"), nullable=False
    )

    quantity: Mapped[int] = mapped_column(Integer, nullable=False)

    # Store the selling price at the time the order is created.
    unit_price: Mapped[Decimal] = mapped_column(
        Numeric(12, 2), nullable=False
    )



