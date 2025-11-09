"""migrate test to test2

Revision ID: dd845a7ca2b4
Revises: 
Create Date: 2025-11-09 06:00:54.758517+08:00

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.orm import Session, DeclarativeBase



# revision identifiers, used by Alembic.
revision: str = 'dd845a7ca2b4'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


# ORM base
class Base(DeclarativeBase):
    pass

# 舊表：public.test
class Test(Base):
    __tablename__ = "test"
    id = sa.Column(sa.Integer, primary_key=True)
    name = sa.Column(sa.String)
    number = sa.Column(sa.Integer)
    date = sa.Column(sa.Date)
    category = sa.Column(sa.String)  # test2 不會用到


# 新表：public.test2
class Test2(Base):
    __tablename__ = "test2"
    id = sa.Column(sa.Integer, primary_key=True)
    name = sa.Column(sa.String)
    number = sa.Column(sa.Integer)
    date = sa.Column(sa.Date)


def upgrade() -> None:
    bind = op.get_bind()
    session = Session(bind)

    # 先建立 test2（最小的 table 定義）
    op.create_table(
        "test2",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("name", sa.String),
        sa.Column("number", sa.Integer),
        sa.Column("date", sa.Date)
    )

    # 搬資料
    rows = session.query(Test).all()
    for row in rows:
        session.add(Test2(id=row.id, name=row.name, number=row.number, date=row.date))

    session.commit()


def downgrade() -> None:
    op.drop_table("test2")