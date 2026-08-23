"""
Notification Dispatcher Service
Handles in-app notifications, SMS, and email alerts.
"""
from typing import Optional
from sqlalchemy.orm import Session
from app.models.payment import Notification


class NotificationService:
    @staticmethod
    def send_notification(
        db: Session,
        user_id: str,
        title: str,
        message: str,
        channel: str = "IN_APP"
    ) -> Notification:
        notif = Notification(
            user_id=user_id,
            title=title,
            message=message,
            channel=channel,
            is_read=False
        )
        db.add(notif)
        db.commit()
        db.refresh(notif)
        return notif


notification_service = NotificationService()
