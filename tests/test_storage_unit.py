from storage import EventStore


def test_add_assigns_incrementing_ids() -> None:
    store = EventStore()
    first = store.add("Konzert", "2026-08-01")
    second = store.add("Meetup", "2026-08-02")
    assert first["id"] == 1
    assert second["id"] == 2


def test_add_stores_all_fields() -> None:
    store = EventStore()
    event = store.add("Konzert", "2026-08-01", "Berlin")
    assert event == {
        "id": 1,
        "title": "Konzert",
        "date": "2026-08-01",
        "location": "Berlin",
    }


def test_get_returns_none_for_unknown_id() -> None:
    store = EventStore()
    assert store.get(99) is None


def test_all_returns_every_event() -> None:
    store = EventStore()
    store.add("A", "2026-01-01")
    store.add("B", "2026-01-02")
    assert len(store.all()) == 2


def test_update_changes_only_given_fields() -> None:
    store = EventStore()
    store.add("Konzert", "2026-08-01", "Berlin")
    updated = store.update(1, {"location": "Hamburg"})
    assert updated is not None
    assert updated["location"] == "Hamburg"
    assert updated["title"] == "Konzert"


def test_update_unknown_id_returns_none() -> None:
    store = EventStore()
    assert store.update(42, {"title": "X"}) is None


def test_delete_removes_event() -> None:
    store = EventStore()
    store.add("Konzert", "2026-08-01")
    assert store.delete(1) is True
    assert store.get(1) is None


def test_delete_unknown_id_returns_false() -> None:
    store = EventStore()
    assert store.delete(7) is False
