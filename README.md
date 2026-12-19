<img src="./assets/header.svg" width="100%" alt="Muhammad Aryan · AI engineering · AI agents, retrieval and inference">

<p align="center">
  <a href="#projects"><strong>Projects</strong></a> &nbsp; · &nbsp;
  <a href="#inference-challenge"><strong>Inference challenge</strong></a> &nbsp; · &nbsp;
  <a href="#public-activity"><strong>Activity</strong></a> &nbsp; · &nbsp;
  <a href="https://github.com/muhammadaryan377?tab=repositories"><strong>All repositories ↗</strong></a>
</p>

I study AI at the **University of Central Punjab**. I build tools that let people ask questions about their data and check the sources behind each answer. I’m also exploring how to run language models with less memory and lower latency.

<p align="center">
  <a href="https://github.com/muhammadaryan377/ARIA-Final-year/blob/main/document_processor/chunking.py"><img src="./assets/tools/python.svg" width="94" alt="Python · PDF chunking" title="Python · PDF chunking"></a>
  <a href="https://github.com/muhammadaryan377/deep-learning-internals/blob/main/Notebook_08_Transformer_Internals_Attention_QKV_Residuals_and_LayerNorm.ipynb"><img src="./assets/tools/pytorch.svg" width="94" alt="PyTorch · Transformer notebook" title="PyTorch · Transformer notebook"></a>
  <a href="https://github.com/muhammadaryan377/ARIA-Final-year/blob/main/app.py"><img src="./assets/tools/fastapi.svg" width="94" alt="FastAPI · ARIA API" title="FastAPI · ARIA API"></a>
  <a href="https://github.com/muhammadaryan377/rag-vector-assistant/blob/main/app/db.py"><img src="./assets/tools/postgresql.svg" width="94" alt="PostgreSQL · Vector search" title="PostgreSQL · Vector search"></a>
  <a href="https://github.com/muhammadaryan377/ARIA-Final-year/blob/main/aria-frontend/src/figma/components/DocumentChat.tsx"><img src="./assets/tools/react.svg" width="94" alt="React · Document chat" title="React · Document chat"></a>
  <a href="https://github.com/muhammadaryan377/tryora/blob/main/packages/core/src/flow.ts"><img src="./assets/tools/typescript.svg" width="94" alt="TypeScript · Shopify preview flow" title="TypeScript · Shopify preview flow"></a>
</p>

## Projects

<details open>
<summary><strong>ARIA</strong> &nbsp;·&nbsp; Ask questions across PDFs, CSVs and databases</summary>

For our final-year project, I work on document retrieval and CSV ingestion. When ARIA splits a report into passages, it keeps track of the page each passage came from. That lets you check an answer against the original document.

[Explore ARIA](https://github.com/muhammadaryan377/ARIA-Final-year) &nbsp;·&nbsp; [PDF processing](https://github.com/muhammadaryan377/ARIA-Final-year/tree/main/document_processor) &nbsp;·&nbsp; [CSV validation](https://github.com/muhammadaryan377/ARIA-Final-year/blob/main/csv_engine/handler.py)

</details>

<details>
<summary><strong>Visully</strong> &nbsp;·&nbsp; Preview furniture in a photo of your room</summary>

A Shopify shopper can upload a room photo and try a different fabric or colour on the same piece of furniture. The app keeps the photo between previews and clears it when the shopper switches rooms.

[Explore Visully](https://github.com/muhammadaryan377/tryora) &nbsp;·&nbsp; [Storefront](https://github.com/muhammadaryan377/tryora/blob/main/packages/storefront/src/main.ts) &nbsp;·&nbsp; [Preview flow](https://github.com/muhammadaryan377/tryora/blob/main/packages/core/src/flow.ts)

</details>

<details>
<summary><strong>PSX Market Intelligence</strong> &nbsp;·&nbsp; Stream simulated stock prices with Kafka and Spark</summary>

Every two seconds, a Python producer samples a row of Pakistan Stock Exchange data and simulates a change in price and volume. Spark reads the Kafka messages and turns each update into a structured record.

[Explore PSX](https://github.com/muhammadaryan377/psx-market-intelligence) &nbsp;·&nbsp; [Kafka producer](https://github.com/muhammadaryan377/psx-market-intelligence/blob/main/kafka_layer/producer.py) &nbsp;·&nbsp; [Spark processor](https://github.com/muhammadaryan377/psx-market-intelligence/blob/main/spark_layer/stream_processor.py)

</details>

## Inference challenge

A prompt grows from **2,048 to 4,096 tokens**. For one self-attention head, what happens to the number of entries in the full score matrix?

<details>
<summary><strong>2×</strong> as many entries</summary>

The number of queries doubles. Each query also has twice as many keys to compare against. Try counting both dimensions.

</details>

<details>
<summary><strong>4×</strong> as many entries</summary>

**Exactly.** Each token gets a row and a column. The matrix grows from 2,048² (about 4.2 million entries) to 4,096² (about 16.8 million). That’s the size of the full matrix. Actual runtime depends on the implementation and hardware.

</details>

[See the calculation in my PyTorch notebook](https://github.com/muhammadaryan377/deep-learning-internals/blob/main/Notebook_08_Transformer_Internals_Attention_QKV_Residuals_and_LayerNorm.ipynb) &nbsp;·&nbsp; [Browse the notebooks](https://github.com/muhammadaryan377/deep-learning-internals)

## Public activity

<img src="./assets/activity.svg" width="100%" alt="GitHub contributions, active days, longest streak and public repositories, with a daily contribution calendar">

<sub>Updated daily from GitHub’s public contribution data. &nbsp; [View the workflow](https://github.com/muhammadaryan377/muhammadaryan377/actions/workflows/activity.yml)</sub>
