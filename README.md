# DE Development Setup

A starter kit for setting up a **data engineering / big data development environment** with Docker and useful project templates.

This repo contains quickly bootstrap new projects with:
- **Dockerized big data stack**: Hadoop (YARN + HDFS), Hive, Spark, etc.
- **Developer tooling templates**: `.gitignore`, `pre-commit`, code formatters, linters, etc.
- **Configs for Python tooling**: Ruff, Black, isort, etc.

---

## Components

- **Hadoop Cluster** (YARN, HDFS)
- **Hive Metastore + HiveServer2**
- **Spark** (standalone or on YARN)

All components are containerized for easy local setup.

---

## Developer Tools

- **`.gitignore`**  
  - Generate language/framework specific ignores at [toptal/gitignore](https://www.toptal.com/developers/gitignore)
  - Example:
    ```bash
    curl -s https://www.toptal.com/developers/gitignore/api/python,dbt,airflow,vscode > .gitignore
    ```

- **Pre-commit Hooks**
  - [pre-commit](https://pre-commit.com/) for auto-formatting, linting, and safety checks.
  - Includes hooks for Black, Ruff, isort, trailing whitespace cleanup, etc.

- **Ruff**
  - [ruff](https://github.com/astral-sh/ruff) — lightning-fast Python linter & formatter.

- **Black**
  - Opinionated code formatter for Python.

- **isort**
  - Automatically sort and format imports.

## Repo Layout
```
de-dev-setup/
│── docker/ # Docker Compose files for Hadoop, Hive, Spark...
│── templates/ # Starter configs (.gitignore, pre-commit, ruff, black, etc.)
│── README.md
│── CHANGELOG.md # Version history
│── LICENSE # License file
```

---

## Quick Start

```bash
# Clone repo
git clone https://github.com/your-org/de-dev-setup.git
cd de-dev-setup

# Spin up Hadoop + Hive + Spark
docker-compose -f docker/hadoop-hive-spark.yml up -d

# Install pre-commit hooks
pip install pre-commit
pre-commit install
```

---

---
https://github.com/Narius2030/Setup-Big-Data-Services.git

### Author
__Maintained by Quoc Nguyen__
- GitHub: [@quocnguyenx43](https://github.com/quocnguyenx43/)
- LinkedIn: [@quocnguyenx43](https://www.linkedin.com/in/quocnguyenx43/)
- Email: [quocnguyenx43@gmail.com](mailto:{quocnguyenx43@gmail.com})
