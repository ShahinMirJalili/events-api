from flask import Flask, Response, jsonify, request

from storage import EventStore


def create_app() -> Flask:
    app = Flask(__name__)
    store = EventStore()

    @app.get("/")
    def health() -> Response:
        return jsonify({"status": "ok", "service": "events-api"})

    @app.get("/events")
    def list_events() -> Response:
        return jsonify(store.all())

    @app.post("/events")
    def create_event():
        data = request.get_json(silent=True) or {}
        title = data.get("title")
        date = data.get("date")
        if not title or not date:
            return jsonify({"error": "title and date are required"}), 400
        event = store.add(title, date, data.get("location", ""))
        return jsonify(event), 201

    @app.get("/events/<int:event_id>")
    def get_event(event_id: int):
        event = store.get(event_id)
        if event is None:
            return jsonify({"error": "event not found"}), 404
        return jsonify(event)

    @app.put("/events/<int:event_id>")
    def update_event(event_id: int):
        data = request.get_json(silent=True) or {}
        event = store.update(event_id, data)
        if event is None:
            return jsonify({"error": "event not found"}), 404
        return jsonify(event)

    @app.delete("/events/<int:event_id>")
    def delete_event(event_id: int):
        if not store.delete(event_id):
            return jsonify({"error": "event not found"}), 404
        return "", 204

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
