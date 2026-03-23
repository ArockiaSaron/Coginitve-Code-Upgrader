from app.models.notification import Notification


def create_notification(db, user_id: str, message: str, type_: str):
    n = Notification(user_id=user_id, message=message, type=type_)
    db.add(n)
    db.commit()