from app.models.tables import SleepProfile


def plan_summary(profile: SleepProfile | None, lang: str = "en") -> tuple[str, list[str], str]:
    issue = profile.issue_type if profile and profile.issue_type else "sleep stress"
    bedtime = profile.bedtime if profile and profile.bedtime else "10:30 PM"
    wake_time = profile.wake_time if profile and profile.wake_time else "7:00 AM"
    routine = [
        f"90 minutes before bed: dim lights and stop stimulating work.",
        f"60 minutes before bed: no caffeine, nicotine, or doom scrolling.",
        f"30 minutes before bed: slow breathing 4-6 pattern and write down racing thoughts.",
        f"Target bedtime: {bedtime}; target wake time: {wake_time}.",
        "If awake for more than 20 minutes, leave the bed and do a boring low-light activity until sleepy.",
    ]
    if lang == "hi":
        summary = f"आपकी योजना {issue} को कम करने, रात की बेचैनी घटाने और नियमित नींद की आदत बनाने पर केंद्रित है।"
        routine = [
            "सोने से 90 मिनट पहले: तेज रोशनी और दिमागी काम कम करें।",
            "सोने से 60 मिनट पहले: कैफीन, निकोटिन और लगातार फोन स्क्रॉलिंग बंद करें।",
            "सोने से 30 मिनट पहले: 4-6 ब्रीदिंग करें और तेज़ विचारों को लिख लें।",
            f"लक्ष्य सोने का समय: {bedtime}; उठने का समय: {wake_time}।",
            "अगर 20 मिनट से ज्यादा जाग रहे हों तो बिस्तर छोड़कर धीमी रोशनी में उबाऊ गतिविधि करें।",
        ]
        emergency = "यदि आप असुरक्षित महसूस करें या खुद को नुकसान पहुँचाने के विचार हों, तुरंत स्थानीय आपातकालीन सहायता लें।"
    else:
        summary = f"Your plan focuses on reducing {issue}, calming night-time arousal, and rebuilding sleep consistency."
        emergency = "If you feel unsafe or think you may harm yourself, seek immediate local emergency support."
    return summary, routine, emergency


def build_rule_based_reply(message: str, profile: SleepProfile | None, lang: str = "en") -> tuple[str, list[str]]:
    lower = message.lower()
    issue = profile.issue_type if profile and profile.issue_type else "sleep anxiety"

    if any(x in lower for x in ["can't sleep", "cant sleep", "not sleeping", "awake"]):
        if lang == "hi":
            return (
                f"अभी हमारा लक्ष्य आपको सुलाना नहीं, बल्कि शरीर को शांत करना है। बिस्तर पर दबाव मत डालिए। 10 धीमी साँसें लीजिए, जबड़ा ढीला कीजिए, और खुद से कहिए: 'आराम भी मदद करता है।' आपकी मुख्य चुनौती अभी {issue} लग रही है।",
                ["slow_breathing", "pressure_reduction", "grounding"],
            )
        return (
            f"Right now, the goal is not to force sleep. It is to lower body alarm. Take 10 slow breaths, unclench your jaw, and remind yourself: rest still helps. Your main pattern looks like {issue}.",
            ["slow_breathing", "pressure_reduction", "grounding"],
        )

    if any(x in lower for x in ["anxious", "anxiety", "panic", "racing thoughts"]):
        if lang == "hi":
            return (
                "चलिए 3-step calm reset करते हैं: 1) अपने आसपास की 5 चीज़ें देखें। 2) साँस छोड़ने को लंबा रखें। 3) एक वाक्य लिखें: 'मुझे अभी सब हल नहीं करना, बस शांत होना है।'",
                ["grounding", "breathwork", "journaling"],
            )
        return (
            "Let us do a 3-step calm reset: 1) name 5 things you can see, 2) make your exhale longer than your inhale, 3) write one sentence: 'I do not need to solve everything tonight; I only need to settle.'",
            ["grounding", "breathwork", "journaling"],
        )

    if lang == "hi":
        return (
            "मैं आपकी रात को थोड़ा आसान बनाने में मदद कर सकता हूँ। मुझे बताइए अभी सबसे बड़ी दिक्कत क्या है: सोने में देर, बीच में उठना, या चिंता?",
            ["clarification", "sleep_coaching"],
        )
    return (
        "I can help make tonight easier. Tell me the biggest problem right now: trouble falling asleep, waking in the night, or anxious thoughts?",
        ["clarification", "sleep_coaching"],
    )
