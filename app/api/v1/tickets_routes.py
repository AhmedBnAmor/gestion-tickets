from __future__ import annotations

from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.enums import TicketStatus
from app.dao.ticket_dao import open_ticket, get_all_tickets, get_ticket_by_id, update_ticket, close_ticket
from app.db.database import get_db
from app.schemas.schemas import TicketOut, TicketCreate, TicketUpdate

NOT_FOUND_MSG = "Ticket not found"

router = APIRouter(prefix="/tickets", tags=["tickets"])


@router.post("/", response_model=TicketOut, status_code=status.HTTP_201_CREATED)
def ticket_create(ticket_in: TicketCreate, db: Session = Depends(get_db)):
    return open_ticket(db, ticket_in)


@router.get("/", response_model=List[TicketOut])
def list_all_tickets(db: Session = Depends(get_db)):
    return get_all_tickets(db)


@router.get("/{ticket_id}", response_model=TicketOut)
def get_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket = get_ticket_by_id(db, ticket_id)
    if not ticket:
        raise HTTPException(status_code=404, detail=NOT_FOUND_MSG)
    return ticket


@router.put("/{ticket_id}", response_model=TicketOut)
def ticket_update(ticket_id: int, ticket_in: TicketUpdate, db: Session = Depends(get_db)):
    ticket = get_ticket_by_id(db, ticket_id)
    if not ticket:
        raise HTTPException(status_code=404, detail=NOT_FOUND_MSG)
    return update_ticket(db, ticket, ticket_in)


@router.patch("/{ticket_id}/close", response_model=TicketOut)
def ticket_close(ticket_id: int, db: Session = Depends(get_db)):
    ticket = get_ticket_by_id(db, ticket_id)
    if not ticket:
        raise HTTPException(status_code=404, detail=NOT_FOUND_MSG)
    if ticket.status == TicketStatus.CLOSED:
        # Return a message maybe ? (ticket already closed)
        return ticket
    return close_ticket(db, ticket)
