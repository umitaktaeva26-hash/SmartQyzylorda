"""Rule-based AI DEMO classifier. No complaint data leaves this application."""
import re

CATEGORIES = ["Жолдар мен көлік", "Қоқыс пен тазалық", "Көше жарығы", "Су және кәріз", "Қоғамдық қауіпсіздік", "Басқа мәселе"]
RULES = [
    ("Көше жарығы", ["шам", "жарық", "фонар", "освещ", "светофор", "көше жарығы"]),
    ("Су және кәріз", ["су", "кәріз", "канализац", "құбыр", "ағып", "затоп", "вода"]),
    ("Қоқыс пен тазалық", ["қоқыс", "тазалық", "мусор", "қоқыс жәшігі", "үйінді", "санитар"]),
    ("Қоғамдық қауіпсіздік", ["қауіп", "авария", "өрт", "полиция", "қауіпті", "безопас", "апат"]),
    ("Жолдар мен көлік", ["жол", "шұңқыр", "көлік", "автобус", "тротуар", "жаяу жүргінші", "дорог", "ям"]),
]
DEPARTMENTS = {"Көше жарығы": "Қалалық жарықтандыру бағыты", "Су және кәріз": "Сумен жабдықтау және кәріз бағыты", "Қоқыс пен тазалық": "Қала тазалығы бағыты", "Қоғамдық қауіпсіздік": "Қоғамдық қауіпсіздік бағыты", "Жолдар мен көлік": "Жол және көлік инфрақұрылымы бағыты", "Басқа мәселе": "Қалалық өтініштерді қарау бағыты"}

def analyze_complaint(text):
    """Return category, priority, explanation, responsible_department and recommendation."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("Өтініш мәтіні бос болмауы керек.")
    normalized = re.sub(r"\s+", " ", text.strip().lower())
    category = "Басқа мәселе"
    for candidate, keywords in RULES:
        if any(word in normalized for word in keywords):
            category = candidate
            break
    high_markers = ["шұғыл", "қауіпті", "өрт", "апат", "затоп", "адам", "авария"]
    priority = "Жоғары" if any(word in normalized for word in high_markers) else ("Орташа" if category != "Басқа мәселе" else "Төмен")
    explanation = f"AI DEMO мәтіндегі кілт сөздер бойынша «{category}» санатын таңдады. Бұл — ережелерге негізделген алдын ала талдау."
    recommendation = "Мәселенің орнын және байқалған уақытын нақтылап, қажет болса фотоны жауапты қалалық қызметке қосымша жолдаңыз. Шұғыл қауіп кезінде тиісті жедел қызметке хабарласыңыз."
    return {"category": category, "priority": priority, "explanation": explanation, "responsible_department": DEPARTMENTS[category], "recommendation": recommendation}
