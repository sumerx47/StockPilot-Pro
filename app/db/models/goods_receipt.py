from datetime import datetime

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Integer,
    String,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class GoodsReceipt(Base):
    __tablename__ = "goods_receipts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    purchase_order_id: Mapped[int] = mapped_column(
        ForeignKey("purchase_orders.id"), nullable=False
    )

    received_by: Mapped[int] = mapped_column(
        ForeignKey("users.id"), nullable=False
    )

    received_at: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=func.utc_timestamp(),
        nullable=False,
    )

    reference: Mapped[str | None] = mapped_column(
        String(100), nullable=True
    )


class GoodsReceiptItem(Base):
    __tablename__ = "goods_receipt_items"

    __table_args__ = (
        CheckConstraint(
            "qty_received > 0",
            name="ck_receipt_qty_positive",
        ),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    receipt_id: Mapped[int] = mapped_column(
        ForeignKey("goods_receipts.id"), nullable=False
    )

    po_item_id: Mapped[int] = mapped_column(
        ForeignKey("purchase_order_items.id"), nullable=False
    )

    qty_received: Mapped[int] = mapped_column(Integer, nullable=False)