TRANSLATIONS = {
    "en": {
        "welcome": "You are safe here. Let us take this one step at a time.",
        "urgent": "I am concerned about your safety. Please contact local emergency services or a trusted person right now.",
        "handoff_created": "A care support ticket was created for human follow-up.",
    },
    "hi": {
        "welcome": "आप यहाँ सुरक्षित हैं। चलिए एक-एक कदम लेकर आगे बढ़ते हैं।",
        "urgent": "मुझे आपकी सुरक्षा की चिंता है। कृपया अभी अपने स्थानीय आपातकालीन नंबर या किसी भरोसेमंद व्यक्ति से संपर्क करें।",
        "handoff_created": "मानवीय फॉलो-अप के लिए एक केयर सपोर्ट टिकट बनाया गया है।",
    },
}


def t(lang: str, key: str) -> str:
    lang = lang if lang in TRANSLATIONS else "en"
    return TRANSLATIONS[lang].get(key, TRANSLATIONS["en"].get(key, key))
