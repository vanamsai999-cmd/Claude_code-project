# Day 5: Neural networks, Generative AI and deployment

Today's goal: understand how neural networks and large language models work (without the hype), build a question-answering app over your own documents (RAG), and put a model online.

## 5.1 Neural networks in one go

::: terms
**Key terms for §5.1**

| Term | Meaning |
|---|---|
| **Neuron** | Computes a weighted sum of its inputs plus a bias, then applies an activation function. |
| **Weight / bias** | The numbers the network learns. |
| **Activation function** | Adds the non-linearity that lets networks learn curves: **ReLU** $\max(0, z)$, **sigmoid** (0 to 1), **softmax** (probabilities over several classes). |
| **Layer** | A row of neurons. Input layer → hidden layers → output layer. "Deep" = many hidden layers. |
| **Forward pass** | Pushing inputs through the network to get a prediction. |
| **Loss function** | How wrong the prediction is (MSE for numbers, cross-entropy for classes). |
| **Gradient descent** | Repeatedly nudging every weight a little in the direction that lowers the loss. |
| **Learning rate** | How big each nudge is. |
| **Backpropagation** | The efficient way of computing every weight's gradient, working backwards from the loss. |
| **Epoch** | One full pass through the training data. |
| **CNN / RNN / LSTM** | Networks specialised for images (convolutional) and sequences (recurrent; LSTM remembers longer). |
:::

::: idea
**In plain English.** A neural network is many tiny logistic-regression-like units stacked in layers. Each one adds up its inputs with weights and passes the result on. Training is "guess, measure how wrong, adjust all the weights a little, repeat" millions of times. It's the same idea as fitting a line, just with millions of adjustable numbers.
:::

**Worked example: a forward pass.** Inputs $x_1 = 2$, $x_2 = 1$. One hidden neuron with weights 0.5 and −1, bias 0.5, ReLU; one output neuron with weight 2, bias −0.5, sigmoid.

1. Hidden: $z = 0.5 \times 2 + (-1) \times 1 + 0.5 = 0.5$; ReLU gives $h = \max(0, 0.5) = 0.5$.
2. Output: $z = 2 \times 0.5 - 0.5 = 0.5$; sigmoid gives $1/(1 + e^{-0.5}) = 0.622$.
3. The network says "62% probability of class 1".

**Worked example: gradient descent.** Minimise $L(w) = (w - 3)^2$ (the best $w$ is obviously 3), starting at $w = 0$ with learning rate 0.1.

1. Gradient $L'(w) = 2(w - 3)$. At $w = 0$: $-6$. Update $w \leftarrow w - 0.1 \times (-6) = 0.6$. Loss falls from 9 to 5.76.
2. At $w = 0.6$: gradient $-4.8$, so $w = 0.6 + 0.48 = 1.08$. Loss 3.69.
3. Each step closes 20% of the gap to 3. Too large a learning rate (try 1.1) overshoots and diverges; too small crawls.

A real network does exactly this, but for millions of weights at once, with backpropagation supplying every gradient.

**A first network in Keras** (handwritten digits, MNIST, built into Keras):

```python
import tensorflow as tf
from tensorflow import keras

(X_train, y_train), (X_test, y_test) = keras.datasets.mnist.load_data()
X_train, X_test = X_train / 255.0, X_test / 255.0       # scale pixels from 0–255 to 0–1

model = keras.Sequential([
    keras.layers.Input(shape=(28, 28)),
    keras.layers.Flatten(),                         # 28×28 image -> 784 numbers
    keras.layers.Dense(128, activation="relu"),     # hidden layer: 784×128 + 128 = 100,480 parameters
    keras.layers.Dense(10, activation="softmax"),   # one probability per digit: 128×10 + 10 = 1,290
])
model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
model.fit(X_train, y_train, epochs=5, validation_split=0.1)
model.evaluate(X_test, y_test)                      # about 97–98% accuracy
```

- `Dense(128)` connects every input to 128 neurons. Parameters = inputs × neurons + one bias per neuron. Total: 101,770.
- `softmax` turns 10 scores into 10 probabilities that add up to 1 (§5.2 works one out).
- `adam` is an improved gradient descent that adapts the step size for each weight. `sparse_categorical_crossentropy` is the loss for integer class labels.
- `validation_split=0.1` holds back 10% of the training data to watch for overfitting during training.

**Specialised networks, briefly.** **CNNs** slide small filters over an image to detect edges, then shapes, then objects; they power image recognition. **RNNs and LSTMs** read sequences one step at a time, carrying a memory; they were the standard for text until **Transformers** (§5.2) replaced them, because Transformers read the whole sequence at once and handle long-range context better.

::: practice
**✎ Practice 5.1** (answers: A5.1)

1. Redo the forward pass with inputs $x_1 = 1$, $x_2 = 3$. What does ReLU do here?
2. Do three steps of gradient descent on $L(w) = (w - 3)^2$ from $w = 0$ with learning rate 0.5. What happens? Then try 1.0.
3. How many parameters does `Dense(64)` have if its input has 100 numbers?
:::

## 5.2 How large language models work

::: terms
**Key terms for §5.2**

| Term | Meaning |
|---|---|
| **LLM** | Large language model: a huge Transformer network trained to predict the next token of text (GPT, Llama, Gemini, Claude). |
| **Token** | A chunk of text the model reads: roughly ¾ of a word in English. "unbelievable" might be "un" + "believ" + "able". |
| **Context window** | How many tokens the model can see at once (prompt plus answer). |
| **Transformer** | The 2017 architecture ("Attention Is All You Need") behind every modern LLM. |
| **Self-attention** | Each token looks at every other token and decides which ones matter for its meaning. |
| **Logits** | The raw scores the model gives every possible next token. |
| **Softmax** | Turns logits into probabilities: $p_i = e^{z_i}/\sum_j e^{z_j}$. |
| **Temperature** | Divides the logits before softmax: low (0–0.3) = focused and repeatable; high (1+) = varied and creative. |
| **Hallucination** | A fluent, confident answer that is false. |
| **Fine-tuning** | Further training a pre-trained model on your own examples. |
:::

::: idea
**In plain English.** An LLM is an extremely good autocomplete. Given the text so far, it scores every possible next token, picks one, adds it, and repeats. Trained on a vast amount of text, "predict the next word well" turns out to require a lot of knowledge and reasoning. But it has no built-in fact-checker, which is why it can confidently make things up.
:::

**Attention, intuitively.** In "The animal didn't cross the street because **it** was too tired", the model must work out that *it* means *the animal*. Self-attention lets the token "it" give a high weight to "animal" and a low weight to "street". Many attention "heads" run in parallel, each learning a different kind of relationship (grammar, meaning, position).

**Worked example: softmax and temperature.** The model's logits for three candidate next words are 2, 1 and 0.

1. $e^2 = 7.389$, $e^1 = 2.718$, $e^0 = 1$; total $= 11.107$.
2. Probabilities: $7.389/11.107 = 0.665$, $0.245$, $0.090$.
3. **Temperature 0.5:** divide the logits by 0.5 to get 4, 2, 0. $e^4 = 54.60$, $e^2 = 7.39$, $e^0 = 1$; total 62.99. Probabilities $0.867, 0.117, 0.016$: the top word becomes far more likely.
4. **Temperature 2:** logits 1, 0.5, 0 give probabilities $0.506, 0.307, 0.186$: flatter, more random.

Use low temperature for facts, code and data extraction; higher for brainstorming and creative writing.

**Three ways to make an LLM do your task, cheapest first.**

| Approach | What it is | When |
|---|---|---|
| **Prompting** | Write clear instructions and examples (§5.4) | Always try first |
| **RAG** | Give the model the relevant documents at question time (§5.5) | It needs your private or up-to-date information |
| **Fine-tuning** | Train it further on many examples | You need a consistent style or format at scale, and prompting isn't enough |

::: practice
**✎ Practice 5.2** (answers: A5.2)

1. Compute the softmax of logits 3, 1, 1. Then with temperature 0.5.
2. Why does an LLM sometimes "hallucinate" a fake reference? Explain using "next-token prediction".
3. You want a chatbot that answers questions about your company's 2026 HR policy. Prompting, RAG or fine-tuning? Why?
:::

## 5.3 Embeddings and similarity search

::: terms
**Key terms for §5.3**

| Term | Meaning |
|---|---|
| **Embedding** | A list of numbers (a vector) representing the meaning of a piece of text. Similar meanings get nearby vectors. |
| **Embedding model** | A model that turns text into embeddings (e.g. `all-MiniLM-L6-v2`, 384 numbers per text). |
| **Cosine similarity** | How closely two vectors point the same way: $\cos\theta = \dfrac{a \cdot b}{\lVert a\rVert\,\lVert b\rVert}$, from −1 to 1. |
| **Vector database** | Stores embeddings and finds the nearest ones to a query quickly (Chroma, FAISS, Pinecone, Redis). |
| **Semantic search** | Searching by meaning rather than exact words: "car" finds "vehicle". |
:::

::: idea
**In plain English.** An embedding is GPS coordinates for meaning. "How do I reset my password?" and "I forgot my login" land close together, even though they share no words. Searching then means "find the stored texts whose coordinates are nearest to the question's coordinates".
:::

**Worked example: cosine similarity.** $a = (1, 2, 2)$ and $b = (2, 1, 2)$.

1. Dot product: $1 \times 2 + 2 \times 1 + 2 \times 2 = 8$.
2. Lengths: $\lVert a\rVert = \sqrt{1 + 4 + 4} = 3$; $\lVert b\rVert = 3$.
3. $\cos\theta = 8/(3 \times 3) = 0.889$: very similar.
4. If the embeddings are normalised to length 1 (as `normalize_embeddings=True` does), cosine similarity is just the dot product.

```python
from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")           # free, runs in Colab, no API key
texts = ["How do I reset my password?", "I forgot my login details", "Best pizza in London"]
emb = model.encode(texts, normalize_embeddings=True)       # shape (3, 384)
print(np.round(emb @ emb.T, 2))                            # similarity of every pair
```

The first two sentences score far higher with each other than with the pizza sentence.

::: practice
**✎ Practice 5.3** (answers: A5.3)

1. Compute the cosine similarity of $(1, 0, 1)$ and $(0, 1, 1)$, and of $(1, 1)$ and $(-1, -1)$. Interpret both.
2. Run the code above with your own three sentences. Do the scores match your intuition?
3. Why would keyword search fail for "cheap flights" against a document saying "low-cost airfares"?
:::

## 5.4 Prompting and calling an LLM from Python

::: terms
**Key terms for §5.4**

| Term | Meaning |
|---|---|
| **Prompt** | The text you send the model. |
| **System prompt** | Standing instructions that set the model's role and rules for the whole conversation. |
| **Zero-shot / few-shot** | Asking with no examples / including a few worked examples in the prompt. |
| **API** | A way for your code to send requests to a service (the LLM provider) and get answers back. |
| **API key** | A secret password for the API. Never put it in code you share or upload. |
| **LangChain** | A Python library that wraps different LLM providers and adds tools for prompts, memory, document loading and RAG. |
| **Structured output** | Asking for JSON (or another fixed format) so your code can use the answer. |
:::

::: idea
**In plain English.** Treat the model like a very capable new colleague who knows nothing about your situation. Say who they are, what the task is, what information to use, what format you want, and show an example. Vague prompts get vague answers.
:::

**A good prompt has five parts:** role ("You are a data analyst"), task, context or data, constraints ("use only the data given; if unsure say so"), and output format ("a table with columns…"). Add one or two examples (few-shot) for anything with a specific format.

**Calling a model (the course uses Groq, which offers free API access to open models such as Llama).** Get a key at console.groq.com, then in Colab click the 🔑 **Secrets** icon on the left, add `GROQ_API_KEY`, and enable notebook access:

```python
!pip install -q groq langchain-groq
from google.colab import userdata
import os
os.environ["GROQ_API_KEY"] = userdata.get("GROQ_API_KEY")   # read the key from Colab Secrets, never type it into code

from groq import Groq
client = Groq()
resp = client.chat.completions.create(
    model="llama-3.1-8b-instant",            # check console.groq.com for current model names
    temperature=0.2,
    messages=[
        {"role": "system", "content": "You are a concise data-science tutor."},
        {"role": "user", "content": "Explain precision vs recall in two sentences."},
    ],
)
print(resp.choices[0].message.content)
```

**The same with LangChain** (switching provider is then a one-line change):

```python
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)
prompt = ChatPromptTemplate.from_messages([
    ("system", "Classify the review as Positive, Negative or Neutral. Reply with one word."),
    ("user", "{review}"),
])
chain = prompt | llm                              # the | joins steps into a chain
print(chain.invoke({"review": "Delivery was late but the food was great."}).content)
```

**Keeping API keys safe.** Use Colab Secrets or a `.env` file (with `python-dotenv`, as the course does), add `.env` to `.gitignore`, and never paste a key into a notebook you share or a GitHub repository. If a key is ever exposed, revoke it in the provider's console straight away.

::: practice
**✎ Practice 5.4** (answers: A5.4)

1. Rewrite this weak prompt as a strong one using the five parts: "Tell me about this data."
2. Write a few-shot prompt that turns messy job titles ("sr data scientist", "Data Sci. II") into a standard form.
3. Why use `temperature=0` for classification?
:::

## 5.5 RAG: chat with your own documents

::: terms
**Key terms for §5.5**

| Term | Meaning |
|---|---|
| **RAG** | Retrieval-Augmented Generation: find the relevant passages first, then ask the LLM to answer *using them*. |
| **Document loader** | Reads files (PDF, Word, web pages) into text. |
| **Chunking** | Splitting long text into overlapping pieces (e.g. 500 characters with 50 overlap) small enough to retrieve precisely. |
| **Retriever** | Finds the top-$k$ chunks most similar to the question. |
| **Grounding** | Making the answer rely on retrieved sources, which reduces hallucination and allows citations. |
:::

::: idea
**In plain English.** RAG is an open-book exam. Instead of hoping the model memorised your company handbook, you (1) cut the handbook into small passages, (2) store each passage's embedding, (3) when a question comes in, find the few most relevant passages, and (4) give them to the model with the instruction "answer using only these".
:::

**The pipeline.** *Indexing (once):* load → chunk → embed → store. *Answering (each question):* embed the question → retrieve the top chunks → build a prompt with them → the LLM answers with sources.

**A complete RAG app in Colab** (free: local embeddings and Chroma, with Groq for the answer). It uses the course's `budget_speech.pdf`, like the course notebook:

```python
!pip install -q langchain-community langchain-text-splitters pypdf chromadb sentence-transformers groq

# 1. Load and chunk
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
docs = PyPDFLoader("budget_speech.pdf").load()                 # one Document per page
chunks = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50).split_documents(docs)

# 2. Embed and store
import chromadb
from sentence_transformers import SentenceTransformer
embedder = SentenceTransformer("all-MiniLM-L6-v2")
db = chromadb.Client().create_collection("budget")
db.add(ids=[str(i) for i in range(len(chunks))],
       documents=[c.page_content for c in chunks],
       metadatas=[{"page": c.metadata.get("page", 0)} for c in chunks],
       embeddings=embedder.encode([c.page_content for c in chunks]).tolist())

# 3. Retrieve
def retrieve(question, k=4):
    res = db.query(query_embeddings=embedder.encode([question]).tolist(), n_results=k)
    return list(zip(res["documents"][0], res["metadatas"][0]))

# 4. Generate a grounded answer
from groq import Groq
client = Groq()
def ask(question):
    context = "\n\n".join(f"[page {m['page'] + 1}] {d}" for d, m in retrieve(question))
    prompt = (f"Answer the question using ONLY the context below. Cite page numbers. "
              f"If the answer isn't in the context, say you don't know.\n\n"
              f"Context:\n{context}\n\nQuestion: {question}")
    r = client.chat.completions.create(model="llama-3.1-8b-instant", temperature=0,
                                       messages=[{"role": "user", "content": prompt}])
    return r.choices[0].message.content

print(ask("Who presented the budget, and what were the main announcements?"))
```

**Line by line.**

- `PyPDFLoader(...).load()` gives one document per page, each with `metadata["page"]` (counted from 0, hence `+ 1` when showing it).
- `RecursiveCharacterTextSplitter` splits on paragraphs, then sentences, then words, to keep chunks natural; the 50-character overlap stops an idea being cut in half at a boundary.
- `chromadb.Client()` is an in-memory vector database. `db.add` stores each chunk's text, metadata and embedding.
- `db.query` embeds nothing itself here: we pass the question's embedding, and it returns the `n_results` nearest chunks.
- The prompt says "ONLY the context" and "say you don't know": these two lines are what make RAG reduce hallucination.

**Making RAG better.** Tune the chunk size (too small loses context; too big dilutes the match). Retrieve more chunks, then re-rank them. Add metadata filters (only 2026 documents). Always test with questions whose answers you know, including ones that *aren't* in the documents.

::: practice
**✎ Practice 5.5** (answers: A5.5)

1. Put these RAG steps in order: retrieve, chunk, generate, embed the chunks, load, embed the question, store.
2. Why do chunks overlap? What goes wrong if `chunk_size` is 50 characters? 50,000?
3. Run the app on a PDF of your own lecture notes and ask three questions, one of which the notes can't answer. Does it say "I don't know"?
:::

## 5.6 Agents and text-to-SQL

::: terms
**Key terms for §5.6**

| Term | Meaning |
|---|---|
| **Agent** | An LLM that can decide to use tools (search, run code, query a database) in a loop until the task is done. |
| **Tool / function calling** | Letting the model ask your code to run a function with arguments it chooses, then reading the result. |
| **Text-to-SQL** | An LLM turning a question in English into a SQL query, which your code runs. |
| **Guardrails** | Rules that limit what the model may do (read-only database access, allowed tools, output checks). |
:::

::: idea
**In plain English.** A chatbot only talks. An agent can *act*: it thinks about what to do, calls a tool, looks at the result, and decides the next step. Text-to-SQL is a simple, useful example: you ask "which city had the most revenue?" and it writes and runs the SQL for you.
:::

**Text-to-SQL on the §2.6 shop database** (the course's "SQL app creation" folder does the same with Streamlit):

```python
import sqlite3, pandas as pd
con = sqlite3.connect("shop.db")
schema = "customers(customer_id, name, city); orders(order_id, customer_id, order_date, amount)"

def text_to_sql(question):
    prompt = (f"SQLite schema: {schema}\nWrite one SQLite query that answers: {question}\n"
              f"Return only the SQL, no explanation, no code fences.")
    r = client.chat.completions.create(model="llama-3.1-8b-instant", temperature=0,
                                       messages=[{"role": "user", "content": prompt}])
    sql = r.choices[0].message.content.strip()
    assert sql.lower().startswith("select"), "Only SELECT queries are allowed"   # a guardrail
    return sql, pd.read_sql(sql, con)

sql, result = text_to_sql("Which city has the highest total order amount?")
print(sql); print(result)        # expect London, 760
```

**Why the guardrail matters:** a model could write `DROP TABLE orders`. Allow only `SELECT`, connect with a read-only user in real systems, and show the SQL to the user so they can check it.

**How agents work (the loop):** the model receives the goal and a list of tools → it replies "call `run_sql` with this query" → your code runs it and sends back the result → the model decides whether to call another tool or answer. Frameworks such as LangChain/LangGraph manage this loop for you.

::: practice
**✎ Practice 5.6** (answers: A5.6)

1. Ask `text_to_sql` three questions from Practice 2.7. Does the SQL match your own answers?
2. Name two risks of letting an LLM run SQL on a company database, and a guardrail for each.
3. What makes something an "agent" rather than a chatbot?
:::

## 5.7 Deployment: saving a model and putting it online

::: terms
**Key terms for §5.7**

| Term | Meaning |
|---|---|
| **Serialisation** | Saving a trained model to a file (`joblib.dump`) so it can be loaded later without retraining. |
| **Streamlit** | A Python library that turns a script into a web app with sliders, buttons and charts: no HTML needed. |
| **FastAPI / Flask** | Libraries for building an **API**: a web address other programs send data to and get predictions back. |
| **Endpoint** | One URL of an API, e.g. `/predict`. |
| **Docker** | Packages your app with everything it needs into a **container** that runs the same anywhere. |
| **Git / GitHub** | Version control (a history of every change) / a website for storing and sharing Git repositories. |
| **MLOps** | The practices for running models in production: versioning, automated retraining, monitoring for **drift** (the world changing). |
:::

::: idea
**In plain English.** A model in a notebook helps no one. Save the whole pipeline (preprocessing and model together) to a file, then wrap it in an app (Streamlit, for people) or an API (FastAPI, for other programs). Docker makes it run anywhere; Git keeps its history.
:::

**1. Save the whole pipeline.**

```python
import joblib
joblib.dump(best, "visa_model.joblib")       # 'best' is the tuned pipeline from §4.7
model = joblib.load("visa_model.joblib")     # later, anywhere: preprocessing included
```

Saving the *pipeline*, not just the model, means the app gets the same imputing and encoding as training, which avoids the most common deployment bug.

**2. A Streamlit app** (save as `app.py`; run with `streamlit run app.py` on your laptop, or deploy free on Streamlit Community Cloud from a GitHub repository):

```python
import streamlit as st, pandas as pd, joblib

model = joblib.load("visa_model.joblib")
st.title("Visa application risk checker")

education = st.selectbox("Education", ["High School", "Bachelor's", "Master's", "Doctorate"])
experience = st.radio("Job experience?", ["Y", "N"])
wage = st.number_input("Prevailing wage", value=70000.0)
# ... one input per remaining feature ...

row = pd.DataFrame([{"continent": "Asia", "education_of_employee": education,
                     "has_job_experience": experience, "requires_job_training": "N",
                     "no_of_employees": 2000, "region_of_employment": "Northeast",
                     "prevailing_wage": wage, "unit_of_wage": "Year",
                     "full_time_position": "Y", "company_age": 20}])
if st.button("Check risk"):
    p = model.predict_proba(row)[0, 1]
    st.metric("Probability of denial", f"{p:.0%}")
```

The input DataFrame must have **the same column names** as the training `X`. (The fixed values shown would be extra widgets in a full app.)

**3. A FastAPI endpoint** (`main.py`; run with `uvicorn main:app --reload`, then open `http://127.0.0.1:8000/docs` to test it in the browser):

```python
from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd, joblib

app = FastAPI()
model = joblib.load("visa_model.joblib")

class Application(BaseModel):            # defines and validates the JSON the API accepts
    continent: str
    education_of_employee: str
    has_job_experience: str
    requires_job_training: str
    no_of_employees: int
    region_of_employment: str
    prevailing_wage: float
    unit_of_wage: str
    full_time_position: str
    company_age: int

@app.post("/predict")
def predict(a: Application):
    p = model.predict_proba(pd.DataFrame([a.model_dump()]))[0, 1]
    return {"denial_probability": round(float(p), 3)}
```

**4. Docker, in four lines** (a `Dockerfile` next to `main.py` and `requirements.txt`):

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Then `docker build -t visa-api .` and `docker run -p 8000:8000 visa-api`.

**5. Git basics** (in a terminal, in your project folder):

```bash
git init                                # start tracking this folder
git add app.py requirements.txt         # stage files (never .env or keys)
git commit -m "First version of visa app"
git remote add origin https://github.com/<you>/visa-app.git
git push -u origin main                 # upload to GitHub
```

**After deployment (MLOps):** log the predictions, watch whether the input data starts to look different from the training data (drift), track the real outcomes when they arrive, and retrain on a schedule.

::: practice
**✎ Practice 5.7** (answers: A5.7)

1. Why save the pipeline rather than only the model?
2. Streamlit or FastAPI: (a) a tool for consultants to try "what if" scenarios, (b) a booking website that needs a risk score for each new application?
3. Your model was trained on 2016 data and it's now 2026. What might have drifted, and how would you notice?
:::

::: watch
**▶ Watch / read:** 3Blue1Brown's "Neural networks" series on YouTube (chapters 1–6, including the visual explanation of attention). Jay Alammar, *The Illustrated Transformer* (jalammar.github.io). The free **Hugging Face LLM Course** (huggingface.co/learn), chapters 1–2. LangChain's official RAG tutorial (docs.langchain.com). Streamlit's "Get started" docs.
:::
