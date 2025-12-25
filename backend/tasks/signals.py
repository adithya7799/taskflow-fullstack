from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Task
from activity.models import ActivityLog


@receiver(post_save, sender=Task)
def log_task_activity(sender, instance, created, **kwargs):
    if created:
        action = "Task created"
    elif instance.is_deleted:
        action = "Task soft deleted"
    else:
        action = "Task updated"

    ActivityLog.objects.create(
        user=instance.created_by,
        action=action,
        entity="Task",
        entity_id=instance.id
    )
