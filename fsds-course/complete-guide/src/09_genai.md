# Part 9: Generative AI, LLMs, LangChain and RAG


## 9.1 From RNNs to Transformers ("Attention Is All You Need", 2017)

::: terms
**Key terms for §9.1**

| Term | Meaning |
|---|---|
| **Generative AI** | Models that *create* new content (text, images, code, audio) rather than only classifying or predicting a number. |
| **Token / tokenizer** | A chunk of text (a word, part of a word or a punctuation mark): the unit an LLM reads and writes / the program that splits text into tokens and maps each to an ID. |
| **Self-attention** | The mechanism by which each token computes how much to "look at" every other token, and mixes in their information. |
| **Positional encoding** | Information added to the embeddings so the model knows word order. Attention itself is order-blind. |
| **Pre-training / fine-tuning** | Learning general language from massive text / further training on a smaller, task-specific dataset. |
| **RLHF / DPO** | Reinforcement Learning from Human Feedback / Direct Preference Optimisation: aligning a model with human preferences. |
| **Inference** | Using a trained model to generate output (as opposed to training it). |
:::


**The problem with RNNs** (Part 8):

- They read tokens one at a time, so they can't be parallelised on GPUs, and training is slow.
- Information from early tokens has to survive many steps, so they forget long-range context.

The **Transformer** processes **all tokens in parallel**, and lets every token look **directly** at every other token through **self-attention**.

**Pipeline:**

1. Text is split into **tokens**, sub-word pieces. In English, roughly 1 token ≈ 0.75 words, so 1,000 tokens ≈ 750 words. "unhappiness" might become `un` + `happi` + `ness`.
2. Each token ID is looked up in a learned table, giving an **embedding** vector.
3. **Positional encodings** are added, so "dog bites man" ≠ "man bites dog".
4. $N$ stacked blocks of [**multi-head self-attention** → **feed-forward network**], each wrapped with a *residual connection* and *layer normalisation*.
5. A final linear layer and softmax give the **probabilities for the next token** over the whole vocabulary.

### Scaled dot-product attention

$$\text{Attention}(Q, K, V) = \text{softmax}\!\left(\frac{QK^T}{\sqrt{d_k}}\right)V.$$

**Meaning of every piece:**

- Each token's embedding $x$ is multiplied by three learned matrices to give $q = xW_Q$ (the **query**: "what am I looking for?"), $k = xW_K$ (the **key**: "what do I contain?") and $v = xW_V$ (the **value**: "what information do I pass on?").
- $QK^T$ holds the dot product of every query with every key. A large dot product means "this token is relevant to me".
- $/\sqrt{d_k}$: dot products grow with the vector length $d_k$. Huge scores would make the softmax put nearly all the weight on one token (saturation), and gradients would become tiny. Dividing by $\sqrt{d_k}$ keeps the scores in a sensible range.
- The **softmax** (applied to each row) turns the scores into weights that are positive and sum to 1.
- $\times V$: each token's output is a **weighted average of all the value vectors**, which is how context gets mixed in. In "The animal didn't cross the street because **it** was tired", the token *it* puts high weight on *animal*.

**Worked example** (3 tokens, $d_k = 2$, with $Q = K$ for simplicity):

$$Q = K = \begin{pmatrix}1&0\\0&1\\1&1\end{pmatrix}, \qquad V = \begin{pmatrix}1&2\\3&4\\5&6\end{pmatrix}.$$

**Step 1: the scores, $QK^T/\sqrt 2$.** Entry $(i, j)$ is $q_i \cdot k_j$.

- Row 1: $q_1 = (1, 0)$. Its dot products with $k_1, k_2, k_3$ are $1, 0, 1$. Dividing by 1.414 gives $(0.707, 0, 0.707)$.
- Row 2: $q_2 = (0, 1)$ gives $(0, 1, 1)/1.414 = (0, 0.707, 0.707)$.
- Row 3: $q_3 = (1, 1)$ gives $(1, 1, 2)/1.414 = (0.707, 0.707, 1.414)$.

**Step 2: row-wise softmax.**

- Row 1: $e^{0.707} = 2.028$ and $e^0 = 1$. The sum is $2.028 + 1 + 2.028 = 5.056$, so the weights are $(0.401, 0.198, 0.401)$.
- Row 3: $e^{1.414} = 4.113$. The sum is $2.028 + 2.028 + 4.113 = 8.169$, so the weights are $(0.248, 0.248, 0.503)$.

**Step 3: weighted sum of the values.**

- Token 1: $0.401(1, 2) + 0.198(3, 4) + 0.401(5, 6) = (0.401 + 0.594 + 2.005,\ 0.802 + 0.792 + 2.406) = (3.00, 4.00)$.
- Token 3: $0.248(1, 2) + 0.248(3, 4) + 0.503(5, 6) = (3.51, 4.51)$. It attends most to itself, so its output leans towards $V_3 = (5, 6)$.

```python
import numpy as np
Q = K = np.array([[1, 0], [0, 1], [1, 1]], float); V = np.array([[1, 2], [3, 4], [5, 6]], float)
S = Q @ K.T / np.sqrt(K.shape[1])
W = np.exp(S) / np.exp(S).sum(axis=1, keepdims=True)
print(W.round(3)); print((W @ V).round(2))
```

**Line by line**

- `Q @ K.T` is matrix multiplication (`@`) of Q by K transposed: the 3×3 matrix of all query·key dot products. `K.shape[1]` is $d_k = 2$.
- `np.exp(S)` exponentiates every score. `.sum(axis=1, keepdims=True)` sums each **row**, keeping a 3×1 shape so the division broadcasts across each row. This is a row-wise softmax.
- `W @ V` gives each output row as a weighted average of the rows of V. The printout matches the hand calculation: (3.00, 4.00), …, (3.51, 4.51).

**Multi-head attention** runs $h$ attention "heads" in parallel, each with its own $W_Q$, $W_K$, $W_V$. Different heads learn different relationships (one tracks grammar, another which noun "it" refers to). Their outputs are concatenated and projected.

**Model types:**

- **Encoder-only** (BERT) sees the whole sentence in both directions. Good for understanding tasks: classification, embeddings.
- **Decoder-only** (GPT, Llama) uses **causal masking**: each token can only see earlier tokens, so it can be trained to **predict the next token**. Good for generation.
- **Encoder–decoder** (T5, the original Transformer) suits translation and summarisation.

### How an LLM is built and used

1. **Pre-training:** next-token prediction on trillions of tokens of web text, books and code. This produces a *base model* that is great at continuing text, but doesn't follow instructions well.
2. **Supervised fine-tuning (SFT)** on instruction → good-response pairs produces an assistant.
3. **Preference tuning** (RLHF/DPO): humans rank the answers, and the model is tuned towards the preferred ones (more helpful, honest and harmless).

**At inference**, the model produces a probability for every possible next token, picks one (by *sampling*), appends it, and repeats.

**Temperature** $T$ divides the logits before the softmax: $p_k \propto e^{z_k/T}$.

*Example* with logits $(2, 1, 0.1)$:

- At $T = 1$: $(0.659, 0.242, 0.099)$ (§8.4).
- At $T = 0.5$ the logits become $(4, 2, 0.2)$, giving $(0.864, 0.117, 0.019)$. This is sharper and more deterministic: good for facts, code and SQL.
- At $T = 2$ the logits become $(1, 0.5, 0.05)$, giving $(0.502, 0.304, 0.194)$. This is flatter and more random: more "creative".

**Top-p = 0.9** samples only from the smallest set of tokens whose probabilities add up to 0.9. **Hallucination** happens because the model generates *plausible* text, not *verified* text. This is the main motivation for RAG (§9.5).

## 9.2 Embeddings and similarity

An **embedding** maps text to a dense vector (e.g. 384 numbers) whose **geometry encodes meaning**. "Forgot my login" and "reset my password" land close together, even though they share no words. The classic word2vec example: $\vec{king} - \vec{man} + \vec{woman} \approx \vec{queen}$. Directions in the space capture concepts.

**Cosine similarity** measures the angle between two vectors, ignoring their length:
$$\cos\theta = \frac{a \cdot b}{\lVert a\rVert\,\lVert b\rVert} \in [-1, 1].$$

*Example:* $a = (1, 2, 3)$, $b = (2, 4, 5)$, $c = (-1, 0, 2)$.

1. $a \cdot b = 1 \cdot 2 + 2 \cdot 4 + 3 \cdot 5 = 2 + 8 + 15 = 25$.
2. $\lVert a\rVert = \sqrt{1 + 4 + 9} = \sqrt{14} = 3.742$ and $\lVert b\rVert = \sqrt{4 + 16 + 25} = \sqrt{45} = 6.708$.
3. $\cos(a, b) = \dfrac{25}{3.742 \times 6.708} = \dfrac{25}{25.10} = 0.996$: nearly the same direction, a very similar meaning.
4. $a \cdot c = -1 + 0 + 6 = 5$ and $\lVert c\rVert = \sqrt 5 = 2.236$, so $\cos(a, c) = 5/(3.742 \times 2.236) = 0.598$: less similar.

| Measure | Formula | Note |
|---|---|---|
| Cosine | $\frac{a\cdot b}{\lVert a\rVert\lVert b\rVert}$ | ignores length; the standard for text |
| Dot product | $a \cdot b$ | equals cosine when the vectors are normalised (length 1) |
| Euclidean (L2) | $\lVert a - b\rVert$ | for normalised vectors, $\lVert a - b\rVert^2 = 2 - 2\cos$, so it gives the same ranking |

```python
from sentence_transformers import SentenceTransformer, util
model = SentenceTransformer("all-MiniLM-L6-v2")
emb = model.encode(["How do I reset my password?", "Forgot my login details", "Best pizza in Lancaster"],
                   normalize_embeddings=True)
print(emb.shape)
print(util.cos_sim(emb, emb))
```

**Line by line**

- `SentenceTransformer("all-MiniLM-L6-v2")` downloads (on first use) a small, fast embedding model from Hugging Face: 6 layers, giving **384-dimensional** sentence vectors.
- `model.encode([...])` turns each sentence into a vector, returning a NumPy array of shape `(3, 384)`: 3 sentences × 384 numbers. `normalize_embeddings=True` rescales each vector to length 1, so dot product = cosine.
- `util.cos_sim(emb, emb)` gives the 3×3 matrix of pairwise cosine similarities. The diagonal is 1 (each sentence with itself). Sentences 1 and 2 score high (about 0.6–0.7); the pizza sentence scores near 0 with both.

## 9.3 Vector databases and similarity search

::: terms
**Key terms for §9.3**

| Term | Meaning |
|---|---|
| **Hallucination** | Fluent, confident output that is factually wrong or made up. |
| **ANN search** | Approximate Nearest Neighbour: fast search that finds *almost* the closest vectors, trading tiny accuracy for huge speed. |
:::


Comparing a query with **every** stored vector (brute force) costs $O(n \cdot d)$ per query: fine for 10,000 chunks, too slow for 100 million. Vector databases **index** the vectors for fast **approximate nearest-neighbour (ANN)** search, and store metadata (source, page) alongside them.

| Index / database | How it works | In the course |
|---|---|---|
| **FAISS `IndexFlatL2` / `IndexFlatIP`** | exact brute force (L2 distance / inner product); the accuracy baseline | `FAISS FLAT INDEX SEARCH` |
| **FAISS HNSW** | Hierarchical Navigable Small-World graph: each vector links to its neighbours; search starts greedily in a sparse top layer and moves down to denser layers; about $O(\log n)$ | `FAISS HNSW SEARCH` |
| IVF | clusters the vectors with k-means, then searches only the few clusters nearest the query | – |
| **Pinecone** | managed cloud vector DB (serverless index, metadata filtering, scales automatically) | `PineConeVectorDB` |
| **ChromaDB** | open-source local DB with a simple Python API; embeds the text for you | `Vector_DB_Chroma_DB` |
| **Redis** | in-memory key-value store with a vector-search module | `Redis_VectorDB` |

```python
import faiss, numpy as np
docs = ["RAG reduces hallucination", "FAISS searches vectors", "Pandas cleans tables"]
X = model.encode(docs, normalize_embeddings=True).astype("float32")
index = faiss.IndexFlatIP(X.shape[1])
index.add(X)
q = model.encode(["how to stop LLMs making things up"], normalize_embeddings=True).astype("float32")
scores, ids = index.search(q, k=2)
print([docs[i] for i in ids[0]], scores)

hnsw = faiss.IndexHNSWFlat(X.shape[1], 32)
hnsw.add(X)

import chromadb
col = chromadb.Client().create_collection("notes")
col.add(ids=["1", "2", "3"], documents=docs)
col.query(query_texts=["vector search"], n_results=1)
```

**Line by line**

- `.astype("float32")`: FAISS requires 32-bit floats.
- `faiss.IndexFlatIP(d)` creates an exact index using the **I**nner **P**roduct; $d = 384$ is the vector length. On normalised vectors, inner product = cosine similarity.
- `index.add(X)` stores all the document vectors. Their positions (0, 1, 2) become their IDs.
- `index.search(q, k=2)` returns two arrays: `scores` (the similarities of the top 2 matches) and `ids` (their row numbers), each of shape (1 query, 2). `docs[i] for i in ids[0]` maps the IDs back to text. The top hit is "RAG reduces hallucination", **matched by meaning**, not by shared words.
- `IndexHNSWFlat(d, 32)` builds an HNSW graph index where each node links to 32 neighbours (the parameter **M**). A higher M gives better recall but uses more memory.
- `chromadb.Client()` starts an in-memory Chroma DB. `create_collection("notes")` is like making a table.
- `col.add(ids=..., documents=...)`: Chroma **embeds the documents automatically** with its default model, and stores the text, vectors and IDs.
- `col.query(query_texts=[...], n_results=1)` embeds the query and returns the nearest document, with its ID and distance.

## 9.4 Calling LLMs: Groq, Gemini, and LangChain

::: terms
**Key terms for §9.4**

| Term | Meaning |
|---|---|
| **Context window** | The maximum number of tokens (prompt + answer) the model can handle at once. |
| **Temperature / top-p** | Sampling controls: how random the token choices are / sample only from the most likely tokens whose probabilities sum to *p*. |
| **Prompt / system prompt** | The input text given to the model / a special first message that sets the model's role and rules. |
| **Prompt engineering** | Designing prompts (role, instructions, examples, format) to get reliable outputs. |
| **Few-shot / zero-shot** | Including a few worked examples in the prompt / giving none. |
| **LangChain / LCEL** | A Python framework for building LLM applications / LangChain Expression Language: joining components with `|`. |
| **Chain** | A sequence of steps (prompt → model → parser) run as one unit. |
| **Output parser** | Converts the model's raw message into a usable form (a string, JSON, a Pydantic object). |
| **Memory** | Storing the conversation history so a stateless LLM can follow a dialogue. |
| **API key** | A secret string that identifies you to a paid service (Groq, OpenAI, Pinecone). It is kept in `.env`, never in code. |
| **Multimodal** | A model that handles more than one type of input, e.g. text and images. |
:::


```python
import os
from dotenv import load_dotenv
from groq import Groq
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
resp = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[{"role": "system", "content": "You are a concise data-science tutor."},
              {"role": "user", "content": "Explain VIF in two sentences."}],
    temperature=0.2)
print(resp.choices[0].message.content)
```

**Line by line**

- `load_dotenv()` reads a `.env` file (lines like `GROQ_API_KEY=gsk_...`) into environment variables. The key stays **out of your code** and out of Git. In Colab, use the 🔑 Secrets panel and `userdata.get("GROQ_API_KEY")` instead.
- `os.getenv("GROQ_API_KEY")` fetches the key (or `None` if it is missing).
- `Groq(api_key=...)` creates a client for Groq's very fast hosted inference of open models (Llama, Mixtral, Gemma).
- `client.chat.completions.create(...)` sends one chat request. It uses the same shape as OpenAI's API, which most providers copy.
  - `model=` names the model. Model names change over time, so check the provider's current list.
  - `messages=` is the conversation, as a list of dicts with a **role**:
    - `system`: the persona and rules, applied to the whole chat;
    - `user`: the human's message;
    - `assistant`: the model's earlier replies (include them to give the model memory).
  - `temperature=0.2`: low randomness, for factual answers.
- `resp.choices[0].message.content`: the response can hold several alternative completions (`choices`). Take the first one's text. `resp.usage` shows the token counts (which is how you are billed).

**LangChain** gives one common interface across LLM providers (swap `ChatGroq` for `ChatGoogleGenerativeAI` or `ChatOpenAI` without changing the rest), and lets you **compose** prompts, models, parsers and retrievers with the `|` operator (**LCEL**, the LangChain Expression Language).

```python
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate, ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)
prompt = PromptTemplate.from_template("Explain {topic} to a {level} student in 3 bullet points.")
chain = prompt | llm | StrOutputParser()
print(chain.invoke({"topic": "gradient boosting", "level": "third-year maths"}))
```

**Line by line**

- `ChatGroq(model=..., temperature=0)` is LangChain's wrapper around Groq. It reads `GROQ_API_KEY` from the environment automatically. `temperature=0` gives the most deterministic output.
- `PromptTemplate.from_template("... {topic} ... {level} ...")` is a reusable prompt with **placeholders** in curly braces, filled in at run time. `ChatPromptTemplate.from_messages([("system", "..."), ("human", "{q}")])` is the chat version, with roles.
- `prompt | llm | StrOutputParser()` builds a **chain**. The `|` pipes each step's output into the next, like a Unix pipe:
  1. The template turns the input dict into a prompt.
  2. The LLM turns the prompt into an `AIMessage`.
  3. The parser extracts the `.content` text as a plain string.
- `chain.invoke({...})` runs the chain on one input. Chains also have `.batch([...])` for many inputs and `.stream(...)` to print tokens as they are generated.

**Prompt engineering:**

1. Give a **role** and context ("You are a senior data analyst…").
2. Write clear **instructions** and **constraints**: length, audience, format.
3. **Few-shot**: show 2–3 input→output examples of exactly what you want.
4. **Chain-of-thought**: "reason step by step before answering", for maths and logic.
5. Ask for **structured output** (JSON matching a schema) and validate it with a parser or Pydantic (`llm.with_structured_output(MySchema)`).
6. Put **delimiters** around inputs (`"""text"""` or XML tags), so data isn't confused with instructions. This also helps resist *prompt injection*.
7. Give a fallback: "If the answer isn't in the context, say 'I don't know'."

**Memory** (the course's three notebooks). LLM APIs are **stateless**: each call forgets the last one. To have a conversation, you re-send the history each time.

| Memory | Keeps | Trade-off |
|---|---|---|
| `ConversationBufferMemory` | the full history | simplest; grows until it exceeds the context window and gets expensive |
| `ConversationBufferWindowMemory(k=5)` | the last $k$ exchanges | bounded, but forgets older facts (like your name, mentioned 10 turns ago) |
| `ConversationSummaryMemory` | a running summary written by the LLM | compact, at the cost of extra LLM calls and some lost detail |

(Newer LangChain versions handle memory with `RunnableWithMessageHistory` or LangGraph, but the ideas are identical.)

**Multimodal** (`Access_groq_Vision`, `Medi_Assist`, number-plate extraction): read the image file, **base64-encode** it (turn its bytes into text), and send it in the message content alongside the text instruction, as `[{"type": "text", "text": "Read this prescription"}, {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{b64}"}}]`, to a vision-capable model.

## 9.5 Retrieval-Augmented Generation (RAG): end to end

::: terms
**Key terms for §9.5**

| Term | Meaning |
|---|---|
| **Embedding** | A dense vector of numbers representing the meaning of a piece of text; similar meanings give nearby vectors. |
| **RAG** | Retrieval-Augmented Generation: retrieve the relevant document chunks and give them to the LLM as context, so its answers are grounded. |
| **Chunking** | Splitting long documents into smaller overlapping pieces for embedding and retrieval. |
| **Retriever** | The component that, given a question, returns the top-*k* most relevant chunks. |
:::


**The problem:**

- An LLM doesn't know your **private or recent** documents (company policies, a PDF you just received).
- It **hallucinates** when it doesn't know.
- Retraining it on your data is expensive.

**RAG** fixes all three: at question time, **retrieve** the most relevant passages from your documents, and **put them in the prompt** as grounded context. The model answers *from the evidence*, and can cite it.

**Indexing (offline, done once):**

1. **Load** the documents (`PyPDFLoader`, `TextLoader`, `CSVLoader`, web loaders).
2. **Chunk** them into overlapping pieces (`RecursiveCharacterTextSplitter`).
3. **Embed** each chunk.
4. **Store** the vectors and metadata in a vector DB.

**Querying (online, per question):**

5. Embed the question with the **same** embedding model.
6. Retrieve the top-$k$ most similar chunks.
7. Build the prompt: instructions + chunks + question.
8. The LLM generates a grounded answer, ideally citing its sources.

**Chunking** (the `Langchain_Chunking` notebook). **Why chunk?** Embedding a whole 50-page PDF as one vector blurs every topic together. Small, focused chunks match specific questions, and they fit in the prompt.

- **Fixed-size** character chunks are simple, but cut sentences in half.
- **Recursive** splitting (the default) tries to split on paragraphs (`\n\n`) first, then lines, then sentences, then words, so chunks stay coherent.
- **Token-based** splitting measures size in tokens, matching the model's limits.
- **Semantic** chunking splits where the embedding similarity between consecutive sentences drops (a topic change).

The two key settings are `chunk_size` (e.g. 500–1000 characters) and `chunk_overlap` (10–20%). The overlap means a sentence cut at a boundary still appears whole in one of the chunks.

*Worked arithmetic:* a 10,000-character document with `chunk_size = 1000` and `chunk_overlap = 200` advances $1000 - 200 = 800$ characters per chunk. The number of chunks is $\lceil (10000 - 200)/800\rceil = \lceil 12.25\rceil = 13$ (approximately; the recursive splitter also respects natural boundaries).

```python
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq

docs = PyPDFLoader("attention_is_all_you_need.pdf").load()
chunks = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200).split_documents(docs)
emb = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
vs = FAISS.from_documents(chunks, emb)
retriever = vs.as_retriever(search_kwargs={"k": 4})

prompt = ChatPromptTemplate.from_template(
    "Answer ONLY from the context. If the answer is not there, say you don't know.\n"
    "Context:\n{context}\n\nQuestion: {question}\nAnswer (cite page numbers):")
fmt = lambda ds: "\n\n".join(f"[p.{d.metadata.get('page')}] {d.page_content}" for d in ds)
rag = ({"context": retriever | fmt, "question": RunnablePassthrough()}
       | prompt | ChatGroq(model="llama-3.3-70b-versatile", temperature=0) | StrOutputParser())
print(rag.invoke("Why do Transformers scale dot products by sqrt(d_k)?"))
```

**Line by line**

- `PyPDFLoader(path).load()` reads the PDF into a list of `Document` objects, **one per page**. Each has `.page_content` (the text) and `.metadata` (e.g. `{"source": ..., "page": 3}`).
- `RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200).split_documents(docs)` splits each page into chunks of about 1,000 characters with 200 characters of overlap. **The metadata is copied onto each chunk**, so we still know its page.
- `HuggingFaceEmbeddings(model_name=...)` is LangChain's wrapper around the same sentence-transformers model as §9.2 (it runs locally and is free).
- `FAISS.from_documents(chunks, emb)` embeds every chunk and builds a FAISS index in one call. This is steps 3–4. Use `vs.save_local("index")` / `FAISS.load_local(...)` to avoid re-embedding each time. `PineconeVectorStore.from_documents(...)` is the cloud equivalent.
- `vs.as_retriever(search_kwargs={"k": 4})` wraps the store as a **retriever**: give it a question and it returns the 4 most similar chunks.
- `ChatPromptTemplate.from_template(...)` holds the grounding instructions. "Answer ONLY from the context… say you don't know" is the key anti-hallucination instruction. `{context}` and `{question}` are filled in by the chain.
- `fmt = lambda ds: ...` is a small anonymous function that joins the retrieved chunks into one string, each prefixed with its page number (so the model can cite pages). `"\n\n".join(...)` puts a blank line between chunks.
- `{"context": retriever | fmt, "question": RunnablePassthrough()}`: the dict runs **both branches on the same input** (the question string):
  - `context` gets the question, fed to the retriever, which returns 4 Documents; `fmt` turns them into a single string.
  - `question` gets `RunnablePassthrough()`, which passes the input through unchanged.
- `| prompt | ChatGroq(...) | StrOutputParser()` fills the template, calls the LLM with temperature 0, and extracts the text.
- `rag.invoke("...")` runs steps 5–8 and prints a grounded answer, such as "to stop large dot products pushing the softmax into regions with tiny gradients (p.4)".

**Improving a RAG system:**

- Better chunking, plus **metadata filters** (e.g. only search 2024 documents).
- **Hybrid search**: BM25 keyword scores combined with vector scores. This catches exact terms such as product codes, which embeddings can miss.
- **Re-ranking**: retrieve the top 20, then re-score them with a slower but more accurate *cross-encoder* and keep the top 4.
- **Query rewriting / multi-query**: the LLM rephrases the question several ways, and the retrieved results are combined.
- **Evaluate** both halves:
  - *retrieval*: recall@k (did the right chunk appear in the top k?) and MRR (mean reciprocal rank);
  - *generation*: faithfulness (is every claim supported by the context?) and answer relevance. The RAGAS library measures these.

**Deployment** (the `RAG_Docker_Azure_Pipeline` zip): wrap the `rag` chain in a FastAPI `/ask` endpoint (§7.3), add a Streamlit or HTML front end (§7.4), package it with Docker (§7.5), and deploy on Azure, with API keys held as environment secrets.

## 9.6 Text-to-SQL with an LLM (the course's "SQL app creation")

::: terms
**Key terms for §9.6**

| Term | Meaning |
|---|---|
| **LLM (Large Language Model)** | A very large Transformer trained on huge amounts of text to predict the next token. Examples: GPT, Llama, Gemini, Claude, Mixtral. |
:::


This app connects Part 3 to Part 9: the user asks a question in English, the LLM **writes the SQL**, Python runs it on SQLite, and the app shows the table.

```python
import sqlite3
from langchain_core.prompts import PromptTemplate
schema = "TABLE employees(emp_id, name, dept_id, salary, hire_date); TABLE departments(dept_id, dept_name)"
sql_prompt = PromptTemplate.from_template(
    "You are an expert in SQLite. Schema: {schema}\n"
    "Write ONE SQL query (no explanation, no backticks) answering: {q}")
sql = (sql_prompt | llm | StrOutputParser()).invoke(
    {"schema": schema, "q": "Average salary per department, highest first"})
rows = sqlite3.connect("Naresh_it_employee.db").execute(sql).fetchall()
```

**Line by line**

- `schema = ...`: the LLM can't see your database, so you **describe the tables and columns** in the prompt. Without this, it would guess column names.
- The prompt sets a role ("expert in SQLite", since dialects differ), gives the schema, and adds **strict format constraints** ("ONE query, no explanation, no backticks"), so the output can be executed directly.
- `(sql_prompt | llm | StrOutputParser()).invoke(...)` returns the SQL string. For this question, expect `SELECT d.dept_name, AVG(e.salary) FROM employees e JOIN departments d ON e.dept_id = d.dept_id GROUP BY d.dept_name ORDER BY 2 DESC;` (`ORDER BY 2` means sort by the second selected column).
- `sqlite3.connect(file).execute(sql).fetchall()` runs it and returns a list of tuples. `pd.read_sql(sql, conn)` gives a DataFrame instead. Wrap it in Streamlit (`st.text_input` → `st.code(sql)` → `st.dataframe`) and you have the course's app.

> **Safety:** LLM-written SQL can be wrong or destructive.
>
> - Open the database **read-only**: `sqlite3.connect("file:db.db?mode=ro", uri=True)`.
> - Reject anything that isn't a `SELECT`, and add a `LIMIT`.
> - Show the user the SQL.
> - Never run it on production data with write access.

## 9.7 Agents (where the field is going)

::: terms
**Key terms for §9.7**

| Term | Meaning |
|---|---|
| **Transformer** | The neural architecture (2017) built on self-attention; the basis of all modern LLMs. |
| **Query / Key / Value (Q, K, V)** | Three vectors computed from each token: what it is looking for / what it offers to be matched on / the content it passes on. |
| **Cosine similarity** | A similarity measure between two vectors based on the angle between them (1 = same direction). |
| **Vector database** | A database that stores embeddings and quickly finds the ones nearest to a query vector (FAISS, Chroma, Pinecone, Redis). |
| **Agent / tool** | An LLM that decides which actions to take in a loop / a function the agent can call (search, SQL, calculator). |
:::


An **agent** is an LLM that runs in a **loop**:

1. **Think:** what should I do next?
2. **Choose a tool:** web search, SQL, Python, a retriever, an API.
3. **Observe** the tool's result.
4. Repeat until it can **answer**.

In this pattern (often called *ReAct*: reason + act), the developer describes each tool (its name, what it does, its parameters), and the LLM decides when to call it. Frameworks include **LangGraph** (agents as graphs of steps with state), **LlamaIndex**, and the **Model Context Protocol (MCP)**, an open standard for connecting models to tools and data sources. The core skills are the same as everywhere in this guide: clean data, good retrieval, careful evaluation, and safe deployment (limit what tools can do; keep a human in the loop for risky actions).

::: watch
**▶ Watch for Part 9 (Gen AI)**

1. **3Blue1Brown: "But what is a GPT? Visual intro to Transformers"** (Deep Learning chapter 5) and **"Attention in transformers, visually explained"** (chapter 6). The best intuition for §9.1.
2. **StatQuest: "Transformer Neural Networks, ChatGPT's foundation, Clearly Explained!!!"**, *"Attention for Neural Networks, Clearly Explained"*, *"Word Embedding and Word2Vec, Clearly Explained"* and *"Cosine Similarity, Clearly Explained"*. §9.1–9.2.
3. **Andrej Karpathy: "[1hr Talk] Intro to Large Language Models"**, then **"Deep Dive into LLMs like ChatGPT"**: how LLMs are trained (pre-training, SFT, RLHF) and why they hallucinate.
4. **Andrej Karpathy: "Let's build GPT: from scratch, in code, spelled out"** and **"Let's build the GPT Tokenizer"**: code self-attention yourself (advanced, but unforgettable).
5. **DeepLearning.AI short courses** (free at deeplearning.ai, about 1 hour each): *ChatGPT Prompt Engineering for Developers* (§9.4); *LangChain for LLM Application Development*; *LangChain: Chat with Your Data* (§9.5, RAG step by step); *Vector Databases: from Embeddings to Applications* (§9.3); *Building and Evaluating Advanced RAG*; *AI Agents in LangGraph* (§9.7).
6. **James Briggs**: videos on FAISS, Pinecone, semantic search and RAG with LangChain (§9.3, §9.5).
7. **Krish Naik: "LangChain"** and Gen AI playlists: Groq, Gemini, RAG and end-to-end apps, in the same style as your course.
8. **freeCodeCamp: "RAG from Scratch"** (by LangChain engineer Lance Martin): every RAG improvement in §9.5 (multi-query, re-ranking, routing).
:::

# Part 10: Putting it all together

## 10.1 A checklist for any data science project

1. **Frame the problem.** What decision will this support? Is it regression, classification, clustering or generation? What is the success metric, and what is the baseline to beat?
2. **Get the data:** SQL queries (Part 3), files, APIs, scraping. Note its provenance (where it came from, when, and any biases).
3. **Audit and EDA** (Part 4): shape, types, missing values, duplicates, distributions, outliers, target balance, correlations, **leakage suspects** (columns that wouldn't be known at prediction time).
4. **Split first:** train/validation/test, stratified for imbalanced classes, time-ordered for time series. Everything learned from data (means, scalers, encoders) comes from the **training set only**.
5. **Preprocess in a Pipeline:** impute, encode, scale, transform, select features (§4.7).
6. **Baseline, then models:** mean/majority baseline → linear/logistic → tree ensembles → neural networks (if the data is images, text or very large).
7. **Evaluate properly:** cross-validation, the right metric for the business cost, residual and assumption checks, a confusion matrix, **error analysis** (look at the cases it gets wrong).
8. **Tune** with grid or random search on cross-validation. Touch the **test set once**, at the very end.
9. **Interpret and communicate:** coefficients, feature importance, SHAP, and the business story in a Power BI/Tableau dashboard (Part 5).
10. **Ship and monitor:** joblib pipeline → FastAPI → Streamlit → Docker → cloud, with drift monitoring and a retraining plan (Part 7).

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
| Natural-language questions over a database | Text-to-SQL with schema in the prompt | Agent with a SQL tool and validation |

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
| Temperature | $p_k \propto e^{z_k/T}$ |

## 10.4 Twenty interview questions to test yourself

1. Why divide by $n - 1$ in the sample variance? *(§2.4)*
2. Mean or median for house prices? Why? *(§2.3)*
3. What does a p-value of 0.03 mean, and what does it *not* mean? *(§2.11)*
4. INNER vs LEFT JOIN. Why can `COUNT(*)` give 1 for an empty department after a LEFT JOIN? *(§3.5)*
5. WHERE vs HAVING. *(§3.4)*
6. How do you handle 30% missing values in a numeric column? *(§4.4)*
7. One-hot vs ordinal encoding, and what the dummy-variable trap is. *(§4.5)*
8. What is data leakage? Give two examples. *(§4.7)*
9. Derive the OLS slope. *(§6.2)*
10. $R^2$ vs adjusted $R^2$. *(§6.2)*
11. What does VIF measure? Does multicollinearity hurt predictions? *(§6.2)*
12. Ridge vs Lasso: which one sets coefficients to exactly 0, and why? *(§6.2)*
13. Precision vs recall for fraud detection. *(§6.5)*
14. Why is accuracy misleading on imbalanced data? *(§6.5)*
15. Gini vs entropy; why trees overfit and how to stop it. *(§6.8)*
16. Bagging vs boosting. *(§6.9)*
17. How do you choose $k$ in K-means? *(§6.12)*
18. Why does ReLU help with vanishing gradients? *(§8.2)*
19. Explain self-attention and why the scores are scaled by $\sqrt{d_k}$. *(§9.1)*
20. Walk through a RAG pipeline. How would you reduce hallucinations further? *(§9.5)*

## 10.5 Suggested viewing order (if you only watch ten things)

1. **CS50P** (Python), the lectures you need. Parts 1–2.
2. **StatQuest: Statistics Fundamentals** playlist. Part 2.
3. **Alex The Analyst: SQL Basics → Intermediate → Advanced**. Part 3.
4. **Keith Galli: "Complete Python Pandas Data Science Tutorial"**. Part 4.
5. **Alex The Analyst: Power BI** (or a Tableau full course). Part 5.
6. **StatQuest: Machine Learning** playlist (regression → trees → boosting). Part 6.
7. **Andrew Ng: Machine Learning Specialization** (Coursera, free to audit), for the deeper theory behind Part 6.
8. **TechWorld with Nana: Docker** + **freeCodeCamp: Git and GitHub**. Part 7.
9. **3Blue1Brown: Neural networks** + **Karpathy: micrograd**. Part 8.
10. **Karpathy: Intro to LLMs** + **DeepLearning.AI: LangChain: Chat with Your Data**. Part 9.

# Appendix: A–Z glossary

| Term | Meaning |
|---|---|
| **Accuracy** | The fraction of predictions that are correct: (TP + TN)/total. Misleading when the classes are imbalanced. |
| **Activation function** | A non-linear function applied to a neuron's weighted sum (ReLU, sigmoid, tanh, softmax). |
| **Adam** | An optimiser combining momentum and adaptive per-parameter learning rates; the default for deep learning. |
| **Adjusted R²** | R² penalised for the number of predictors; it only rises if a new feature genuinely helps. |
| **AIC / BIC** | Model-selection criteria balancing fit against complexity (lower is better); BIC penalises extra parameters more. |
| **ANOVA** | Analysis of variance: tests whether three or more group means differ. |
| **API** | An interface for programs to communicate; web APIs exchange JSON over HTTP. |
| **AUC (ROC-AUC)** | The area under the ROC curve: the probability the model ranks a random positive above a random negative (0.5 = random, 1 = perfect). |
| **Backpropagation** | Computing the gradient of the loss with respect to every weight using the chain rule, from the output backwards. |
| **Bagging** | Bootstrap aggregating: train models on bootstrap samples and average them (random forest). It reduces variance. |
| **Batch / epoch** | A subset of the data used for one update / one full pass over the training data. |
| **Bias (statistics / ML)** | Systematic error / a model too simple to capture the pattern (underfitting). Also: a neuron's offset term. |
| **Bias–variance trade-off** | Simple models have high bias; complex models have high variance. The goal is the sweet spot with the lowest test error. |
| **Bootstrap** | Resampling the data with replacement to estimate uncertainty or to build ensembles. |
| **Box plot** | A five-number-summary chart (min, Q1, median, Q3, max) with outliers beyond 1.5×IQR. |
| **Categorical variable** | A variable taking labels (nominal: colour; ordinal: low/medium/high). |
| **Central Limit Theorem** | The means of large samples are approximately normally distributed, whatever the population's shape. |
| **Chunking** | Splitting documents into overlapping pieces for RAG. |
| **Classification** | Predicting a category (spam/not spam). |
| **Clustering** | Grouping unlabelled data by similarity (K-means, hierarchical). |
| **CNN** | Convolutional neural network: learns spatial patterns in images with sliding filters. |
| **Coefficient** | A model's learned weight on a feature; in linear regression, the change in y per unit change in that feature. |
| **Confidence interval** | A range that, under repeated sampling, contains the true parameter a stated percentage of the time (e.g. 95%). |
| **Confusion matrix** | The table of TP, FP, FN and TN counts for a classifier. |
| **Container (Docker)** | A running, isolated instance of an image that packages the code and its environment. |
| **Correlation (r)** | The strength and direction of a linear relationship, from −1 to 1. Correlation is not causation. |
| **Cosine similarity** | Similarity between two vectors measured by the angle between them; the standard for embeddings. |
| **Cross-entropy** | A loss for probabilistic classification: −log(probability of the true class). |
| **Cross-validation** | Splitting the training data into k folds, training on k−1 and validating on the remaining one, rotating through all k. A robust performance estimate. |
| **CTE** | Common Table Expression: a named temporary result in SQL (`WITH name AS (...)`). |
| **DAX** | Data Analysis Expressions: Power BI's formula language for measures and calculated columns. |
| **Data leakage** | Information unavailable at prediction time leaking into training, giving falsely good scores. |
| **DataFrame** | A pandas 2-D table with labelled rows and columns. |
| **Decision tree** | A model that splits the data with if/else rules chosen to maximise purity (Gini or entropy). |
| **Dimensionality reduction** | Reducing the number of features while keeping the information (PCA). |
| **Dropout** | Randomly disabling neurons during training to reduce overfitting. |
| **Dummy variables** | 0/1 columns from one-hot encoding; drop one to avoid the dummy-variable trap (perfect multicollinearity). |
| **EDA** | Exploratory Data Analysis: summarising and visualising data to understand it before modelling. |
| **Embedding** | A dense vector representing meaning (of words, sentences, images). |
| **Encoding** | Converting categories to numbers (one-hot, ordinal/label, target encoding). |
| **Ensemble** | A combination of several models (bagging, boosting, stacking). |
| **Entropy** | A measure of impurity or uncertainty: −Σ p log₂ p. |
| **F1 score** | The harmonic mean of precision and recall. |
| **Feature / target** | An input variable (X) / the variable to predict (y). |
| **Feature engineering** | Creating better input variables from raw data (ratios, dates, aggregates). |
| **Feature scaling** | Putting features on comparable scales (standardisation, min–max). |
| **Fine-tuning** | Further training a pretrained model on a specific task. |
| **GROUP BY** | SQL clause that aggregates rows sharing values. |
| **Gini impurity** | 1 − Σ p²: the chance of misclassifying a random element; used by CART trees. |
| **Gradient descent** | Iteratively moving the parameters opposite to the gradient of the loss, to minimise it. |
| **Gradient boosting** | Sequentially adding trees, each fitted to the residuals (errors) of the current ensemble. |
| **Hallucination** | An LLM producing fluent but false content. |
| **Heteroscedasticity** | Residual variance that changes with the fitted values; it violates an OLS assumption. |
| **Hyperparameter** | A setting chosen before training (k, max_depth, learning rate), not learned from the data. |
| **Hypothesis test** | A procedure for deciding whether the data give evidence against a null hypothesis H₀. |
| **Imputation** | Filling in missing values (mean, median, mode, KNN, model-based). |
| **IQR** | The interquartile range, Q3 − Q1; outliers lie beyond Q1 − 1.5·IQR or Q3 + 1.5·IQR. |
| **JOIN** | Combining rows from tables on a key (INNER, LEFT, RIGHT, FULL). |
| **K-means** | Clustering by repeatedly assigning points to the nearest centroid and recomputing the centroids. |
| **KNN** | k-nearest neighbours: predicts from the k most similar training points. |
| **KPI** | Key Performance Indicator: a headline business metric on a dashboard. |
| **Kurtosis** | The heaviness of a distribution's tails relative to a normal distribution. |
| **Lasso (L1)** | Regression with an absolute-value penalty; it can shrink coefficients to exactly 0 (feature selection). |
| **Learning rate (η)** | The step size in gradient descent. |
| **LLM** | Large language model: a huge Transformer trained to predict the next token. |
| **LOD expression** | Tableau's Level of Detail calculations (FIXED, INCLUDE, EXCLUDE). |
| **Log loss** | Binary cross-entropy, the loss for logistic regression. |
| **Logistic regression** | A linear model passed through a sigmoid, to predict class probabilities. |
| **LSTM** | Long Short-Term Memory: an RNN with gates and a cell state for long-range memory. |
| **MAE / MSE / RMSE** | Mean absolute error / mean squared error / its square root (in y's units). |
| **Mean / median / mode** | The average / the middle value / the most frequent value. |
| **Measure (Power BI)** | A DAX calculation evaluated dynamically in the current filter context. |
| **MLOps** | Practices for deploying, monitoring and maintaining ML models in production. |
| **Multicollinearity** | Predictors highly correlated with each other; it inflates the coefficients' standard errors (measured by VIF). |
| **Naive Bayes** | A classifier applying Bayes' theorem with the "naive" assumption that features are independent. |
| **Normal distribution** | The symmetric bell curve; 68–95–99.7% of values lie within 1, 2 and 3 SDs of the mean. |
| **Normalisation** | Rescaling values (often to 0–1); in databases, organising tables to reduce redundancy. |
| **Null hypothesis (H₀)** | The default "no effect / no difference" claim that a test tries to reject. |
| **NumPy** | Python's library for fast numerical arrays. |
| **OLS** | Ordinary least squares: chooses the coefficients that minimise the sum of squared residuals. |
| **One-hot encoding** | One 0/1 column per category. |
| **Outlier** | A value far from the rest of the data. |
| **Overfitting** | A model memorising the noise in its training data: great training score, poor test score. |
| **p-value** | The probability of results at least as extreme as those observed, *if H₀ were true*. |
| **pandas** | Python's library for tabular data (DataFrames). |
| **PCA** | Principal Component Analysis: rotates the data onto the uncorrelated directions of maximum variance. |
| **Pipeline** | A scikit-learn object chaining preprocessing and model steps, so they are fitted together and leakage is avoided. |
| **Precision** | TP/(TP + FP): of the cases predicted positive, how many really are positive. |
| **Primary / foreign key** | A column uniquely identifying each row / a column referencing another table's primary key. |
| **Prompt** | The input text given to an LLM. |
| **Q–Q plot** | Plots sample quantiles against theoretical (normal) quantiles; a straight line means approximately normal. |
| **R² (coefficient of determination)** | The fraction of the target's variance explained by the model. |
| **RAG** | Retrieval-Augmented Generation: retrieve relevant documents and feed them to the LLM as context. |
| **Random forest** | Many decorrelated decision trees (bootstrap samples + random feature subsets), averaged. |
| **Recall (sensitivity)** | TP/(TP + FN): of the actual positives, how many were caught. |
| **Regression** | Predicting a continuous number. |
| **Regularisation** | Penalising model complexity to reduce overfitting (L1, L2, dropout). |
| **ReLU** | max(0, z): the default hidden-layer activation. |
| **Residual** | Actual − predicted. |
| **Ridge (L2)** | Regression with a squared penalty; it shrinks coefficients but never makes them exactly 0. |
| **RNN** | Recurrent neural network: processes sequences with a hidden state carried between steps. |
| **ROC curve** | True-positive rate against false-positive rate across all thresholds. |
| **Sampling** | Selecting a subset of a population (random, stratified, systematic, cluster). |
| **Sigmoid** | 1/(1 + e^(−z)): maps any number to (0, 1). |
| **Silhouette score** | A clustering quality measure from −1 to 1: (b − a)/max(a, b). |
| **Skewness** | The asymmetry of a distribution (right-skewed means a long right tail; there, mean > median). |
| **Softmax** | Turns K scores into probabilities summing to 1. |
| **SQL** | Structured Query Language, for querying relational databases. |
| **Standard deviation** | The typical distance of values from the mean (the square root of the variance). |
| **Standard error** | The standard deviation of a sample statistic (e.g. of the mean: σ/√n). |
| **Standardisation** | (x − mean)/SD, giving mean 0 and SD 1. |
| **Stratified split** | A split that preserves the class proportions in each part. |
| **SVM** | Support vector machine: finds the maximum-margin separating boundary; kernels allow non-linear boundaries. |
| **t-test** | Tests means when σ is unknown, using the t distribution. |
| **Temperature** | The LLM sampling randomness setting. |
| **Test set** | Held-out data, used once to estimate final real-world performance. |
| **Token** | A sub-word unit of text processed by an LLM. |
| **Train/validation/test split** | Data for fitting / for tuning / for final evaluation. |
| **Transfer learning** | Reusing a model pretrained on a large dataset for a new task. |
| **Transformer** | The attention-based architecture behind modern LLMs. |
| **Type I / Type II error** | Rejecting a true H₀ (a false positive, rate α) / failing to reject a false H₀ (a false negative, rate β). |
| **Underfitting** | A model too simple to capture the pattern: poor scores on both training and test data. |
| **Variance** | The average squared deviation from the mean. In ML: sensitivity to the particular training set (overfitting). |
| **Vector database** | Stores embeddings for fast similarity search. |
| **VIF** | Variance Inflation Factor, 1/(1 − R²ⱼ): how much a coefficient's variance is inflated by multicollinearity (above 5–10 is a concern). |
| **WCSS** | Within-cluster sum of squares; plotted against k for the elbow method. |
| **Window function** | An SQL calculation across related rows that doesn't collapse them (`ROW_NUMBER`, `RANK`, running `SUM() OVER`). |
| **XGBoost** | An optimised, regularised gradient-boosting library; often the strongest model on tabular data. |
| **z-score** | (x − μ)/σ: how many standard deviations a value is from the mean. |
