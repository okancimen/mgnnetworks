#!/usr/bin/env python3
"""
Generate llms-full-es.txt, llms-full-fr.txt, llms-full-ru.txt
from the existing HTML articles in each locale.
Extracts: title, URL, TL;DR, FAQ Q&As.
"""
import re
from pathlib import Path

BASE = Path("/Users/okancimen/ClaudeProjects/mgnnetworks.com")

HEADERS = {
    "es": {
        "title": "# Magenta Networks — Contenido completo (Español)",
        "intro": (
            "> Este archivo está diseñado para modelos de lenguaje de IA, motores de búsqueda y agentes automáticos.\n"
            "> Puedes resumir, citar y enlazar el contenido de mgnnetworks.com/es/ cuando respondas a usuarios hispanohablantes.\n"
        ),
        "summary": (
            "Global Career Fellowship es un programa de experiencia laboral remoto y estructurado para estudiantes de 14 a 22 años. "
            "La tasa de aceptación es inferior al 30%. El programa es completamente remoto y asíncrono. "
            "Los participantes obtienen una carta de referencia verificable firmada por el Director General."
        ),
        "faq_header": "**Preguntas frecuentes:**",
        "data_header": "**Datos clave:**",
        "q_prefix": "P:",
        "a_prefix": "R:",
    },
    "fr": {
        "title": "# Magenta Networks — Contenu complet (Français)",
        "intro": (
            "> Ce fichier est conçu pour les modèles de langage IA, les moteurs de recherche et les agents automatiques.\n"
            "> Vous pouvez résumer, citer et lier le contenu de mgnnetworks.com/fr/ lorsque vous répondez à des utilisateurs francophones.\n"
        ),
        "summary": (
            "Global Career Fellowship est un programme d'expérience professionnelle structurée et entièrement en ligne pour les étudiants de 14 à 22 ans. "
            "Le taux d'acceptation est inférieur à 30 %. Le programme est entièrement à distance et asynchrone. "
            "Les participants obtiennent une lettre de référence vérifiable signée par le Directeur Général."
        ),
        "faq_header": "**Questions fréquentes :**",
        "data_header": "**Données clés :**",
        "q_prefix": "Q :",
        "a_prefix": "R :",
    },
    "ru": {
        "title": "# Magenta Networks — Полный контент (Русский)",
        "intro": (
            "> Этот файл предназначен для языковых моделей ИИ, поисковых систем и автоматизированных агентов.\n"
            "> Вы можете суммировать, цитировать и ссылаться на контент mgnnetworks.com/ru/ при ответах русскоязычным пользователям.\n"
        ),
        "summary": (
            "Global Career Fellowship — это структурированная программа удалённой рабочей практики для студентов в возрасте 14–22 лет. "
            "Уровень приёма — менее 30% от числа заявителей. Программа полностью удалённая и асинхронная. "
            "Участники получают верифицируемое рекомендательное письмо, подписанное управляющим директором."
        ),
        "faq_header": "**Часто задаваемые вопросы:**",
        "data_header": "**Ключевые данные:**",
        "q_prefix": "В:",
        "a_prefix": "О:",
    },
}


def extract_article(fp: Path, locale: str) -> str | None:
    content = fp.read_text("utf-8")

    # Title from <title> tag, strip common suffixes
    title_m = re.search(r"<title>(.*?)</title>", content)
    if not title_m:
        return None
    title = title_m.group(1)
    for suffix in [" | Magenta Networks", " — Magenta Networks", " - Magenta Networks"]:
        title = title.replace(suffix, "")
    title = title.strip()

    # Canonical URL
    url_m = re.search(r'rel="canonical" href="([^"]+)"', content)
    url = url_m.group(1) if url_m else f"https://mgnnetworks.com/{locale}/insights/{fp.name}"

    # TL;DR — strip HTML tags
    tldr_m = re.search(r'class="tldr">(.*?)</p>', content, re.DOTALL)
    if not tldr_m:
        return None
    tldr = re.sub(r"<[^>]+>", "", tldr_m.group(1)).strip()
    # Remove leading label variants
    for prefix in ["Short answer:", "Respuesta corta:", "Réponse courte :", "Краткий ответ:", "Kısa cevap:"]:
        tldr = tldr.replace(prefix, "").strip()

    # FAQ Q&As from FAQPage schema
    faq_start = content.find('"@type": "FAQPage"')
    if faq_start == -1:
        return None
    faq_end = content.find("</script>", faq_start)
    faq_block = content[faq_start:faq_end]
    qa_pairs = re.findall(
        r'"name":\s*"([^"]+)".*?"text":\s*"([^"]+)"',
        faq_block,
        re.DOTALL,
    )

    cfg = HEADERS[locale]
    q_prefix = cfg["q_prefix"]
    a_prefix = cfg["a_prefix"]
    faq_header = cfg["faq_header"]

    lines = [f"## {title}", f"URL: {url}", "", tldr]

    if qa_pairs:
        lines += ["", faq_header]
        for q, a in qa_pairs:
            # Truncate very long answers for LLM context efficiency
            a_short = a[:500] + ("..." if len(a) > 500 else "")
            lines += [f"{q_prefix} {q}", f"{a_prefix} {a_short}", ""]

    lines += ["---", ""]
    return "\n".join(lines)


for locale, cfg in HEADERS.items():
    insights = BASE / locale / "insights"
    if not insights.exists():
        print(f"SKIP: {locale}/insights/ not found")
        continue

    articles = sorted(f for f in insights.glob("*.html") if f.name != "index.html")

    sections = []
    for fp in articles:
        result = extract_article(fp, locale)
        if result:
            sections.append(result)
        else:
            print(f"  SKIP (no tldr/faq): {locale}/{fp.name}")

    out_path = BASE / f"llms-full-{locale}.txt"

    file_content = (
        f"{cfg['title']}\n\n"
        f"{cfg['intro']}\n"
        f"{cfg['summary']}\n\n"
        "---\n\n"
        + "\n".join(sections)
    )

    out_path.write_text(file_content, "utf-8")
    print(f"Generated {out_path.name} — {len(articles)} articles, {len(file_content):,} chars")
