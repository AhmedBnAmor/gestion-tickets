from __future__ import annotations

from typing import List, Optional

from sqlalchemy.orm import Session

from app.core.enums import TicketStatus
from app.models.ticket_model import Ticket
from app.schemas.schemas import TicketCreate, TicketUpdate


def open_ticket(db: Session, ticket_in: TicketCreate) -> Ticket:
    ticket = Ticket(
        title=ticket_in.title,
        description=ticket_in.description,
        status=TicketStatus(ticket_in.status.value),
    )
    db.add(ticket)
    db.commit()
    db.refresh(ticket)
    return ticket


def get_all_tickets(db: Session) -> List[Ticket]:
    return db.query(Ticket).order_by(Ticket.id.asc()).all()


def get_ticket_by_id(db: Session, ticket_id: int) -> Optional[Ticket]:
    return db.query(Ticket).filter(Ticket.id == ticket_id).first()


def update_ticket(db: Session, ticket: Ticket, ticket_in: TicketUpdate) -> Ticket:
    if ticket_in.title is not None:
        ticket.title = ticket_in.title
    if ticket_in.description is not None:
        ticket.description = ticket_in.description
    if ticket_in.status is not None:
        ticket.status = TicketStatus(ticket_in.status.value)
    db.commit()
    db.refresh(ticket)
    return ticket


def close_ticket(db: Session, ticket: Ticket) -> Ticket:
    ticket.status = TicketStatus.CLOSED
    db.commit()
    db.refresh(ticket)
    return ticket
