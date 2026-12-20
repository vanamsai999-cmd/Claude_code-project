# Part 9: Generative AI, LLMs, LangChain and RAG

## 9.1 From RNNs to Transformers ("Attention Is All You Need", 2017)

RNNs process tokens one at a time, so they are slow and forget long-range context. The **Transformer** processes all tokens in parallel and lets every token look directly at every other token through **self-attention**.

**Pipeline:** text → **tokens** (sub-word pieces; about 0.75 words per token) → **embeddings** (vectors) + **positional encodings** (order information) → $N$ × [multi-head self-attention → feed-forward] with residual connections and layer norm → output probabilities over the vocabulary.

### Scaled dot-product attention

$$\text{Attention}(Q, K, V) = \text{softmax}\!\left(\frac{QK^T}{\sqrt{d_k}}\right)V.$$

Each token's embedding is projected into a **query** (what am I looking for?), a **key** (what do I contain?) and a **value** (what do I pass on?). Scores are query·key, scaled by $\sqrt{d_k}$ so the softmax doesn't saturate, turned into weights by softmax, and used to average the values.

**Worked example** (3 tokens, $d_k = 2$, with $Q = K$ for simplicity):

$$Q = K = \begin{pmatrix}1&0\\0&1\\1&1\end{pmatrix}, \qquad V = \begin{pmatrix}1&2\\3&4\\5&6\end{pmatrix}.$$

**Step 1: the scores.** $QK^T/\sqrt 2$. Row 1 is $(1, 0, 1)/1.414 = (0.707, 0, 0.707)$, and so on:
$$S = \begin{pmatrix}0.707&0&0.707\\0&0.707&0.707\\0.707&0.707&1.414\end{pmatrix}.$$

**Step 2: row-wise softmax.**

- Row 1: $e^{0.707} = 2.028$ and $e^0 = 1$, so the row is $(2.028, 1, 2.028)/5.056 = (0.401, 0.198, 0.401)$.
- Row 3: $(2.028, 2.028, 4.113)/8.169 = (0.248, 0.248, 0.503)$.

**Step 3: weighted sum of the values.**

- Token 1's output: $0.401(1, 2) + 0.198(3, 4) + 0.401(5, 6) = (3.00, 4.00)$.
- Token 3's output: $(3.51, 4.51)$. Token 3 attends most to itself, and its output leans towards $V_3$.

**Multi-head attention** runs $h$ attention heads in parallel, each with its own $W_Q$, $W_K$, $W_V$ (so each can track different relations: syntax, coreference and so on), then concatenates them. **Decoder-only** models (GPT, Llama) use *causal masking*: each token sees only the tokens before it. They are trained to **predict the next token**.

### How an LLM is built

1. **Pre-training** on trillions of tokens with next-token prediction, which yields a base model.
2. **Supervised fine-tuning** on instruction–response pairs.
3. **Preference tuning** (RLHF/DPO) for helpfulness and safety.

At inference time, the model samples one token at a time. **Temperature** $T$ rescales the logits ($p_k \propto e^{z_k/T}$): low $T$ is deterministic and factual; high $T$ is creative. Top-p (nucleus) sampling restricts choices to the smallest set of tokens whose probability sums to $p$. The **context window** is the maximum number of tokens the model can see. **Hallucination** is fluent but false output, and it is the main reason RAG exists.

## 9.2 Embeddings and similarity

An **embedding** maps text to a dense vector whose geometry encodes meaning: similar meanings give nearby vectors. The course uses `sentence-transformers` (`all-MiniLM-L6-v2`, 384 dimensions).

**Cosine similarity**:
$$\cos\theta = \frac{a \cdot b}{\lVert a\rVert\,\lVert b\rVert} \in [-1, 1].$$

*Example:* $a = (1, 2, 3)$, $b = (2, 4, 5)$, $c = (-1, 0, 2)$.

- $a \cdot b = 2 + 8 + 15 = 25$, $\lVert a\rVert = \sqrt{14} = 3.742$, $\lVert b\rVert = \sqrt{45} = 6.708$, so $\cos(a, b) = 25/25.10 = 0.996$: almost the same direction, i.e. very similar meaning.
- $\cos(a, c) = \dfrac{-1 + 0 + 6}{3.742 \times 2.236} = 0.598$: less similar.

| Measure | Formula | Note |
|---|---|---|
| Cosine | $\frac{a\cdot b}{\lVert a\rVert\lVert b\rVert}$ | ignores length; the standard for text |
| Dot product | $a \cdot b$ | equals cosine when vectors are normalised |
| Euclidean (L2) | $\lVert a - b\rVert$ | for normalised vectors, $\lVert a-b\rVert^2 = 2 - 2\cos$, so it gives the same ranking |

```python
from sentence_transformers import SentenceTransformer, util
model = SentenceTransformer("all-MiniLM-L6-v2")
emb = model.encode(["How do I reset my password?", "Forgot my login details", "Best pizza in Lancaster"],
                   normalize_embeddings=True)
print(emb.shape)                       # (3, 384)
print(util.cos_sim(emb, emb))          # sentences 1 and 2 are high; 3 is low
```

## 9.3 Vector databases and similarity search

Comparing a query with *every* stored vector (brute force) costs $O(n \cdot d)$. Vector databases index the vectors for fast **approximate nearest-neighbour (ANN)** search.

| Index / database | How it works | In the course |
|---|---|---|
| **FAISS `IndexFlatL2` / `IndexFlatIP`** | exact brute force; the accuracy baseline | `FAISS FLAT INDEX SEARCH` |
| **FAISS HNSW** | Hierarchical Navigable Small-World graph: greedy search from a sparse top layer down to dense lower layers; about $O(\log n)$ | `FAISS HNSW SEARCH` |
| IVF | cluster the vectors (k-means), then search only the nearest clusters | – |
| **Pinecone** | managed cloud vector DB (serverless index, metadata filtering) | `PineConeVectorDB` |
| **ChromaDB** | open-source local DB with a simple Python API | `Vector_DB_Chroma_DB` |
| **Redis** | in-memory store with a vector search module | `Redis_VectorDB` |

```python
import faiss, numpy as np
docs = ["RAG reduces hallucination", "FAISS searches vectors", "Pandas cleans tables"]
X = model.encode(docs, normalize_embeddings=True).astype("float32")
index = faiss.IndexFlatIP(X.shape[1])          # inner product = cosine on normalised vectors
index.add(X)
q = model.encode(["how to stop LLMs making things up"], normalize_embeddings=True).astype("float32")
scores, ids = index.search(q, k=2)
print([docs[i] for i in ids[0]], scores)

hnsw = faiss.IndexHNSWFlat(X.shape[1], 32)     # 32 = neighbours per node (M)
hnsw.add(X)

import chromadb
col = chromadb.Client().create_collection("notes")
col.add(ids=["1", "2", "3"], documents=docs)   # Chroma embeds the documents for you
col.query(query_texts=["vector search"], n_results=1)
```

## 9.4 Calling LLMs: Groq, Gemini, and LangChain

```python
# Plain SDK (the course's "Access Groq Models")
import os
from dotenv import load_dotenv
from groq import Groq
load_dotenv()                                            # reads GROQ_API_KEY from .env
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
resp = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[{"role": "system", "content": "You are a concise data-science tutor."},
              {"role": "user", "content": "Explain VIF in two sentences."}],
    temperature=0.2)
print(resp.choices[0].message.content)
```

**LangChain** gives a common interface across LLM providers, and lets you **compose** prompts, models, parsers and retrievers with the `|` operator (LCEL).

```python
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate, ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)
prompt = PromptTemplate.from_template("Explain {topic} to a {level} student in 3 bullet points.")
chain = prompt | llm | StrOutputParser()             # prompt -> model -> plain string
print(chain.invoke({"topic": "gradient boosting", "level": "third-year maths"}))
```

**Prompt engineering:**

- Give a **role** and context.
- Write clear **instructions** with **constraints** (length, format).
- **Few-shot** examples.
- **Chain-of-thought** ("reason step by step") for reasoning tasks.
- Ask for **structured output** (JSON validated by a parser or a Pydantic schema).
- Use delimiters around the inputs.
- Tell the model what to do when it doesn't know ("say 'not in the context'").

**Memory** (the course's three notebooks). LLMs are stateless, so the conversation history must be re-sent each time.

| Memory | Keeps | Trade-off |
|---|---|---|
| `ConversationBufferMemory` | the full history | simplest; grows until it exceeds the context window and gets expensive |
| `ConversationBufferWindowMemory(k=5)` | the last $k$ exchanges | bounded, but forgets older facts |
| `ConversationSummaryMemory` | a running LLM-written summary | compact, at the cost of extra LLM calls and some lost detail |

**Multimodal** (`Access_groq_Vision`, `Medi_Assist`): send an image as base64 inside a `HumanMessage` together with a text instruction, e.g. to read a medical prescription or a number plate.

## 9.5 Retrieval-Augmented Generation (RAG): end to end

**Problem:** an LLM doesn't know your private or recent documents, and it hallucinates. **RAG** fixes this by retrieving the relevant passages and putting them in the prompt as grounded context.

**Indexing (offline):**

1. **Load** the documents (`PyPDFLoader`, `TextLoader`, `CSVLoader`).
2. **Chunk** them (`RecursiveCharacterTextSplitter`).
3. **Embed** each chunk.
4. **Store** the vectors and metadata in a vector DB.

**Querying (online):**

5. Embed the question.
6. Retrieve the top-$k$ chunks.
7. Build the prompt: question + chunks + instructions.
8. The LLM generates a grounded answer, ideally with citations.

**Chunking** (the `Langchain_Chunking` notebook). The options are fixed-size character chunks, **recursive** splitting (tries paragraphs, then lines, then sentences, then words: the usual default), token-based splitting, and **semantic** chunking (splits where the embedding similarity drops). The two key settings are `chunk_size` (e.g. 500–1000 characters) and `chunk_overlap` (10–20%, so a sentence cut at a boundary survives in one of the chunks).

*Worked arithmetic:* a 10,000-character document with `chunk_size = 1000` and `chunk_overlap = 200` advances 800 characters per chunk. The number of chunks is $\lceil (10000 - 200)/800\rceil = \lceil 12.25\rceil = 13$ (approximately; the recursive splitter also respects natural boundaries).

```python
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq

# 1-4: INDEX
docs = PyPDFLoader("attention_is_all_you_need.pdf").load()
chunks = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200).split_documents(docs)
emb = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
vs = FAISS.from_documents(chunks, emb)            # or PineconeVectorStore.from_documents(...)
retriever = vs.as_retriever(search_kwargs={"k": 4})

# 5-8: QUERY
prompt = ChatPromptTemplate.from_template(
    "Answer ONLY from the context. If the answer is not there, say you don't know.\n"
    "Context:\n{context}\n\nQuestion: {question}\nAnswer (cite page numbers):")
fmt = lambda ds: "\n\n".join(f"[p.{d.metadata.get('page')}] {d.page_content}" for d in ds)
rag = ({"context": retriever | fmt, "question": RunnablePassthrough()}
       | prompt | ChatGroq(model="llama-3.3-70b-versatile", temperature=0) | StrOutputParser())
print(rag.invoke("Why do Transformers scale dot products by sqrt(d_k)?"))
```

**Improving a RAG system:**

- Better chunking, plus metadata filters.
- **Hybrid search** (BM25 keyword + vectors).
- **Re-ranking** the top-20 with a cross-encoder.
- Query rewriting or multi-query.
- Evaluation of *retrieval* (recall@k, MRR) and *generation* (faithfulness, answer relevance: e.g. RAGAS).

**Deployment** (the `RAG_Docker_Azure_Pipeline` zip): wrap the chain in FastAPI or Flask, give it a Streamlit or HTML front end, package it in Docker, and deploy to Azure, with API keys held in environment secrets.

## 9.6 Text-to-SQL with an LLM (the course's "SQL app creation")

This app connects Part 3 to Part 9. The user asks a question in English, the LLM writes the SQL, Python runs it on SQLite, and the app shows the result.

```python
import sqlite3
from langchain_core.prompts import PromptTemplate
schema = "TABLE employees(emp_id, name, dept_id, salary, hire_date); TABLE departments(dept_id, dept_name)"
sql_prompt = PromptTemplate.from_template(
    "You are an expert in SQLite. Schema: {schema}\n"
    "Write ONE SQL query (no explanation, no backticks) answering: {q}")
sql = (sql_prompt | llm | StrOutputParser()).invoke(
    {"schema": schema, "q": "Average salary per department, highest first"})
# Expected SQL: SELECT d.dept_name, AVG(e.salary) FROM employees e JOIN departments d
#               ON e.dept_id = d.dept_id GROUP BY d.dept_name ORDER BY 2 DESC;
rows = sqlite3.connect("Naresh_it_employee.db").execute(sql).fetchall()
```

> **Safety:** run LLM-generated SQL on a **read-only** connection. Allow only `SELECT`, and add `LIMIT`. Never run it on production data with write access.

## 9.7 Agents (where the field is going)

An **agent** is an LLM that runs in a loop: *think → choose a tool (search, SQL, Python, retriever, API) → observe the result → repeat → answer*. Frameworks include LangGraph, LlamaIndex and the Model Context Protocol (MCP) for tool connections. The core skills are the same ones in this guide: clean data, retrieval, evaluation and safe deployment.



# Part 10: Putting it all together

## 10.1 A checklist for any data science project

1. **Frame the problem.** What decision will this support? Is it regression, classification, clustering or generation? What is the metric, and what is the baseline?
2. **Get the data:** SQL queries, files, APIs. Note its provenance.
3. **Audit and EDA:** shape, types, missing values, duplicates, distributions, outliers, target balance, correlations, leakage suspects.
4. **Split first:** train/validation/test, stratified where needed (time-ordered for time series).
5. **Preprocess in a Pipeline:** impute, encode, scale, transform, select features.
6. **Baseline, then models:** mean/majority baseline → linear/logistic → tree ensembles → (neural nets if the data is images, text or very large).
7. **Evaluate properly:** cross-validation, the right metric, residual and assumption checks, a confusion matrix, error analysis.
8. **Tune** with grid or random search on cross-validation. Touch the **test set once**.
9. **Interpret:** coefficients, feature importance, SHAP, and the business story (Power BI/Tableau dashboards).
10. **Ship:** joblib pipeline → FastAPI → Streamlit → Docker → cloud, with monitoring.

## 10.2 Which algorithm when?

| Situation | Start with | Then try |
|---|---|---|
| Tabular regression | Linear/Ridge (interpretable) | Random forest, XGBoost/LightGBM |
| Tabular classification | Logistic regression | RF, XGBoost; SVM for small data |
| Very small data | Logistic/Naive Bayes/KNN | SVM |
| Text classification | TF-IDF + logistic regression/NB | Fine-tuned transformer, or LLM embeddings + LR |
| Images | Transfer learning (MobileNet/ResNet) | Fine-tuning; YOLO for detection |
| Sequences / time series | Naive and seasonal baselines, ARIMA | Gradient boosting with lag features, LSTM |
| Customer segments | K-means (scaled), with PCA for visualisation | Hierarchical, DBSCAN |
| Q&A over documents | RAG (embeddings + vector DB + LLM) | Re-ranking, hybrid search, agents |

## 10.3 Formula sheet

| Topic | Formula |
|---|---|
| Sample variance | $s^2 = \frac{1}{n-1}\sum (x_i - \bar x)^2$ |
| z-score / SE | $z = \frac{x-\mu}{\sigma}$; $SE = \frac{\sigma}{\sqrt n}$; $z = \frac{\bar x - \mu_0}{\sigma/\sqrt n}$ |
| CI | $\bar x \pm z^*\frac{\sigma}{\sqrt n}$ ($z^*$ = 1.645 / 1.96 / 2.576) |
| Chebyshev | $P(\lvert X-\mu\rvert < k\sigma) \ge 1 - 1/k^2$ |
| Correlation | $r = \frac{\sum (x-\bar x)(y-\bar y)}{\sqrt{\sum (x-\bar x)^2\sum (y-\bar y)^2}}$ |
| OLS | $b_1 = S_{xy}/S_{xx}$, $b_0 = \bar y - b_1\bar x$; $\mathbf b = (X^TX)^{-1}X^T\mathbf y$ |
| $R^2$ / adjusted | $1 - \frac{SSE}{SST}$; $1 - \frac{(1-R^2)(N-1)}{N-p-1}$ |
| VIF | $\frac{1}{1-R_j^2}$ |
| Gradient descent | $b \leftarrow b - \eta\,\nabla J$ |
| Ridge / Lasso | $SSE + \lambda\sum b^2$ / $SSE + \lambda\sum\lvert b\rvert$ |
| Sigmoid / log loss | $\sigma(z) = \frac{1}{1+e^{-z}}$; $-\frac1n\sum [y\ln p + (1-y)\ln(1-p)]$ |
| Precision / recall / F1 | $\frac{TP}{TP+FP}$, $\frac{TP}{TP+FN}$, $\frac{2PR}{P+R}$ |
| Bayes | $P(Y\mid X) = P(X\mid Y)P(Y)/P(X)$ |
| Entropy / Gini | $-\sum p\log_2 p$; $1 - \sum p^2$ |
| AdaBoost | $\alpha = \frac12\ln\frac{1-TE}{TE}$; $w \leftarrow w\,e^{\pm\alpha}$, then normalise |
| Gradient boosting | $F_m = F_{m-1} + \eta\,h_m$, with $h_m$ fitted to the residuals |
| SVM | margin $= 2/\lVert w\rVert$; $\min \frac12\lVert w\rVert^2 + C\sum\xi_i$ |
| WCSS / silhouette | $\sum\lVert x - \mu_k\rVert^2$; $s = \frac{b-a}{\max(a,b)}$ |
| PCA | $\Sigma v = \lambda v$; explained $= \lambda_i/\sum\lambda$ |
| Dense parameters | $n_{in}n_{out} + n_{out}$ |
| Conv output / parameters | $\lfloor\frac{N - F + 2P}{S}\rfloor + 1$; $(F^2C_{in} + 1)C_{out}$ |
| LSTM parameters | $4[u(u + d) + u]$ |
| Softmax / CE | $\frac{e^{z_k}}{\sum e^{z_j}}$; $-\sum y_k\ln p_k$ |
| Adam | $w \leftarrow w - \eta\,\hat m/(\sqrt{\hat s} + \epsilon)$ |
| Attention | $\text{softmax}(QK^T/\sqrt{d_k})\,V$ |
| Cosine similarity | $\frac{a\cdot b}{\lVert a\rVert\lVert b\rVert}$ |

## 10.4 Twenty interview questions to test yourself

1. Why divide by $n - 1$ in the sample variance?
2. Mean or median for house prices? Why?
3. What does a p-value of 0.03 mean, and what does it *not* mean?
4. INNER vs LEFT JOIN. Why can `COUNT(*)` give 1 for an empty department after a LEFT JOIN?
5. WHERE vs HAVING.
6. How do you handle 30% missing values in a numeric column?
7. One-hot vs ordinal encoding, and what the dummy-variable trap is.
8. What is data leakage? Give two examples.
9. Derive the OLS slope.
10. $R^2$ vs adjusted $R^2$.
11. What does VIF measure? Does multicollinearity hurt predictions?
12. Ridge vs Lasso: which one sets coefficients to exactly 0, and why?
13. Precision vs recall for fraud detection.
14. Why is accuracy misleading on imbalanced data?
15. Gini vs entropy; why trees overfit and how to stop it.
16. Bagging vs boosting.
17. How do you choose $k$ in K-means?
18. Why does ReLU help with vanishing gradients?
19. Explain self-attention and why the scores are scaled by $\sqrt{d_k}$.
20. Walk through a RAG pipeline. How would you reduce hallucinations further?

*All twenty are answered somewhere in this guide.*
