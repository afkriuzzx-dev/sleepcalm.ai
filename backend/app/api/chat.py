from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.security import get_current_user
from app.db.session import get_db
from app.models.schemas import ChatMessageIn, ChatResponse, SafetyFlag
from app.models.tables import ConversationMessage, SleepProfile, User
from app.services.safety import assess_safety
from app.services.coach import build_rule_based_reply
from app.services.i18n import t
from app.services.llm import generate_with_openai
from app.services.tickets import create_ticket

router = APIRouter(prefix="/api/chat", tags=["chat"])


@router.post("", response_model=ChatResponse)
async def chat(payload: ChatMessageIn, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    db.add(ConversationMessage(user_id=user.id, role="user", content=payload.message, language=payload.language))
    db.commit()

    safety = assess_safety(payload.message)
    profile = db.query(SleepProfile).filter(SleepProfile.user_id == user.id).first()
    tools = ["safety_guard"]
    suggested = []

    if safety.level == "high":
        ticket = create_ticket(db, user, severity="high", summary=payload.message[:1000])
        reply = f"{t(payload.language, 'urgent')} {t(payload.language, 'handoff_created')} Ticket #{ticket.id}."
        tools += ["human_handoff", "urgent_escalation"]
        suggested = ["contact_emergency_support", "reach_trusted_person"]
    else:
        context = f"User issue: {getattr(profile, 'issue_type', 'unknown')}; language={payload.language}"
        llm_reply = None
        try:
            llm_reply = await generate_with_openai(payload.message, context)
        except Exception:
            llm_reply = None
        if llm_reply:
            reply = llm_reply
            tools.append("llm")
        else:
            reply, actions = build_rule_based_reply(payload.message, profile, payload.language)
            suggested = actions
            tools.append("rule_based_coach")
        if safety.level == "medium":
            create_ticket(db, user, severity="medium", summary=payload.message[:1000])
            suggested.append("therapist_followup")

    db.add(ConversationMessage(user_id=user.id, role="assistant", content=reply, language=payload.language))
    db.commit()

    return ChatResponse(
        reply=reply,
        safety=SafetyFlag(level=safety.level, reasons=safety.reasons, requires_human_help=safety.requires_human_help),
        tools_used=tools,
        suggested_actions=suggested,
    )
