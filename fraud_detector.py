import re

PRIZE_PATTERNS = [
    r"won\b", r"winner", r"congratul", r"prize", r"reward", r"lucky",
    r"selected", r"chosen", r"claim\s*your", r"you\s*have\s*won",
    r"mubarak", r"jeeta", r"inaam", r"inam", r"gift\s*card",
    r"lottery", r"lucky\s*draw", r"lucky draw", r"draw\s*winner",
]

MONEY_PATTERNS = [
    r"rs\.?\s*\d+", r"pkr\s*\d+", r"\$\d+", r"£\d+", r"lakh", r"crore",
    r"earn\s*(upto|up to|\d)", r"daily\s*income", r"per\s*day\s*(earn|income|profit)",
    r"double\s*your", r"invest\s*(and|to)\s*earn", r"passive\s*income",
    r"ghar\s*baithe", r"ghar baithe", r"gharbaithay", r"online\s*earning",
    r"easy\s*money", r"make\s*money", r"paise\s*kamao",
]

URGENCY_PATTERNS = [
    r"act\s*now", r"limited\s*time", r"hurry", r"expire[sd]?\b",
    r"24\s*hour", r"48\s*hour", r"today\s*only", r"last\s*chance",
    r"don[''']?t\s*miss", r"immediately", r"urgent", r"jaldi",
    r"abhi\s*(karo|click|send)", r"sirf\s*aaj", r"kal\s*se\s*band",
    r"offer\s*ends", r"deadline",
]

LINK_PATTERNS = [
    r"bit\.ly/\S+", r"tinyurl\.com/\S+", r"t\.co/\S+", r"goo\.gl/\S+",
    r"cutt\.ly/\S+", r"rb\.gy/\S+", r"shorturl\.\S+",
    r"http[s]?://(?!(?:www\.)?(?:google|facebook|youtube|instagram|twitter|linkedin)\.)[\w\-]+\.\w{2,3}/\S{0,15}$",
    r"click\s*here", r"tap\s*here", r"visit\s*link", r"open\s*link",
    r"yahan\s*click", r"is\s*link\s*pe",
]

PERSONAL_INFO_PATTERNS = [
    r"send\s*(your|ur)\s*(cnic|nic|id|passport|bank|account)",
    r"bank\s*account\s*(number|no|details)",
    r"credit\s*card", r"debit\s*card", r"card\s*number",
    r"otp\b", r"one.time.password", r"pin\s*number", r"atm\s*pin",
    r"password\s*(send|share|batao|do)", r"verify\s*your\s*account",
    r"cnic\s*(number|no|copy)", r"selfie\s*(with|holding)\s*(cnic|id)",
]

JOB_SCAM_PATTERNS = [
    r"part.time\s*job", r"work\s*from\s*home", r"no\s*experience\s*needed",
    r"whatsapp\s*(per|par|mein)\s*kaam", r"typing\s*job",
    r"data\s*entry\s*job", r"ad\s*posting\s*job", r"copy\s*paste\s*job",
    r"registration\s*fee", r"training\s*fee", r"security\s*deposit",
    r"job\s*guarantee", r"100%\s*genuine", r"100%\s*real",
]

IMPERSONATION_PATTERNS = [
    r"jazz\s*cash\s*(team|official|helpline|support)",
    r"easypaisa\s*(team|official|helpline|support)",
    r"pta\s*(pakistan|notice|warning|alert)",
    r"government\s*of\s*pakistan", r"federal\s*board",
    r"bank\s*(al.habib|meezan|hbl|ubl|mcb|nbe)\s*(official|team|support)",
    r"amazon\s*(pakistan|pk)\s*(official|team)",
    r"nadra\s*(official|alert|notice)",
    r"whatsapp\s*(team|official|support|helpline)",
    r"facebook\s*(team|official|security)",
    r"from\s*the\s*desk\s*of",
]

FORWARD_PATTERNS = [
    r"forward\s*(this|it|to)\s*(all|everyone|10|5|\d+)",
    r"share\s*(karo|kar|with\s*everyone|with\s*all)",
    r"aage\s*(bhejo|send\s*karo)", r"viral\s*karo",
    r"sabko\s*bhejo", r"send\s*to\s*(all|everyone)",
    r"pass\s*this\s*(on|to)", r"spread\s*the\s*word",
]


CATEGORIES = [
    ("Prize / Lottery Lure",     PRIZE_PATTERNS,        25),
    ("Money / Earning Bait",     MONEY_PATTERNS,        22),
    ("Urgency Pressure",         URGENCY_PATTERNS,      18),
    ("Suspicious Link",          LINK_PATTERNS,         20),
    ("Personal Info Harvesting", PERSONAL_INFO_PATTERNS,30),
    ("Job Scam",                 JOB_SCAM_PATTERNS,     22),
    ("Impersonation",            IMPERSONATION_PATTERNS,28),
    ("Forward Chain Bait",       FORWARD_PATTERNS,      10),
]

EMOJIS = {
    "Prize / Lottery Lure":      "🎰",
    "Money / Earning Bait":      "💸",
    "Urgency Pressure":          "⏰",
    "Suspicious Link":           "🔗",
    "Personal Info Harvesting":  "🪪",
    "Job Scam":                  "💼",
    "Impersonation":             "🎭",
    "Forward Chain Bait":        "🔄",
}


def analyze(text: str) -> dict:
    text_lower = text.lower()
    found_flags = []
    total_score = 0

    for cat_name, patterns, weight in CATEGORIES:
        matched = []
        for pat in patterns:
            if re.search(pat, text_lower):
                matched.append(pat)
        if matched:
            found_flags.append({
                "category": cat_name,
                "emoji": EMOJIS[cat_name],
                "weight": weight,
                "matches": len(matched),
            })
            total_score += min(weight * len(matched), weight * 2)

    score = min(total_score, 100)

    if score >= 60:
        verdict = "SCAM"
        meter = "🔴🔴🔴🔴🔴"
    elif score >= 35:
        verdict = "SUSPICIOUS"
        meter = "🟡🟡🟡⚪⚪"
    elif score >= 15:
        verdict = "POSSIBLY UNSAFE"
        meter = "🟡🟡⚪⚪⚪"
    else:
        verdict = "LOOKS SAFE"
        meter = "🟢🟢🟢🟢🟢"

    return {
        "score": score,
        "verdict": verdict,
        "meter": meter,
        "flags": found_flags,
    }


def build_reply(result: dict, original_msg: str) -> str:
    score = result["score"]
    verdict = result["verdict"]
    meter = result["meter"]
    flags = result["flags"]

    lines = []
    lines.append("━━━━━━━━━━━━━━━━━━━━━━")
    lines.append("🔬 *FraudSurgeon Analysis*")
    lines.append("━━━━━━━━━━━━━━━━━━━━━━")
    lines.append(f"\n*Verdict:* {verdict}")
    lines.append(f"*Risk Score:* {score}/100")
    lines.append(f"*Danger Level:* {meter}\n")

    if flags:
        lines.append("*🚩 Red Flags Detected:*")
        for f in flags:
            lines.append(f"  {f['emoji']} {f['category']}")
        lines.append("")

    if verdict == "SCAM":
        lines.append("⚠️ *DO NOT:*")
        lines.append("• Click any link in this message")
        lines.append("• Share your CNIC, bank details, or OTP")
        lines.append("• Send any money or 'registration fee'")
        lines.append("• Forward this to others\n")
        lines.append("🛑 *Block & report this number immediately.*")
    elif verdict == "SUSPICIOUS":
        lines.append("⚠️ *Be Careful:*")
        lines.append("• Verify sender identity before acting")
        lines.append("• Don't share personal info")
        lines.append("• If it's a company, call their *official* number")
    elif verdict == "POSSIBLY UNSAFE":
        lines.append("💡 *Tip:* Verify this with the official source before taking any action.")
    else:
        lines.append("✅ No major fraud patterns found.")
        lines.append("Still — never share OTP, PIN, or CNIC with anyone.")

    lines.append("\n━━━━━━━━━━━━━━━━━━━━━━")
    lines.append("_Powered by FraudSurgeon 🩺_")
    lines.append("_Send any suspicious msg to check_")

    return "\n".join(lines)
