import os
from datetime import datetime, timedelta, timezone

# ── API ───────────────────────────────────────────────────────────────────────
YOUTUBE_API_KEY = os.environ.get("YOUTUBE_API_KEY", "")

# ── Critérios de qualidade (ampliados para capturar mais vídeos de Dados) ─────
CHANNEL_MAX_AGE_DAYS       = 365     # canais criados há no máximo 1 ano
VIDEO_MIN_VIEWS            = 5_000   # mínimo de 5k views por vídeo
VIDEO_MIN_VIEWS_PER_DAY    = 100     # velocidade média mínima desde a publicação
VIDEO_MIN_DURATION_SECONDS = 300     # 5 minutos ou mais

# ── Exclusões (off-topic que nunca é engenharia de dados) ─────────────────────
EXCLUDED_TERMS = [
    # Jogos
    "gta 6", "gta6", "gta vi", "grand theft auto",
    "gameplay", "walkthrough", "playthrough", "let's play", "lets play",
    "minecraft", "roblox", "fortnite", "valorant", "free fire",
    # Shorts / música / entretenimento
    "#shorts",
    # Artesanato / crafts (snowflake falso positivo)
    "paper snowflake", "origami", "christmas craft", "christmas decoration",
    "diy craft", "how to make paper",
    # Flocos de neve literais
    "snowflake mystery", "snowflake weighs", "golden snowflake",
    # K-pop / fandom (snowflake falso positivo)
    "taekook", "fypp", "#fyp", "kpop", "k-pop", "fancam",
    "jeon", "chateau_d", "bts",
    # Política (snowflake como gíria)
    "crowder", "ben shapiro", "white male", "liberal snowflake",
    "owns snowflake", "crushes snowflake", "destroys snowflake",
]

# ── Idiomas de busca ──────────────────────────────────────────────────────────
LANGUAGES = [
    ("pt", "BR", "Português 🇧🇷"),
    ("en", "US", "English 🇺🇸"),
    ("es", "ES", "Español 🇪🇸"),
]

# ── Termos de busca por idioma ────────────────────────────────────────────────
# IMPORTANTE: termos compostos e específicos para evitar falsos positivos.
# Cota: 7 termos × 3 idiomas × 2 faixas (medium + long) × 100 = 4.200 units/run
SEARCH_TERMS = {
    "pt": [
        "engenharia de dados tutorial",
        "projeto engenharia de dados python",
        "pipeline de dados airflow dbt",
        "pyspark databricks tutorial",
        "sql para engenharia de dados",
        "data warehouse lakehouse bigquery",
        "carreira engenheiro de dados roadmap",
    ],
    "en": [
        "data engineering tutorial project",
        "data pipeline airflow dbt tutorial",
        "pyspark databricks data engineering",
        "data warehouse snowflake sql tutorial",
        "duckdb polars modern data stack",
        "data engineer roadmap portfolio",
        "analytics engineering data modeling",
    ],
    "es": [
        "ingenieria de datos tutorial",
        "pipeline de datos python airflow",
        "pyspark databricks tutorial datos",
        "data warehouse sql ingenieria datos",
        "carrera ingeniero de datos roadmap",
        "etl elt modelado de datos",
        "analisis de datos sql python",
    ],
}

# Faixas buscadas na YouTube API (médios 4-20 min + longos >20 min)
DURATION_BUCKETS = ["medium", "long"]

MAX_RESULTS_PER_TERM = 50

# ── Datas ─────────────────────────────────────────────────────────────────────
NOW = datetime.now(timezone.utc)
CHANNEL_MIN_CREATED    = NOW - timedelta(days=CHANNEL_MAX_AGE_DAYS)
SEARCH_PUBLISHED_AFTER = (NOW - timedelta(days=CHANNEL_MAX_AGE_DAYS)).strftime("%Y-%m-%dT%H:%M:%SZ")

# ── Saída ─────────────────────────────────────────────────────────────────────
REPORTS_DIR = "reports"

# ── Keywords de relevância ────────────────────────────────────────────────────
# FORTES: 1 match = vídeo é de dados (termos inequívocos)
STRONG_RELEVANCE = [
    # Profissão
    "data engineer", "engenharia de dados", "engenheiro de dados",
    "ingenieria de datos", "ingeniería de datos", "ingeniero de datos",
    "analytics engineer", "analytics engineering",
    # Ferramentas core inequívocas
    "airflow", "apache airflow", "dbt", "dbt core", "dbt cloud",
    "databricks", "pyspark", "apache spark data",
    "apache kafka", "kafka streams", "confluent",
    "dagster", "prefect", "mage ai", "apache flink",
    "apache iceberg", "delta lake", "apache hudi",
    "duckdb", "polars dataframe", "clickhouse",
    "apache arrow",
    # Conceitos core inequívocos
    "data warehouse", "data lake", "datalake", "lakehouse",
    "data lakehouse", "medallion architecture", "arquitetura medallion",
    "data modeling", "modelagem de dados", "modelado de datos",
    "dimensional modeling", "modelagem dimensional",
    "star schema", "snowflake schema",
    "etl pipeline", "elt pipeline",
    "pipeline de dados", "data pipeline",
    "modern data stack",
    "data mesh", "data fabric architecture",
    "data governance", "governança de dados",
    "data catalog", "catálogo de dados",
    "data quality", "qualidade de dados",
    "data observability", "observabilidade de dados",
    # Plataformas cloud de dados
    "bigquery", "big query",
    "redshift", "amazon redshift",
    "snowflake data", "snowflake warehouse", "snowflake sql",
    "snowflake cloud", "snowflake tutorial data",
    "microsoft fabric data", "azure synapse",
    "aws glue", "google cloud data",
    "fivetran", "airbyte", "stitch data",
    # CDC / streaming de dados
    "debezium", "change data capture data",
    # Orquestração
    "orquestração de dados", "orquestracion de datos",
    "data orchestration",
]

# FRACAS: precisam de 2+ matches simultâneos (termos ambíguos isolados)
WEAK_RELEVANCE = [
    "python", "sql", "postgres", "postgresql", "mysql",
    "docker", "kubernetes", "terraform",
    "pipeline", "etl", "elt", "cdc",
    "spark", "kafka", "iceberg", "delta",
    "snowflake", "fabric", "glue", "athena",
    "parquet", "avro", "orc",
    "dashboard", "power bi", "powerbi", "tableau", "looker", "metabase",
    "dados", "datos", "data",
    "cloud", "aws", "gcp", "azure",
    "batch", "streaming", "ingestão", "ingestion",
    "warehouse", "lake",
    "mlops", "machine learning", "rag", "llm", "vector database",
    "pandas", "polars", "arrow",
    "api", "json", "csv",
    "schedul", "workflow", "dag",
    "modelo", "modelo de dados",
    "análise", "analise", "analisis", "análisis",
]

# ── Subnichos de Engenharia de Dados ──────────────────────────────────────────
# (classificação só roda em vídeos já aprovados pelo filtro de relevância)
DATA_SUBNICHES = [
    ("Pipelines, Spark & Orquestração", [
        "airflow", "dbt", "apache spark", "pyspark", "kafka", "flink",
        "databricks", "prefect", "dagster", "mage",
        "data pipeline", "pipeline de dados", "streaming",
        "cdc", "debezium", "orquestra", "orchestrat",
        "etl", "elt", "ingestão", "ingestion", "batch",
    ]),
    ("Cloud, Data Lakes & Lakehouse", [
        "lakehouse", "data lake", "datalake", "data warehouse", "warehouse",
        "snowflake data", "snowflake sql", "snowflake warehouse",
        "bigquery", "big query", "redshift", "synapse",
        "microsoft fabric", "delta lake", "apache iceberg", "apache hudi",
        "aws glue", "athena", "s3 data", "gcp data", "azure data",
        "fivetran", "airbyte", "stitch",
    ]),
    ("SQL, Python & Stack Moderna", [
        "duckdb", "polars", "pandas", "sql tutorial", "sql para",
        "postgres", "postgresql", "mysql", "clickhouse",
        "modelagem", "data modeling", "dimensional",
        "star schema", "medallion", "parquet", "apache arrow",
        "python para dados", "python data", "modern data stack",
    ]),
    ("Carreira, Portfólio & Mercado", [
        "carreira", "career", "roadmap", "vaga", "vagas", "job", "jobs",
        "salary", "salario", "salário",
        "portfolio", "portfólio", "portafolio",
        "projeto", "project", "proyecto",
        "interview", "entrevista",
        "junior", "senior", "curriculo", "resume",
        "mercado", "emprego", "data engineer road",
    ]),
    ("BI, Analytics & IA em Dados", [
        "power bi", "powerbi", "looker", "tableau", "metabase", "superset",
        "analytics engineering", "dashboard", "kpi",
        "rag pipeline", "llm data", "vector database",
        "mlops", "machine learning pipeline",
        "data quality", "data governance", "data catalog",
        "data observability",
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
