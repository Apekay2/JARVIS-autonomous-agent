"""Simple MQTT device controller stub.

The real implementation would use ``paho-mqtt`` to publish JSON payloads
to a broker. For the scaffold we provide a lightweight class that records
published topics/messages in memory so tests can verify behaviour without
requiring a running broker.
"""

from typing import List, Tuple

class MQTTController:
    def __init__(self):
        self.published: List[Tuple[str, dict]] = []

    def publish(self, topic: str, payload: dict) -> None:
        """Record a publish action.

        In production this would call ``client.publish(topic, json.dumps(payload))``.
        """
        self.published.append((topic, payload))

    def get_published(self) -> List[Tuple[str, dict]]:
        return self.published
