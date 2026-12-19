<a href="https://aryan-midnight-sapphire.arianmalik377.chatgpt.site/"><img src="./assets/header.svg" width="100%" alt="Muhammad Aryan · AI engineering. Byte says no Friday deploys. Miso presses the button anyway. Play their story."></a>

<p align="center">
  <a href="https://aryan-midnight-sapphire.arianmalik377.chatgpt.site/#story"><strong>▶ Play Byte &amp; Miso</strong></a> &nbsp; · &nbsp;
  <a href="#projects"><strong>Projects</strong></a> &nbsp; · &nbsp;
  <a href="#tech-stack"><strong>Tech stack</strong></a> &nbsp; · &nbsp;
  <a href="#inference-challenge"><strong>Inference challenge</strong></a> &nbsp; · &nbsp;
  <a href="#public-activity"><strong>Activity</strong></a>
</p>

I’m **Muhammad Aryan**, an AI student at the **University of Central Punjab**. I build tools that let you check an AI answer against the page or database record it came from. I’m also exploring how to run language models faster with less memory.

<details>
<summary><strong>Byte’s incident report</strong> &nbsp;·&nbsp; Who gave the cat production access?</summary>

**4:59 PM** &nbsp; Byte requested a second pair of eyes.  
**5:00 PM** &nbsp; Miso supplied a paw.  
**5:01 PM** &nbsp; All tests passed. The laptop was off.

[Choose a different ending](https://aryan-midnight-sapphire.arianmalik377.chatgpt.site/#story) &nbsp;·&nbsp; [Get a clue for the secret ending](https://aryan-midnight-sapphire.arianmalik377.chatgpt.site/#endings)

</details>

## <img src="./assets/sections/projects.svg" alt="" width="37" align="absmiddle">Projects

<p align="center">
  <a href="https://github.com/muhammadaryan377/ARIA-Final-year"><img src="./assets/projects/aria.svg" width="100%" alt="ARIA · Ask questions about PDFs, CSVs and databases. Open the repository."></a>
</p>

<p align="center">
  <a href="https://github.com/muhammadaryan377/tryora"><img src="./assets/projects/visully.svg" width="49%" alt="Visully · Preview furniture in your room. Open the repository."></a>
  <a href="https://github.com/muhammadaryan377/psx-market-intelligence"><img src="./assets/projects/psx.svg" width="49%" alt="PSX Market Intelligence · Simulated streaming market data. Open the repository."></a>
</p>

<details>
<summary><strong>ARIA</strong> &nbsp;·&nbsp; How do you check an answer against the original PDF?</summary>

I work on document retrieval and CSV ingestion for our final-year project. We keep the page number when we split a PDF into passages, so readers can go straight from an answer to its source.

[Try a sample report](https://aryan-midnight-sapphire.arianmalik377.chatgpt.site/#aria) &nbsp;·&nbsp; [Explore ARIA](https://github.com/muhammadaryan377/ARIA-Final-year) &nbsp;·&nbsp; [PDF processing](https://github.com/muhammadaryan377/ARIA-Final-year/tree/main/document_processor) &nbsp;·&nbsp; [CSV validation](https://github.com/muhammadaryan377/ARIA-Final-year/blob/main/csv_engine/handler.py)

</details>

<details>
<summary><strong>Visully</strong> &nbsp;·&nbsp; What happens when you try a different fabric?</summary>

You can upload a photo of your room and preview the same piece of furniture in several colours. The Shopify app keeps the room photo between previews and clears it when you switch rooms.

[Change the fabric](https://aryan-midnight-sapphire.arianmalik377.chatgpt.site/#visully) &nbsp;·&nbsp; [Explore Visully](https://github.com/muhammadaryan377/tryora) &nbsp;·&nbsp; [Storefront](https://github.com/muhammadaryan377/tryora/blob/main/packages/storefront/src/main.ts) &nbsp;·&nbsp; [Preview flow](https://github.com/muhammadaryan377/tryora/blob/main/packages/core/src/flow.ts)

</details>

<details>
<summary><strong>PSX</strong> &nbsp;·&nbsp; How does a simulated price update move through Kafka and Spark?</summary>

Every two seconds, a Python producer samples Pakistan Stock Exchange data and simulates a change in price and volume. Spark reads each Kafka message and turns it into a structured record.

[Step through a price update](https://aryan-midnight-sapphire.arianmalik377.chatgpt.site/#psx) &nbsp;·&nbsp; [Explore PSX](https://github.com/muhammadaryan377/psx-market-intelligence) &nbsp;·&nbsp; [Kafka producer](https://github.com/muhammadaryan377/psx-market-intelligence/blob/main/kafka_layer/producer.py) &nbsp;·&nbsp; [Spark processor](https://github.com/muhammadaryan377/psx-market-intelligence/blob/main/spark_layer/stream_processor.py)

</details>

## <img src="./assets/sections/stack.svg" alt="" width="37" align="absmiddle">Tech stack

Select a tool to open the code where I use it.

<p align="center">
  <a href="https://github.com/muhammadaryan377/ARIA-Final-year/blob/main/document_processor/chunking.py"><img src="./assets/tools/python.svg" width="94" alt="Python · PDF chunking" title="Python · PDF chunking"></a>
  <a href="https://github.com/muhammadaryan377/deep-learning-internals/blob/main/Notebook_08_Transformer_Internals_Attention_QKV_Residuals_and_LayerNorm.ipynb"><img src="./assets/tools/pytorch.svg" width="94" alt="PyTorch · Transformer notebook" title="PyTorch · Transformer notebook"></a>
  <a href="https://github.com/muhammadaryan377/ARIA-Final-year/blob/main/app.py"><img src="./assets/tools/fastapi.svg" width="94" alt="FastAPI · ARIA API" title="FastAPI · ARIA API"></a>
  <a href="https://github.com/muhammadaryan377/rag-vector-assistant/blob/main/app/db.py"><img src="./assets/tools/postgresql.svg" width="94" alt="PostgreSQL · Vector search" title="PostgreSQL · Vector search"></a>
  <a href="https://github.com/muhammadaryan377/ARIA-Final-year/blob/main/aria-frontend/src/figma/components/DocumentChat.tsx"><img src="./assets/tools/react.svg" width="94" alt="React · Document chat" title="React · Document chat"></a>
  <a href="https://github.com/muhammadaryan377/tryora/blob/main/packages/core/src/flow.ts"><img src="./assets/tools/typescript.svg" width="94" alt="TypeScript · Shopify preview flow" title="TypeScript · Shopify preview flow"></a>
</p>

## <img src="./assets/sections/challenge.svg" alt="" width="37" align="absmiddle">Inference challenge

Miso pastes the same prompt twice. It grows from **2,048 to 4,096 tokens**. For one self-attention head, what happens to the number of entries in the full score matrix?

<details>
<summary><strong>2×</strong> as many entries</summary>

**Byte** &nbsp; You doubled the rows. What happens to the columns when every query has twice as many keys?

</details>

<details>
<summary><strong>4×</strong> as many entries</summary>

**Miso** &nbsp; “Four times the scores? I only hit paste once.”

The matrix has one row and one column per token. Double both dimensions and four copies of the original square fit inside the new one.

<img src="./assets/attention.svg" width="100%" alt="2,048 squared gives 4,194,304 scores. 4,096 squared gives 16,777,216 scores. Each tile represents 512 queries by 512 keys.">

This counts scores in the full matrix. Runtime and cost depend on the implementation and hardware.

</details>

[Try the interactive matrix](https://aryan-midnight-sapphire.arianmalik377.chatgpt.site/#playground) &nbsp;·&nbsp; [Open the PyTorch notebook](https://github.com/muhammadaryan377/deep-learning-internals/blob/main/Notebook_08_Transformer_Internals_Attention_QKV_Residuals_and_LayerNorm.ipynb) &nbsp;·&nbsp; [Browse the notebooks](https://github.com/muhammadaryan377/deep-learning-internals)

## <img src="./assets/sections/activity.svg" alt="" width="37" align="absmiddle">Public activity

<img src="./assets/activity.svg" width="100%" alt="GitHub contributions, active days, longest streak and public repositories, with a daily contribution calendar">

<sub>Updated daily from GitHub’s public contribution data. &nbsp; [View the workflow](https://github.com/muhammadaryan377/muhammadaryan377/actions/workflows/activity.yml)</sub>

<p align="center"><a href="https://github.com/muhammadaryan377?tab=repositories">All repositories</a> &nbsp; · &nbsp; <a href="https://aryan-midnight-sapphire.arianmalik377.chatgpt.site/">Interactive portfolio</a></p>
