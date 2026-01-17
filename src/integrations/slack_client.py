from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
from src.core.config import get_settings

settings = get_settings()

class SlackClient:
    def __init__(self):
        self.client = WebClient(token=settings.slack_bot_token)

    def send_message(self, channel: str, text: str, blocks=None):
        """Send a message to a Slack channel."""
        try:
            response = self.client.chat_postMessage(
                channel=channel,
                text=text,
                blocks=blocks
            )
            return response
        except SlackApiError as e:
            print(f"Error sending message: {e.response['error']}")
            return None
