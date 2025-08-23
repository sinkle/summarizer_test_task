from tortoise import fields
from tortoise.models import Model

from src.enums import RoleEnum


class Conversation(Model):
    id = fields.IntField(pk=True)
    title = fields.CharField(max_length=200)
    created_at = fields.DatetimeField(auto_now_add=True)


class Message(Model):
    id = fields.IntField(pk=True)
    conversation: fields.ForeignKeyRelation[Conversation] = fields.ForeignKeyField(
        "models.Conversation", related_name="messages", on_delete=fields.CASCADE
    )
    role = fields.CharEnumField(RoleEnum)
    content = fields.TextField()
    created_at = fields.DatetimeField(auto_now_add=True)
    moderated = fields.BooleanField(default=True)


class Summary(Model):
    id = fields.IntField(pk=True)
    conversation: fields.OneToOneRelation[Conversation] = fields.OneToOneField(
        "models.Conversation", related_name="summary", on_delete=fields.CASCADE
    )
    text = fields.TextField()
    created_at = fields.DatetimeField(auto_now_add=True)
    updated_at = fields.DatetimeField(auto_now=True)
