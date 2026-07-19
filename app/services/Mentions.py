import re
from app.models.Users import User
from app.models.Notifications import Notification
from app.schemas.Comments import CommentMention
from sqlalchemy.orm import Session
from app.models.Comments import Comment
from app.websocket.connection_manager import manager


def extract_mentions(content: str):

    mentions = re.findall(
        r'@(\w+)',
        content
    )

    return mentions


def save_mentions(comment_id: int, mentions, db: Session):

    for username in mentions:

        user = (
            db.query(User)
            .filter(User.username == username)
            .first()
        )

        if user:

            mention = CommentMention(
                comment_id=comment_id,
                user_id=user.id
            )

            db.add(mention)

