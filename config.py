import os
from datetime import datetime, timedelta, timezone

# ── API ───────────────────────────────────────────────────────────────────────
YOUTUBE_API_KEY = os.environ.get("YOUTUBE_API_KEY", "")

# ── Critérios de qualidade (calibrado para hits em Engenharia de Dados) ───────
CHANNEL_MAX_AGE_DAYS       = 180     # canais criados há no máximo 6 meses
VIDEO_MIN_VIEWS            = 15_000  # mínimo de 15k views por vídeo
VIDEO_MIN_VIEWS_PER_DAY    = 500     # velocidade média mínima desde a publicação
VIDEO_MIN_DURATION_SECONDS = 300     # 5 minutos ou mais (tutoriais, análises, projetos)

# ── Exclusões (apenas off-topic: jogos, GTA 6, Shorts) ────────────────────────
# Aceita tutoriais e explicações com ou sem rosto, lives técnicas e entrevistas.
EXCLUDED_TERMS = [
    "gta 6", "gta6", "gta vi", "grand theft auto 6", "grand theft auto vi",
    "gameplay", "walkthrough", "playthrough", "let's play", "lets play",
    "minecraft", "roblox", "fortnite", "valorant", "free fire",
    "#shorts",
]

# ── Idiomas de busca ──────────────────────────────────────────────────────────
LANGUAGES = [
    ("pt", "BR", "Português 🇧🇷"),
    ("en", "US", "English 🇺🇸"),
    ("es", "ES", "Español 🇪🇸"),
]

# ── Termos de busca por idioma (Engenharia de Dados & temas semelhantes) ──────
# Cota: 7 termos × 3 idiomas × 2 faixas (medium + long) × 100 = 4.200 units/run
# Limite diário gratuito: 10.000 units → cabe junto com o outro Viral Finder!
SEARCH_TERMS = {
    "pt": [
        "engenharia de dados",
        "projeto engenharia de dados",
        "airflow|dbt|databricks|pyspark",
        "pipeline de dados python",
        "sql analise de dados",
        "lakehouse|bigquery|snowflake|duckdb",
        "carreira engenharia de dados",
    ],
    "en": [
        "data engineering",
        "data engineering project",
        "airflow|dbt|databricks|pyspark",
        "data pipeline python sql",
        "duckdb|polars|apache iceberg",
        "data warehouse|lakehouse|snowflake",
        "data engineer roadmap career",
    ],
    "es": [
        "ingenieria de datos",
        "proyecto ingenieria de datos",
        "airflow|dbt|databricks|pyspark",
        "pipeline de datos python",
        "sql analisis de datos",
        "data warehouse|lakehouse|etl",
        "carrera ingeniero de datos",
    ],
}

# Faixas buscadas na YouTube API para cobrir vídeos médios e longos (>= 5 min)
DURATION_BUCKETS = ["medium", "long"]

MAX_RESULTS_PER_TERM = 50

# ── Datas ─────────────────────────────────────────────────────────────────────
NOW = datetime.now(timezone.utc)
CHANNEL_MIN_CREATED    = NOW - timedelta(days=CHANNEL_MAX_AGE_DAYS)
SEARCH_PUBLISHED_AFTER = (NOW - timedelta(days=CHANNEL_MAX_AGE_DAYS)).strftime("%Y-%m-%dT%H:%M:%SZ")

# ── Saída ─────────────────────────────────────────────────────────────────────
REPORTS_DIR = "reports"

# ── Âncoras de relevância (garante foco em Dados/Tech, evita falsos positivos) ─
DATA_RELEVANCE_KEYWORDS = [
    "data engineer", "engenharia de dados", "ingenieria de datos", "ingeniería de datos",
    "engenheiro de dados", "ingeniero de datos", "analytics engineer",
    "pipeline", "etl", "elt", "airflow", "dbt", "spark", "pyspark", "kafka",
    "databricks", "snowflake", "bigquery", "redshift", "fabric", "synapse",
    "lakehouse", "data lake", "data warehouse", "iceberg", "delta lake", "hudi",
    "duckdb", "polars", "pandas", "sql", "postgres", "postgresql", "clickhouse",
    "medallion", "medalhao", "medalhão", "modelagem de dados", "data modeling",
    "dimensional", "star schema", "parquet", "dagster", "prefect", "flink",
    "debezium", "cdc", "power bi", "looker", "metabase", "tableau",
    "análise de dados", "analise de dados", "analisis de datos", "análisis de datos",
    "data analysis", "data science", "ciencia de dados", "ciência de dados",
    "ciencia de datos", "mlops", "rag", "vector database", "banco de dados",
    "database", "base de datos", "cloud data", "aws glue", "terraform",
    "docker", "kubernetes", "arquitetura de dados", "data architecture",
    "pipeline de dados", "armazenamento de dados", "estrategia de dados",
    "python para dados", "python for data", "python para datos",
]

# ── Subnichos de Engenharia de Dados (classificação + formato sugerido) ───────
DATA_SUBNICHES = [
    ("Pipelines, Spark & Orquestração", [
        "airflow", "dbt", "spark", "pyspark", "kafka", "flink", "databricks",
        "prefect", "dagster", "mage", "pipeline", "streaming", "cdc", "debezium",
        "ingestion", "ingestão", "ingestión", "orquestra", "orchestrat",
    ]),
    ("Cloud, Data Lakes & Lakehouse", [
        "lakehouse", "data lake", "datalake", "data warehouse", "warehouse",
        "snowflake", "bigquery", "redshift", "synapse", "microsoft fabric", "fabric",
        "delta lake", "iceberg", "hudi", "aws glue", "glue", "athena",
        "trino", "presto", "s3", "gcp", "azure",
    ]),
    ("SQL, Python & Stack Moderna", [
        "duckdb", "polars", "pandas", "sql", "postgres", "postgresql", "mysql",
        "clickhouse", "modelagem", "data modeling", "dimensional", "star schema",
        "medallion", "medalhao", "medalhão", "etl", "elt", "parquet", "arrow",
        "python", "banco de dados", "database",
    ]),
    ("Carreira, Portfólio & Mercado", [
        "carreira", "career", "roadmap", "vaga", "vagas", "job", "jobs",
        "salary", "salario", "salário", "salarios", "portfolio", "portfólio",
        "portafolio", "projeto", "project", "proyecto", "interview", "entrevista",
        "junior", "júnior", "senior", "sênior", "curriculo", "currículo",
        "resume", "mercado", "emprego", "empleo", "trabalho", "remote", "remoto",
    ]),
    ("BI, Analytics & IA em Dados", [
        "power bi", "powerbi", "looker", "tableau", "metabase", "superset",
        "analytics engineering", "dashboard", "kpi", "métricas", "metricas",
        "rag", "llm", "llms", "vector", "langchain", "mlops", "ai engineer",
        "inteligência artificial", "inteligencia artificial", "machine learning",
        "agente", "agents", "mcp",
    ]),
]

SUBNICHE_PRIORITY_WEIGHT = {
    "Pipelines, Spark & Orquestração": 98,
    "SQL, Python & Stack Moderna":     96,
    "Cloud, Data Lakes & Lakehouse":   95,
    "Carreira, Portfólio & Mercado":   94,
    "BI, Analytics & IA em Dados":     92,
    "Ciência & Tecnologia":            85,
    "Educação":                        85,
}

DATA_CONTENT_FORMAT = {
    "Pipelines, Spark & Orquestração": "Arquitetura na tela + diagrama do fluxo + código passo a passo",
    "Cloud, Data Lakes & Lakehouse":   "Comparativo de custo/performance + desenho de arquitetura cloud",
    "SQL, Python & Stack Moderna":     "Benchmark prático + antes/depois + truques de otimização",
    "Carreira, Portfólio & Mercado":   "Projeto end-to-end para GitHub + guia realista do mercado",
    "BI, Analytics & IA em Dados":     "Caso real de negócio + pipeline até o dashboard ou agente de IA",
}
