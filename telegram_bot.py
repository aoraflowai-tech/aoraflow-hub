#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""AoraFlow Telegram Bot v2 — stdlib only, continuous long polling.

Governance:
- TELEGRAM_BOT_TOKEN is read from env only. Never printed, logged, or stored in files.
- Channel publishing is available via --announce but is NOT automatic by default.
- --selftest verifies facts (bot / channel / post permission) without sending any message.
- Per-button UTM tracking; optional PostHog capture, never blocking.
- Default mode: continuous polling with no timeout (--once for short tests only).

Run:
  TELEGRAM_BOT_TOKEN=xxx python3 telegram_bot.py                # continuous polling
  TELEGRAM_BOT_TOKEN=xxx python3 telegram_bot.py --selftest     # fact check, no messages
  TELEGRAM_BOT_TOKEN=xxx python3 telegram_bot.py --announce "post text"
  TELEGRAM_BOT_TOKEN=xxx python3 telegram_bot.py --once         # single cycle then exit

Supported commands: /start /about /projects /products /services /affiliate /free /support
The official command menu is registered automatically via setMyCommands at every boot.
"""
import json
import os
import sys
import time
import urllib.parse
import urllib.request

API = "https://api.telegram.org/bot"

# Approved accounts (from the owner; no new bot is created)
CHANNEL = "@AoraFlowAI"  # public channel — posting requires Admin with Post Messages

LAUNCH = "https://aoraflowai-tech.github.io/aoraflow-hub/campaigns/creativecornerla/"
SHOP = "https://ko-fi.com/creativecornerla/shop"
KOFI = "https://ko-fi.com/creativecornerla"
PARTNERS = "https://aoraflowai-tech.github.io/aoraflow-hub/partners.html"

# Public PostHog key (same key visible openly in the hub pages code — not a secret)
POSTHOG_KEY = os.environ.get("POSTHOG_KEY", "phc_wu2ASLuxGeVAfY9YRQyQyVxLTpJ5sjrUUrF5KTxwy8cY")
POSTHOG_HOST = os.environ.get("POSTHOG_HOST", "https://us.i.posthog.com")


def utm(content, base=None):
    base = base or LAUNCH
    sep = "&" if "?" in base else "?"
    return (
        base + sep
        + "utm_source=telegram_bot&utm_medium=referral&utm_campaign=tg_launch"
        + "&utm_content=" + content
    )


# Live store products — verified from ko-fi.com/creativecornerla/shop on 2026-12-31.
# Prices shown as "$5+" exactly as the page displays. No invented products or links.
PRODUCTS = [
    ("1", "All-in-One 43 Canva Templates Mega Bundle",
     "Instagram posts and stories, resumes, pitch deck and business docs. Instant download.",
     "mega_bundle_43"),
    ("2", "30 Pinterest Pin Templates",
     "For small businesses, food creators and coaches. Canva + PPTX. Instant download.",
     "pinterest_pins_30"),
    ("3", "Social Media Content Kit",
     "30 ready-to-use hooks, captions plus a 30-day calendar. PDF + Excel.",
     "content_kit_30"),
    ("4", "Small Business Content Planner + 50 AI Prompts",
     "Interactive PDF planner for creators, with 50 ready AI prompts.",
     "content_planner_ai"),
    ("5", "Small Business Bookkeeping & Profit Tracker",
     "Excel and Google Sheets tracker for income, expenses and profit.",
     "bookkeeping_tracker"),
    ("6", "All-in-One Budget & Life Planner Bundle",
     "Excel and Google Sheets planners for money and daily life.",
     "budget_life_planner"),
    ("7", "Freelancer AI Client & Content System",
     "31 AI prompts plus a client tracker to land and manage freelance work.",
     "freelancer_ai_system"),
]


def product_link(idx):
    _, _, _, slug = PRODUCTS[idx]
    return utm("prod_" + slug, SHOP)


def products_text():
    lines = ["Products in the store (instant download, no subscriptions):", ""]
    for n, name, desc, _slug in PRODUCTS:
        lines.append(f"{n}) {name} — $5+")
        lines.append(desc)
        lines.append("")
    lines.append("Full shop: " + utm("cmd_products", SHOP))
    lines.append("Tap a product below for details and the buy link.")
    return "\n".join(lines)


MENU_TEXT = (
    "<b>Welcome to AoraFlow AI!</b>\n"
    "\n"
    "Your hub for digital products, creative resources, online services, and affiliate opportunities.\n"
    "\n"
    "<b>Our projects:</b>\n"
    "\n"
    "- CreativeCornerLA – Digital products, templates, and AI resources for creators, freelancers, and businesses.\n"
    "- KiddoEnglish4Kids – English learning resources and printable activities for children aged 4–8.\n"
    "\n"
    "<b>Explore more:</b> Free resources, digital services, partnerships, and affiliate offers.\n"
    "\n"
    "Commands:\n"
    "/about\n"
    "/projects\n"
    "/products\n"
    "/services\n"
    "/affiliate\n"
    "/free\n"
    "/support"
)


def main_keyboard():
    return {"inline_keyboard": [
        [{"text": "Our Projects", "callback_data": "cmd:projects"},
         {"text": "Products", "callback_data": "cmd:products"}],
        [{"text": "Free Resources", "callback_data": "cmd:free"},
         {"text": "Partner Offers", "callback_data": "cmd:affiliate"}],
        [{"text": "FAQ", "callback_data": "cmd:faq"},
         {"text": "Custom Services", "callback_data": "cmd:services"}],
        [{"text": "Partner With Us", "callback_data": "cmd:partner"},
         {"text": "Support", "callback_data": "cmd:support"}],
        [{"text": "Store (Ko-fi)", "url": utm("btn_store", SHOP)}],
    ]}


def products_keyboard():
    rows = []
    for i, (_n, name, _d, _s) in enumerate(PRODUCTS):
        label = name if len(name) <= 30 else name[:28] + "…"
        rows.append([{"text": label + " — $5+", "callback_data": "prod:" + str(i)}])
    rows.append([{"text": "Open full shop", "url": utm("kb_shop", SHOP)}])
    rows.append([{"text": "Back to menu", "callback_data": "cmd:menu"}])
    return {"inline_keyboard": rows}


FAQ_TEXT = (
    "<b>Frequently asked</b>\n\n"
    "Q: What do I get after paying?\n"
    "A: Instant download from the Ko-fi store. No subscriptions, no waiting.\n\n"
    "Q: Language?\n"
    "A: English files, ready to use with international clients.\n\n"
    "Q: Do I need a paid Canva plan?\n"
    "A: No - the templates work on the free Canva plan.\n\n"
    "Q: What does the price mean ($5+)?\n"
    "A: You pay at least $5; the store page shows the exact current amount per product.\n\n"
    "Q: Refunds?\n"
    "A: Digital downloads are final, but if a file does not open or is wrong, contact /support with your order and we will help."
)

SERVICES_TEXT = (
    "<b>Custom digital setup</b>\n"
    "- Spreadsheets and trackers built for your workflow\n"
    "- Content-planning systems for your channels\n"
    "- Canva template adaptation to your brand\n\n"
    "Scope and quote are agreed before any work starts.\n"
    "Request a quote: aoraflowai@gmail.com\n"
    "Details: " + utm("cmd_services", PARTNERS)
)

PARTNER_TEXT = (
    "<b>Partner with us</b>\n"
    "We add partner offers only with a trackable link and a clear affiliate disclosure.\n"
    "Apply: aoraflowai@gmail.com\n"
    "Our partners page: " + utm("cmd_partner", PARTNERS)
)

SUPPORT_TEXT = (
    "Support: aoraflowai@gmail.com\n"
    "Tell us what you ordered and what happened - we reply within 24h."
)

FREE_TEXT = (
    "<b>Start free: 3 tools you can set up today</b>\n"
    "1) Google AI Studio - free text and image experiments\n"
    "2) Canva free plan - all our templates work there\n"
    "3) CapCut free - vertical video editing\n\n"
    "Launch page: " + utm("cmd_free")
)


PROJECTS_TEXT = (
    "<b>Two independent projects - separate audiences, separate channels.</b>\n\n"
    "1) CreativeCornerLA\n"
    "Digital products for creators, freelancers and small businesses: template bundles, planners, trackers.\n"
    "Store: " + utm("proj_ccl", SHOP) + "\n\n"
    "2) KiddoEnglish4Kids\n"
    "English learning printables for ages 4-8 (Bibi & Lolo). A separate kids project with its own store and channels.\n"
    "Store: " + utm("proj_kiddo", "https://payhip.com/KiddoEnglish4kids") + "\n\n"
    "Hub with everything: " + utm("proj_hub", "https://aoraflowai-tech.github.io/aoraflow-hub/")
)

ABOUT_TEXT = (
    "<b>AoraFlow AI</b> - one hub for two independent projects.\n"
    "Practical digital products, free starter resources, custom digital setup services and clearly disclosed partner offers.\n\n"
    "About page: " + utm("cmd_about", "https://aoraflowai-tech.github.io/aoraflow-hub/about.html") + "\n"
    "Free resources: " + utm("cmd_about_free", "https://aoraflowai-tech.github.io/aoraflow-hub/free-resources.html")
)

AFFILIATE_TEXT = (
    "<b>Partner offers</b>\n"
    "Selected partner tools, listed only with a trackable link and a clear affiliate disclosure.\n"
    "We never list unverified offers or prices.\n\n"
    "Partners page: " + utm("cmd_affiliate", PARTNERS) + "\n\n"
    "<i>Disclosure: some links on the partners page are affiliate links; qualifying purchases may earn the project a commission at no extra cost to you.</i>"
)

COMMANDS = [
    ("start", "Open the menu"),
    ("about", "About AoraFlow AI"),
    ("projects", "Our two projects"),
    ("products", "Digital products"),
    ("services", "Custom digital setup"),
    ("affiliate", "Partner offers"),
    ("free", "Free resources"),
    ("support", "Help and contact"),
]


def set_bot_commands(token):
    """Register the official command menu in Telegram at every boot (idempotent)."""
    try:
        api("setMyCommands", {"commands": [{"command": c, "description": d} for c, d in COMMANDS]}, token, timeout=15)
        log_line("[boot] commands menu registered: " + " ".join("/" + c for c, _d in COMMANDS))
    except Exception as exc:
        log_line("[boot] setMyCommands failed (menu falls back to text): %s" % exc)


def api(method, payload, token, timeout=35):
    data = json.dumps(payload).encode()
    req = urllib.request.Request(
        API + token + "/" + method,
        data=data,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode())


def log_line(msg):
    # Safe log for public Actions: commands and events only - no chat IDs, no user texts, no token.
    print(msg, flush=True)


def posthog_capture(event, content, extra=None):
    if not POSTHOG_KEY:
        return
    try:
        payload = {
            "api_key": POSTHOG_KEY,
            "event": event,
            "distinct_id": "telegram_bot_server",
            "properties": {
                "utm_source": "telegram_bot",
                "utm_medium": "referral",
                "utm_campaign": "tg_launch",
                "utm_content": content,
                "channel": CHANNEL,
            },
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        }
        if extra:
            payload["properties"].update(extra)
        req = urllib.request.Request(
            POSTHOG_HOST + "/capture/",
            data=json.dumps(payload).encode(),
            headers={"Content-Type": "application/json"},
        )
        urllib.request.urlopen(req, timeout=5)
    except Exception:
        pass  # analytics must never break the bot


def send_message(chat_id, text, markup=None, token=None, link_preview=False):
    payload = {"chat_id": chat_id, "text": text, "parse_mode": "HTML",
               "disable_web_page_preview": not link_preview}
    if markup:
        payload["reply_markup"] = markup
    return api("sendMessage", payload, token)


def publish_channel(text, token, markup=None):
    """Publish one message to the approved channel - called only via explicit --announce."""
    return send_message(CHANNEL, text, markup, token, link_preview=True)


def handle_update(update, token):
    msg = update.get("message") or update.get("edited_message") or {}
    chat_id = msg.get("chat", {}).get("id")
    text = (msg.get("text") or "").strip().lower()
    if chat_id and text:
        dispatch_command(chat_id, text, token)
        return

    cb = update.get("callback_query")
    if not cb:
        return
    cb_id = cb.get("id")
    data = (cb.get("data") or "").strip()
    cb_msg = cb.get("message") or {}
    chat_id = cb_msg.get("chat", {}).get("id")

    # Immediate callback answer prevents the waiting indicator on the user side
    try:
        api("answerCallbackQuery", {"callback_query_id": cb_id}, token, timeout=10)
    except Exception:
        pass

    if not chat_id or not data:
        return
    dispatch_command(chat_id, data, token)


def dispatch_command(chat_id, text, token):
    if text.startswith("/start") or text == "cmd:menu":
        log_line("[handled] /start")
        send_message(chat_id, MENU_TEXT, main_keyboard(), token)
    elif text.startswith("/products") or text == "cmd:products":
        log_line("[handled] /products")
        posthog_capture("tg_command", "products")
        send_message(chat_id, products_text(), products_keyboard(), token)
    elif text.startswith("/free") or text == "cmd:free":
        log_line("[handled] /free")
        send_message(chat_id, FREE_TEXT, token=token)
    elif text.startswith("/faq") or text == "cmd:faq":
        log_line("[handled] /faq")
        send_message(chat_id, FAQ_TEXT, token=token)
    elif text.startswith("/services") or text == "cmd:services":
        log_line("[handled] /services")
        posthog_capture("tg_command", "services")
        send_message(chat_id, SERVICES_TEXT, token=token)
    elif text.startswith("/partner") or text == "cmd:partner":
        log_line("[handled] /partner")
        send_message(chat_id, PARTNER_TEXT, token=token)
    elif text.startswith("/support") or text == "cmd:support":
        log_line("[handled] /support")
        send_message(chat_id, SUPPORT_TEXT, token=token)
    elif text.startswith("/about") or text == "cmd:about":
        log_line("[handled] /about")
        send_message(chat_id, ABOUT_TEXT, token=token)
    elif text.startswith("/projects") or text == "cmd:projects":
        log_line("[handled] /projects")
        posthog_capture("tg_command", "projects")
        send_message(chat_id, PROJECTS_TEXT, token=token)
    elif text.startswith("/affiliate") or text == "cmd:affiliate":
        log_line("[handled] /affiliate")
        posthog_capture("tg_command", "affiliate")
        send_message(chat_id, AFFILIATE_TEXT, token=token)
    elif text.startswith("prod:"):
        try:
            idx = int(text.split(":", 1)[1])
        except ValueError:
            return
        if not (0 <= idx < len(PRODUCTS)):
            return
        _n, name, desc, slug = PRODUCTS[idx]
        log_line("[handled] product view")
        posthog_capture("tg_product_view", "prod_" + slug, {"product": name})
        body = (
            "<b>" + name + "</b> — $5+\n\n" + desc + "\n\n"
            "Buy (instant download):\n" + product_link(idx)
        )
        kb = {"inline_keyboard": [
            [{"text": "Buy on Ko-fi — $5+", "url": product_link(idx)}],
            [{"text": "Back to products", "callback_data": "cmd:products"}],
        ]}
        send_message(chat_id, body, kb, token)
    elif text.startswith("/"):
        log_line("[handled] unknown command")
        send_message(chat_id, "Menu: /about /projects /products /services /affiliate /free /support",
                     main_keyboard(), token)
    elif any(k in text for k in ("price", "cost", "how much")):
        send_message(chat_id, "Every product is $5 or more, exact price on each store page.\n\n"
                     + products_text(), products_keyboard(), token)
    elif "refund" in text:
        send_message(chat_id, "Instant download from Ko-fi. Any issue, contact /support.", token=token)
    elif "free" in text:
        send_message(chat_id, "See /free for free tools, or /products for the paid kits.", token=token)
    else:
        log_line("[handled] fallback menu")
        send_message(chat_id, MENU_TEXT, main_keyboard(), token)


def selftest(token):
    """Fact check without sending anything: bot, webhook, channel, post permission."""
    ok = True

    me = api("getMe", {}, token, timeout=15)
    bot_id = me["result"]["id"]
    bot_username = me["result"].get("username", "?")
    log_line("SELFTEST getMe: PASS - bot id=%s username=@%s" % (bot_id, bot_username))

    wh = api("getWebhookInfo", {}, token, timeout=15)
    url = wh["result"].get("url") or ""
    if url:
        log_line("SELFTEST webhook: FAIL - a webhook is set, getUpdates is blocked. Run: --clear-webhook")
        ok = False
    else:
        log_line("SELFTEST webhook: PASS - no webhook, polling possible")

    try:
        ch = api("getChat", {"chat_id": CHANNEL}, token, timeout=15)
        title = ch["result"].get("title", "?")
        log_line("SELFTEST getChat(%s): PASS - channel title=%s type=%s"
                 % (CHANNEL, title, ch["result"].get("type", "?")))
    except Exception as exc:
        log_line("SELFTEST getChat(%s): FAIL - %s (add the bot to the channel first)" % (CHANNEL, exc))
        ok = False
        return ok

    try:
        cm = api("getChatMember", {"chat_id": CHANNEL, "user_id": bot_id}, token, timeout=15)
        r = cm["result"]
        status = r.get("status", "?")
        can_post = r.get("can_post_messages", False)
        can_edit = r.get("can_edit_messages", False)
        if status in ("administrator", "creator") and can_post:
            log_line("SELFTEST getChatMember: PASS - status=%s can_post=%s can_edit=%s"
                     % (status, can_post, can_edit))
            log_line("CHANNEL PUBLISH: VERIFIED (capability only - no message was sent)")
        else:
            log_line("SELFTEST getChatMember: FAIL - status=%s can_post=%s. "
                     "Promote the bot to admin in @AoraFlowAI with 'Post Messages' enabled."
                     % (status, can_post))
            ok = False
    except Exception as exc:
        log_line("SELFTEST getChatMember: FAIL - %s" % exc)
        ok = False

    return ok


def poll_loop(token, once=False):
    # Clear any stale webhook so getUpdates always works (does not drop pending updates)
    try:
        api("deleteWebhook", {"drop_pending_updates": False}, token, timeout=15)
        log_line("[boot] webhook cleared, polling starts")
    except Exception as exc:
        log_line("[boot] deleteWebhook failed: %s" % exc)

    set_bot_commands(token)
    offset = 0
    backoff = 2
    while True:
        try:
            res = api("getUpdates",
                      {"offset": offset, "timeout": 25, "allowed_updates": ["message", "edited_message", "callback_query"]},
                      token, timeout=35)
            backoff = 2
            updates = res.get("result", [])
            if updates:
                log_line("[poll] %d update(s)" % len(updates))
            for upd in updates:
                offset = upd["update_id"] + 1
                try:
                    handle_update(upd, token)
                except Exception as exc:
                    log_line("[update error] %s" % exc)
        except Exception as exc:
            code = getattr(exc, "code", None)
            if code == 409:
                log_line("[fatal] 409 Conflict - another getUpdates consumer is active "
                         "(second process or webhook). Stopping this run.")
                sys.exit(2)
            log_line("[poll error] %s - retry in %ss" % (exc, backoff))
            time.sleep(backoff)
            backoff = min(backoff * 2, 60)
        if once:
            log_line("[once] single cycle done")
            return


def main():
    args = sys.argv[1:]
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    if not token:
        print("TELEGRAM_BOT_TOKEN missing - nothing to do. "
              "Set it via env or GitHub Secrets; never paste it in chat or files.")
        return 1

    if "--selftest" in args:
        return 0 if selftest(token) else 1

    if "--announce" in args:
        i = args.index("--announce")
        text = args[i + 1] if i + 1 < len(args) else ""
        if not text:
            print("Usage: --announce \"Your channel post text\"")
            return 1
        res = publish_channel(text, token)
        log_line("[announce] sent to %s - message_id=%s" % (CHANNEL, res["result"]["message_id"]))
        return 0

    if "--clear-webhook" in args:
        api("deleteWebhook", {"drop_pending_updates": False}, token, timeout=15)
        log_line("[clear-webhook] done")
        return 0

    poll_loop(token, once="--once" in args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
