from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Server is running", 200


@app.route("/join", methods=["GET"])
def join():

    # cron warmup request
    if not request.args:
        return jsonify({
            "status": "alive",
            "message": "Warmup OK"
        }), 200

    tc = request.args.get("tc")
    emote_id = request.args.get("emote_id")

    if not tc or not emote_id:
        return jsonify({
            "status": "error",
            "message": "Missing tc or emote_id"
        }), 400

    return jsonify({
        "status": "success",
        "tc": tc,
        "emote": emote_id
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)