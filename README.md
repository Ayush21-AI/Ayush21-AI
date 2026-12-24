<!-- log:start -->
<picture>
<source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/log-narrow-dark.svg">
<source media="(max-width: 600px)" srcset="assets/log-narrow-light.svg">
<source media="(prefers-color-scheme: dark)" srcset="assets/log-dark.svg">
<img src="assets/log-light.svg" width="100%" alt="Ayush Gour. Agentic AI, Data Engineering and Software Backend Engineer. Scala, Python and SQL. Merged pull requests: LLM4S 48, Apache Sedona 23, toon4s 11, PyIceberg 3, Metals 3, Ox 2, tapir 2, smithy4s 1">
</picture>
<!-- log:end -->

I'm an agentic AI, Data and Software Backend engineer. I build data pipelines, backend services and LLM tools in Scala, Python and SQL.

I've built pipelines and backends for about nine years: Spark and Hive first, then an equity swaps trading platform, then payment services and Spark ETL and now Azure Data Engineering and API development.

I'm an **AWS Certified Machine Learning Engineer - Associate**, and I have an **M.Tech** in **Artificial Intelligence and Data Science**.

Since December 2026 I also contribute to open source. So far <!-- total:start -->100+<!-- total:end --> of my pull requests are merged in <!-- projects:start -->8<!-- projects:end --> projects: <!-- links:start -->[LLM4S](https://github.com/llm4s/llm4s/pulls?q=is%3Apr+is%3Amerged+author%3AAyush21-AI), [Apache Sedona](https://github.com/apache/sedona/pulls?q=is%3Apr+is%3Amerged+author%3AAyush21-AI), [toon4s](https://github.com/com-vitthalmirji/toon4s/pulls?q=is%3Apr+is%3Amerged+author%3AAyush21-AI), [PyIceberg](https://github.com/apache/iceberg-python/pulls?q=is%3Apr+is%3Amerged+author%3AAyush21-AI), [Metals](https://github.com/scalameta/metals/pulls?q=is%3Apr+is%3Amerged+author%3AAyush21-AI), [Ox](https://github.com/softwaremill/ox/pulls?q=is%3Apr+is%3Amerged+author%3AAyush21-AI), [tapir](https://github.com/softwaremill/tapir/pulls?q=is%3Apr+is%3Amerged+author%3AAyush21-AI), [smithy4s](https://github.com/disneystreaming/smithy4s/pulls?q=is%3Apr+is%3Amerged+author%3AAyush21-AI)<!-- links:end -->. The largest part is in LLM4S, a Scala toolkit for LLM applications, where I work on agents, RAG and MCP.

Many of these fixes start with a bug I find myself. I've opened <!-- issues:start -->60<!-- issues:end --> issues in the same time, and <!-- resolved:start -->45<!-- resolved:end --> of them are resolved.

[LinkedIn](https://www.linkedin.com/in/ayushgour/)

## Agentic Data Engineering

AI Agents can write SQL and pipelines now. I care about the layers around them that keep the data safe.

| Layer | What I've worked on |
| --- | --- |
| Table formats | Spark ETL on Delta Lake. Clearer [conflict errors](https://github.com/apache/iceberg-python/pull/4779) in PyIceberg. |
| Compute | Spark, Spark SQL and Hive pipelines. SQL functions in [Apache Sedona](https://github.com/apache/sedona/pulls?q=is%3Apr+is%3Amerged+author%3AAyush21-AI). |
| Agent tools | A clean shutdown for the [MCP server](https://github.com/llm4s/llm4s/pull/4000) and the [MCP clients](https://github.com/llm4s/llm4s/pull/4002) in LLM4S. |
| Sandboxes | The LLM4S runner for code a model writes: its [timeouts](https://github.com/llm4s/llm4s/pull/3995), and [stopping every process](https://github.com/llm4s/llm4s/pull/4020). |
| Cloud | AWS, with the Machine Learning Engineer certificate. [Helm values](https://github.com/Ayush21-AI/DocuMind/blob/main/ocr/helm/defaults.yaml) for Kubernetes on Azure in DocuMind. |
| Models | A local LLM with Ollama in [DocuMind](https://github.com/Ayush21-AI/DocuMind). |
| Evals and tracing | LLM4S's [RAG judges](https://github.com/llm4s/llm4s/pull/4044) read an answer as data, not as instructions. Failed agent runs [show up as errors](https://github.com/llm4s/llm4s/pull/4328) in the trace. |

My rules for an agent that works on data:

- It proposes and a person merges. It gets more freedom later, one pipeline at a time.
- It writes to staging first. Data contracts and tests decide what gets published.
- Its permissions live outside the prompt, and every write can be rolled back.

## What I use

<!-- stack:start -->
<picture>
<source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/stack-narrow-dark.svg">
<source media="(max-width: 600px)" srcset="assets/stack-narrow-light.svg">
<source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg">
<img src="assets/stack-light.svg" width="100%" alt="Scala, Python, SQL, Java, Spark, Kafka, Databricks, Hive, Cassandra, MongoDB, pandas, NumPy, Plotly, scikit-learn, OpenCV, PyTorch, Ollama, Gradio, FastAPI, Docker, Kubernetes, Helm, Jenkins, Git">
</picture>
<!-- stack:end -->

- **Agentic AI:** AI Agents, RAG and MCP in LLM4S, local LLMs with Ollama
- **Data Engineering:** Spark, Flink, Delta Lake, Kafka, Databricks, Airflow, Cassandra, MongoDB, Oracle, PostgreSQL
- **Data Analysis and ML:** Pandas, NumPy, Scikit-learn, Matplotlib, Plotly, OpenCV, PyTorch
- **Software Backends:** Python (FastAPI, Django), Scala (Akka/Pekko, Http4s, Play) Spring Boot, Rust (Actix Web, Tokio), Cats/Cats Effect, FS2, tapir
- **Cloud:** AWS, Databricks, Docker, and Kubernetes on Azure with Helm
- **APIs & Authentication:** REST, GraphQL, gRPC, secured via OAuth 2.0, JWT, or OpenID Connect

## My own projects

- [DocuMind](https://github.com/Ayush21-AI/DocuMind) (Python, FastAPI) reads invoices and receipts with OCR and a local LLM. Every field gets a confidence score, and nothing leaves your machine.
- [CIFAR-10 benchmark](https://github.com/Ayush21-AI/ML_MTech_Project) (Python, PyTorch) trains four image models with one recipe, so the comparison is fair: ConvMixer, a patch-based CNN, a Vision Transformer and ResNet-18.

## Research

First author of two book chapters on image classification with patch-based CNNs. I presented the work at the conferences ICDAM 2023 and AIAMMS 2023.

- [Novel Framework for Image Classification Based on Patch-Based CNN Model](https://doi.org/10.1007/978-981-99-6547-2_25), Springer, 2024
- [Patch-Based Medical Image Classification Using Convolutional Neural Networks](https://doi.org/10.1201/9781003467281-20), CRC Press, 2025

## Certificates and study

- AWS Certified Machine Learning Engineer - Associate
- Lightbend Scala Language Professional, levels 1 and 2
- M.Tech in Artificial Intelligence and Data Science
