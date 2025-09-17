from channels.generic.websocket import AsyncWebsocketConsumer
import json
from django.utils import timezone
from asgiref.sync import sync_to_async
from .models import Message


class ChatConsumer(AsyncWebsocketConsumer):
	async def connect(self):
		self.room_name = "global"
		self.room_group_name = f"chat_{self.room_name}"
		await self.channel_layer.group_add(self.room_group_name, self.channel_name)
		await self.accept()

	async def disconnect(self, close_code):
		await self.channel_layer.group_discard(self.room_group_name, self.channel_name)

	@sync_to_async
	def _save_message(self, content: str) -> str:
		user = getattr(self.scope, "user", None)
		is_auth = getattr(user, "is_authenticated", False)
		msg = Message.objects.create(
			room=self.room_name,
			user=user if is_auth else None,
			content=content,
			timestamp=timezone.now(),
		)
		prefix = f"@{user.username}: " if is_auth else ""
		return prefix + msg.content

	async def receive(self, text_data=None, bytes_data=None):
		if text_data:
			data = json.loads(text_data)
			client_text = data.get("message", "").strip()
			if client_text:
				formatted = await self._save_message(client_text)
				await self.channel_layer.group_send(
					self.room_group_name,
					{"type": "chat.message", "message": formatted},
				)

	async def chat_message(self, event):
		await self.send(text_data=json.dumps({"message": event["message"]}))
