import json

def parse_media_stream(message: str) -> dict:
    """Parse incoming Twilio media stream WebSocket messages."""
    try:
        data = json.loads(message)
        return data
    except Exception:
        return {}
