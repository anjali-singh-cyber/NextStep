from dotenv import load_dotenv
from slack_bolt import App
import os

from app.rts import get_opportunities

load_dotenv()

bolt_app = App(
    token=os.environ["SLACK_BOT_TOKEN"],
    signing_secret=os.environ["SLACK_SIGNING_SECRET"],
)

@bolt_app.command("/nextstep")
def nextstep_command(ack, command, respond):
    ack()

    query = command.get("text", "").strip()

    if not query:
        respond("Usage: `/nextstep <role>`\nExample: `/nextstep software engineer intern`")
        return

    opportunities = get_opportunities(query)

    message = f"🔍 Top opportunities for *{query}*\n\n"

    for job in opportunities:
        message += f"• *{job['company']}* — {job['role']}\n"

    respond(message)