"""
filter.py — Critérios para Engenharia de Dados (≥ 5 min, ≤ 365 dias, ≥ 5k views, ≥ 100/dia)
            + filtro de relevância FORTE/FRACA + limpeza de idioma (PT/EN/ES)
"""
import re
import logging
from datetime import datetime
import config

logger = logging.getLogger(__name__)

YOUTUBE_CATEGORIES = {
    "1":  "Filme & Animação", "2": "Automóveis", "10": "Música",
    "15": "Animais de Estimação", "17": "Esportes", "19": "Viagem & Eventos",
    "20": "Games", "22": "Pessoas & Blogs", "23": "Comédia",
    "24": "Entretenimento", "25": "Notícias & Política",
    "26": "Profissões & Tutoriais", "27": "Educação",
    "28": "Ciência & Tecnologia",
}

# Categorias do YouTube que NUNCA são engenharia de dados
REJECT_CATEGORIES = {"1", "2", "10", "15", "17", "19", "20", "23", "25"}

LANG_LABEL = {"pt": "Português 🇧🇷", "en": "English 🇺🇸", "es": "Español 🇪🇸"}

LANG_MAP = {
    "pt": "pt", "pt-br": "pt", "pt-pt": "pt",
    "en": "en", "en-us": "en", "en-gb": "en", "en-au": "en", "en-ca": "en",
    "es": "es", "es-419": "es", "es-mx": "es", "es-ar": "es", "es-co": "es", "es-es": "es",
}

NON_TARGET_TEXT_RE = re.compile(
    r"[\u0400-\u04FF\u0600-\u06FF\u0900-\u097F\u3040-\u30FF\u4E00-\u9FFF\uAC00-\uD7AF"
    r"\u0102\u0103\u0110\u0111\u0128\u0129\u0168\u0169\u01A0\u01A1\u01AF\u01B0\u1EA0-\u1EF9]"
)
INDONESIAN_HINT_RE = re.compile(r"\b(yang|untuk|dari|dengan|adalah|cara membuat|begini|rahasia)\b", re.I)


def detect_lang(stat: dict, search_lang: str) -> str | None:
    """Retorna 'pt', 'en', 'es' ou None se o vídeo for de outro idioma."""
    for field in ("defaultAudioLanguage", "defaultLanguage"):
        raw = stat.get(field, "").lower().strip()
        if not raw:
            continue
        if raw in LANG_MAP:
            return LANG_MAP[raw]
        prefix = raw.split("-")[0]
        if prefix in LANG_MAP:
            return LANG_MAP[prefix]
        return None

    title = stat.get("title", "")
    if NON_TARGET_TEXT_RE.search(title) or INDONESIAN_HINT_RE.search(title):
        return None
    return search_lang


def parse_duration_seconds(iso: str) -> int:
    m = re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "PT0S")
    if not m:
        return 0
    return int(m.group(1) or 0) * 3600 + int(m.group(2) or 0) * 60 + int(m.group(3) or 0)


def is_excluded(text: str) -> bool:
    t = text.lower()
    return any(term in t for term in config.EXCLUDED_TERMS)


def is_data_relevant(stat: dict) -> bool:
    """Verifica relevância real para Engenharia de Dados usando sistema FORTE/FRACA.

    - 1 keyword FORTE = aprovado (termos inequívocos como 'airflow', 'data warehouse')
    - 2+ keywords FRACAS = aprovado (termos ambíguos como 'python', 'sql', 'snowflake')
    - Apenas 1 keyword FRACA = reprovado (pode ser qualquer coisa)
    """
    tags = " ".join(stat.get("tags", []))
    haystack = f"{stat.get('title', '')} {stat.get('description', '')} {tags}".lower()

    # 1. Se tem pelo menos 1 keyword FORTE → aprovado
    for kw in config.STRONG_RELEVANCE:
        if kw in haystack:
            return True

    # 2. Se tem 2+ keywords FRACAS → aprovado
    weak_hits = sum(1 for kw in config.WEAK_RELEVANCE if kw in haystack)
    if weak_hits >= 2:
        return True

    return False


def is_channel_new(ch: dict) -> bool:
    s = ch.get("createdAt", "")
    if not s:
        return False
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00")) >= config.CHANNEL_MIN_CREATED
    except ValueError:
        return False


def video_age_days(published_at: str) -> int:
    try:
        pub = datetime.fromisoformat(published_at.replace("Z", "+00:00"))
        return max((config.NOW - pub).days, 1)
    except Exception:
        return 1


def calc_views_per_day(views: int, published_at: str) -> float:
    return views / video_age_days(published_at)


def classify_data_niche(stat: dict, search_term: str) -> str:
    """Classifica o vídeo nos subnichos de Engenharia de Dados."""
    tags = " ".join(stat.get("tags", []))
    haystack = f"{stat.get('title', '')} {tags} {search_term}".lower()

    best_niche = None
    best_hits = 0
    for niche_name, keywords in config.DATA_SUBNICHES:
        hits = sum(1 for kw in keywords if kw in haystack)
        if hits > best_hits:
            best_hits = hits
            best_niche = niche_name

    if best_niche:
        return best_niche

    cat = stat.get("categoryId", "")
    return YOUTUBE_CATEGORIES.get(cat, "Pipelines, Spark & Orquestração")


def extract_matched_topics(stat: dict) -> list[str]:
    """Extrai tecnologias/temas-chave detectados no vídeo para exibição no relatório."""
    tags = " ".join(stat.get("tags", []))
    haystack = f"{stat.get('title', '')} {tags}".lower()
    found = []
    seen = set()
    # Prioriza keywords fortes
    for kw in config.STRONG_RELEVANCE:
        if len(kw) < 3:
            continue
        if kw in haystack and kw not in seen:
            seen.add(kw)
            found.append(kw)
            if len(found) >= 5:
                return found
    for _, keywords in config.DATA_SUBNICHES:
        for kw in keywords:
            if len(kw) < 3:
                continue
            if kw in haystack and kw not in seen:
                seen.add(kw)
                found.append(kw)
                if len(found) >= 5:
                    return found
    return found


def filter_videos(raw: list[dict], video_stats: dict, channel_details: dict,
                  search_term: str, lang: str = "pt") -> list[dict]:
    qualified = []
    seen = set()

    for v in raw:
        vid = v["videoId"]
        cid = v["channelId"]
        if vid in seen:
            continue
        seen.add(vid)

        stat = video_stats.get(vid)
        ch   = channel_details.get(cid)
        if not stat or not ch:
            continue

        # Rejeitar categorias impossíveis (Música, Games, Esportes, etc.)
        if stat.get("categoryId", "") in REJECT_CATEGORIES:
            continue

        # Exclui off-topic (artesanato, GTA 6, K-pop, política, gameplay)
        tags_text = " ".join(stat.get("tags", []))
        full_text = f"{stat['title']} {stat.get('description', '')} {tags_text} {ch['channelTitle']}"
        if is_excluded(full_text):
            continue

        # Idioma real dentro de PT / EN / ES (bloqueia russo, indonésio, etc.)
        detected_lang = detect_lang(stat, lang)
        if detected_lang is None:
            continue

        # FILTRO PRINCIPAL: relevância real para Engenharia de Dados
        if not is_data_relevant(stat):
            continue

        # Duração >= 5 minutos
        dur = parse_duration_seconds(stat.get("duration", "PT0S"))
        if dur < config.VIDEO_MIN_DURATION_SECONDS:
            continue

        # Canal jovem (<= 365 dias)
        if not is_channel_new(ch):
            continue

        # Views mínimas (>= 5k)
        if stat["viewCount"] < config.VIDEO_MIN_VIEWS:
            continue

        # Velocidade média (>= 100 views/dia)
        vpd = calc_views_per_day(stat["viewCount"], stat["publishedAt"])
        if vpd < config.VIDEO_MIN_VIEWS_PER_DAY:
            continue

        niche = classify_data_niche(stat, search_term)
        topics = extract_matched_topics(stat)

        qualified.append({
            "videoId":         vid,
            "videoTitle":      stat["title"],
            "videoUrl":        f"https://youtube.com/watch?v={vid}",
            "thumbnailUrl":    stat["thumbnailUrl"],
            "viewCount":       stat["viewCount"],
            "likeCount":       stat["likeCount"],
            "viewsPerDay":     round(vpd, 0),
            "durationSecs":    dur,
            "publishedAt":     stat["publishedAt"],
            "videoAgeDays":    video_age_days(stat["publishedAt"]),
            "channelId":       cid,
            "channelTitle":    ch["channelTitle"],
            "channelUrl":      f"https://youtube.com/channel/{cid}",
            "channelCreated":  ch["createdAt"],
            "subscriberCount": ch["subscriberCount"],
            "niche":           niche,
            "topics":          topics,
            "searchTerm":      search_term,
            "language":        detected_lang,
            "languageLabel":   LANG_LABEL.get(detected_lang, detected_lang),
        })

    return qualified
