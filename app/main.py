from flask import Flask, request
from slack_bolt.adapter.flask import SlackRequestHandler

from app.slack import bolt_app

flask_app = Flask(__name__)
handler = SlackRequestHandler(bolt_app)


@flask_app.route("/slack/events", methods=["POST"])
def slack_events():
    return handler.handle(request)


if __name__ == "__main__":
    flask_app.run(port=3000, debug=True)