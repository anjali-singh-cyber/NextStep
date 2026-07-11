from dotenv import load_dotenv
from slack_bolt import App
import os

from app.services.opportunities import get_opportunities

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
        respond(
            "⚠️ Please provide a search query.\n\n"
            "Example:\n"
            "`/nextstep software engineer intern`"
        )
        return

    try:
        opportunities = get_opportunities(query)
    except Exception as e:
        respond(f"❌ Failed to fetch opportunities.\n\n{e}")
        return

    if not opportunities:
        respond(f"❌ No opportunities found for *{query}*.")
        return

    message = f"🔍 *Top opportunities for:* `{query}`\n\n"

    for job in opportunities[:5]:
        message += (
            f"🏢 *{job['company']}*\n"
            f"💼 {job['role']}\n"
            f"📍 {job['location']}\n"
            f"🔗 {job['apply_link']}\n\n"
        )

    respond(message)