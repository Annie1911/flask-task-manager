from flask import request, jsonify

tasks = []
next_task = 1


def register_routes(app):

    @app.route("/tasks", methods=["GET"])
    def all_tasks():
        return jsonify(tasks), 200


    @app.route("/tasks", methods=["POST"])
    def create_task():
        global next_task

        data = request.json

        if not data:
            return jsonify({
                "error": "Aucune donnée reçue"
            }), 400

        if data.get("title") is None:
            return jsonify({
                "error": "Le champ title est obligatoire"
            }), 400

        new_task = {
            "id": next_task,
            "title": data["title"],
            "description": data.get("description", ""),
            "done": False
        }

        tasks.append(new_task)

        next_task += 1

        return jsonify(new_task), 201


    @app.route("/tasks/<int:task_id>", methods=["GET"])
    def get_task(task_id):

        task = next(
            (task for task in tasks if task["id"] == task_id),
            None
        )

        if task is None:
            return jsonify({
                "error": "Tâche introuvable"
            }), 404

        return jsonify(task), 200


    @app.route("/tasks/<int:task_id>", methods=["PUT"])
    def update_task(task_id):

        task = next(
            (task for task in tasks if task["id"] == task_id),
            None
        )

        if task is None:
            return jsonify({
                "error": "Tâche introuvable"
            }), 404

        data = request.json

        if not data:
            return jsonify({
                "error": "Aucune donnée reçue"
            }), 400

        task["title"] = data.get("title", task["title"])
        task["description"] = data.get(
            "description",
            task["description"]
        )

        task["done"] = data.get("done", task["done"])

        return jsonify(task), 200


    @app.route("/tasks/<int:task_id>", methods=["DELETE"])
    def delete_task(task_id):

        task = next(
            (task for task in tasks if task["id"] == task_id),
            None
        )

        if task is None:
            return jsonify({
                "error": "Tâche introuvable"
            }), 404

        tasks.remove(task)

        return jsonify({
            "message": "Tâche supprimée avec succès"
        }), 200