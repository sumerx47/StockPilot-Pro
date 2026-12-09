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


class PurchaseOrder(Base):
    __tablename__ = "purchase_orders"

    __table_args__ = (
    CheckConstraint(
        "status IN ('DRAFT', 'SUBMITTED', "
        "'PARTIALLY_RECEIVED', 'RECEIVED', 'CANCELLED')",
        name="ck_purchase_order_status",
    ),
    Index("ix_po_status_created", "status", "created_at"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    supplier_id: Mapped[int] = mapped_column(
        ForeignKey("suppliers.id"), nullable=False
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


class PurchaseOrderItem(Base):
    __tablename__ = "purchase_order_items"

    __table_args__ = (
        CheckConstraint("qty_ordered > 0", name="ck_po_qty_ordered_positive"),
        CheckConstraint("qty_received >= 0", name="ck_po_qty_received_nonnegative"),
        CheckConstraint(
            "qty_received <= qty_ordered",
            name="ck_po_received_lte_ordered",
        ),
        CheckConstraint("unit_cost >= 0", name="ck_po_unit_cost_nonnegative"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    purchase_order_id: Mapped[int] = mapped_column(
        ForeignKey("purchase_orders.id"), nullable=False
    )

    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id"), nullable=False
    )

    qty_ordered: Mapped[int] = mapped_column(Integer, nullable=False)
    qty_received: Mapped[int] = mapped_column(
        Integer, default=0, nullable=False
    )

    unit_cost: Mapped[Decimal] = mapped_column(
        Numeric(12, 2), nullable=False
    )

Index("ix_po_status_created", "status", "created_at"),