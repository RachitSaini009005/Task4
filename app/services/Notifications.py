from app.models.Users import User
from app.models.Notifications import Notification
def create_notifications(task_id: int, mentions, db: Session):

    for username in mentions:

        user = (
            db.query(User)
            .filter(User.username == username)
            .first()
        )

        if user:

            notification = Notification(
                user_id=user.id,
                message=f"You were mentioned in Task {task_id}"
            )

            db.add(notification)