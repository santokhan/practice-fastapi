from sqlalchemy import Column, Integer, ForeignKey, String
from sqlalchemy.orm import relationship, Mapped
from app.db.config import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, nullable=False)

    created_disenrollments: Mapped[list["Disenrollment"]] = relationship(
        "Disenrollment", backref="creator", foreign_keys="Disenrollment.creator_id"
    )
    supervised_disenrollments: Mapped[list["Disenrollment"]] = relationship(
        "Disenrollment", backref="supervisor", foreign_keys="Disenrollment.supervisor_id"
    )


class Disenrollment(Base):
    __tablename__ = "disenrollment"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    supervisor_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    creator_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"))
