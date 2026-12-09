from datetime import datetime

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class StockMovement(Base):
    __tablename__ = "stock_movements"

    __table_args__ = (
    CheckConstraint("quantity > 0", name="ck_movement_quantity_positive"),
    CheckConstraint(
        "movement_type IN ('IN', 'OUT', 'ADJUST_IN', 'ADJUST_OUT')",
        name="ck_movement_type",
    ),
    Index(
        "ix_movement_warehouse_product_created",
        "warehouse_id",
        "product_id",
        "created_at",
    ),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    warehouse_id: Mapped[int] = mapped_column(
        ForeignKey("warehouses.id"), nullable=False
    )

    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id"), nullable=False
    )

    movement_type: Mapped[str] = mapped_column(String(20), nullable=False)
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)

    ref_type: Mapped[str | None] = mapped_column(String(30), nullable=True)
    ref_id: Mapped[int | None] = mapped_column(Integer, nullable=True)

    actor_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"), nullable=False
    )

    reason: Mapped[str | None] = mapped_column(Text, nullable=True)

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=func.utc_timestamp(),
        nullable=False,
    )
    
