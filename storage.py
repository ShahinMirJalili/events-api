from typing import Any


class EventStore:
    def __init__(self) -> None:
        self._events: dict[int, dict[str, Any]] = {}
        self._next_id: int = 1

    def all(self) -> list[dict[str, Any]]:
        return list(self._events.values())

    def get(self, event_id: int) -> dict[str, Any] | None:
        return self._events.get(event_id)

    def add(self, title: str, date: str, location: str = "") -> dict[str, Any]:
        event = {
            "id": self._next_id,
            "title": title,
            "date": date,
            "location": location,
        }
        self._events[self._next_id] = event
        self._next_id += 1
        return event

    def update(self, event_id: int, fields: dict[str, Any]) -> dict[str, Any] | None:
        event = self._events.get(event_id)
        if event is None:
            return None
        for key in ("title", "date", "location"):
            if key in fields:
                event[key] = fields[key]
        return event

    def delete(self, event_id: int) -> bool:
        return self._events.pop(event_id, None) is not None
