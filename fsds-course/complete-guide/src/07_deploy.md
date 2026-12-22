# Part 7: From notebook to product: saving, APIs, apps, Docker and Git

The course's path: train a model → **pickle** it → serve it through a **Flask** or **FastAPI** endpoint → give it a **Streamlit** UI → package it with **Docker** → deploy to the cloud, using the California housing model.


## 7.1 Saving the model *and* its preprocessing

::: terms
**Key terms for §7.1**

| Term | Meaning |
|---|---|
| **Deployment** | Making a trained model available for others or other systems to use (through an app or an API). |
| **Serialisation (pickling)** | Saving a Python object (such as a fitted model) to a file so it can be loaded again later. `pickle` and `joblib` do this. |
| **Server / client** | The program that listens and answers / the program that asks (a browser, Postman, another app). |
:::


```python
import joblib
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
pipe = Pipeline([("scaler", StandardScaler()), ("model", LinearRegression())]).fit(X_train, y_train)
joblib.dump(pipe, "california.joblib")
pipe = joblib.load("california.joblib")
pipe.predict(new_df[X_train.columns])
```

**Line by line**

- `Pipeline([...]).fit(X_train, y_train)` bundles the scaler and the model, and fits both on the training data.
- `joblib.dump(obj, "file.joblib")` serialises the whole fitted pipeline to disk. joblib is preferred to pickle for objects holding big NumPy arrays (it is faster and the files are smaller). `pickle.dump(obj, open("f.pkl", "wb"))` also works (`"wb"` means write binary).
- `joblib.load(...)` brings it back, ready to predict, in any later script or server. **Load with the same library versions** (record them in `requirements.txt`); a model pickled with one scikit-learn version may not load in another.
- `new_df[X_train.columns]` selects the columns **in exactly the training order**. The model only sees a matrix, so a swapped column silently gives garbage.

> **Why save the pipeline, not just the model.** If you pickle only the model, the API receives raw inputs but the model expects scaled ones, and you get nonsense predictions. (The course's real-time example predicted −1113 for this reason.) Saving the **whole pipeline** keeps preprocessing and model together.

> **Security:** never `pickle.load` or `joblib.load` a file from an untrusted source. Unpickling can run arbitrary code.

## 7.2 Flask (from the course's `Flask/ex1–5.py`)

::: terms
**Key terms for §7.2**

| Term | Meaning |
|---|---|
| **Endpoint / route** | One URL path of an API that does one job, e.g. `/predict`. |
| **HTTP methods** | `GET` (fetch something), `POST` (send data to be processed: used for predictions), `PUT`, `DELETE`. |
| **JSON** | JavaScript Object Notation: the standard text format for API data, e.g. `{"MedInc": 8.3}`. Equivalent to Python dicts and lists. |
| **Request / response** | What the client sends / what the server sends back (with a status code: 200 OK, 404 Not Found, 422 Invalid Input, 500 Server Error). |
| **localhost** | Your own machine (127.0.0.1). |
| **Flask / FastAPI** | Python web frameworks for building APIs and web pages. FastAPI adds automatic validation and docs. |
:::


```python
from flask import Flask, request, jsonify, render_template
import joblib, pandas as pd
app = Flask(__name__)
pipe = joblib.load("california.joblib")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    X = pd.DataFrame([data])
    return jsonify({"prediction": float(pipe.predict(X)[0])})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
```

**Line by line**

- `app = Flask(__name__)` creates the web application. `__name__` tells Flask where to find the `templates/` and `static/` folders.
- `pipe = joblib.load(...)` loads the model **once, at start-up**, not on every request (which would be slow).
- `@app.route("/")` is a **decorator**: it registers the function below it as the handler for the URL path `/` (the home page).
- `render_template("index.html")` returns an HTML page from the `templates/` folder (e.g. a form with input boxes).
- `@app.route("/predict", methods=["POST"])`: this endpoint only accepts **POST** requests (the client sends data in the request body).
- `request.get_json()` parses the JSON body into a Python dict, e.g. `{"MedInc": 8.3, "HouseAge": 41, ...}`.
- `pd.DataFrame([data])` turns one dict into a one-row DataFrame (the list brackets make it a row). The column names come from the keys.
- `pipe.predict(X)[0]` gives the first (only) prediction. `float(...)` converts it from a NumPy float, which JSON can't serialise, to a Python float.
- `jsonify({...})` returns a JSON response with the correct content type.
- `if __name__ == "__main__":` runs only when the file is executed directly (`python app.py`), not when imported. `debug=True` gives auto-reload and helpful error pages, **for development only**.

**Testing it:**

```bash
curl -X POST http://localhost:5000/predict -H "Content-Type: application/json" \
     -d '{"MedInc": 8.3, "HouseAge": 41, "AveRooms": 6.98, "AveBedrms": 1.02, "Population": 322, "AveOccup": 2.55, "Latitude": 37.88, "Longitude": -122.23}'
```

`curl` sends an HTTP request from the terminal. `-X POST` sets the method, `-H` adds a header saying the body is JSON, and `-d` is the data (body). Postman does the same with a GUI.

## 7.3 FastAPI (the course's Docker app uses this)

::: terms
**Key terms for §7.3**

| Term | Meaning |
|---|---|
| **Pydantic** | A library that defines data schemas with types and validates incoming data against them. |
| **Uvicorn** | The fast server that runs FastAPI apps (an ASGI server). |
:::


FastAPI is faster than Flask, **validates the input automatically** (wrong types get a clear 422 error), and generates **interactive documentation** at `/docs` where you can try the API in a browser.

```python
from fastapi import FastAPI
from pydantic import BaseModel
import joblib, pandas as pd

app = FastAPI(title="California Housing API")
pipe = joblib.load("california.joblib")

class House(BaseModel):
    MedInc: float; HouseAge: float; AveRooms: float; AveBedrms: float
    Population: float; AveOccup: float; Latitude: float; Longitude: float

@app.post("/predict")
def predict(h: House):
    X = pd.DataFrame([h.model_dump()])
    return {"median_value_usd": round(float(pipe.predict(X)[0]) * 100_000, 0)}
```

**Line by line**

- `class House(BaseModel):` defines a **Pydantic schema**: the exact fields and types the API expects. If a client sends `"MedInc": "abc"` or forgets a field, FastAPI automatically rejects the request with a 422 error explaining what's wrong.
- `@app.post("/predict")` registers a POST endpoint (shorthand for a route with `methods=["POST"]`).
- `def predict(h: House):`: the **type hint** `House` tells FastAPI to parse and validate the JSON body into a `House` object.
- `h.model_dump()` turns the validated object back into a dict (called `.dict()` in Pydantic v1).
- The returned dict is converted to JSON automatically. The target is in units of \$100,000, hence `* 100_000`.
- **Run it** with `uvicorn california_app:app --reload --port 8000`: `california_app` is the file name (without `.py`), `app` is the variable name, and `--reload` restarts on code changes. Then open `http://localhost:8000/docs`.

## 7.4 Streamlit (a UI with no HTML)

::: terms
**Key terms for §7.4**

| Term | Meaning |
|---|---|
| **Streamlit** | A library that turns a Python script into an interactive web app, with no HTML or JavaScript. |
:::


```python
import streamlit as st, joblib, pandas as pd
pipe = joblib.load("california.joblib")
st.title("California House Price Predictor")
inc = st.slider("Median income (×$10k)", 0.5, 15.0, 3.5)
age = st.number_input("House age", 1, 52, 20)
if st.button("Predict"):
    X = pd.DataFrame([{"MedInc": inc, "HouseAge": age, ...}])
    st.metric("Predicted value", f"${pipe.predict(X)[0]*100_000:,.0f}")
uploaded = st.file_uploader("Or upload a CSV")
if uploaded is not None:
    batch = pd.read_csv(uploaded); batch["prediction"] = pipe.predict(batch)
    st.dataframe(batch); st.download_button("Download", batch.to_csv(index=False), "preds.csv")
```

**Line by line**

- Streamlit **reruns the whole script from top to bottom** every time the user changes a widget. That keeps the code simple: it reads like a normal script.
- `st.title(...)` shows a page title.
- `st.slider(label, min, max, default)` shows a slider and **returns its current value** into `inc`.
- `st.number_input(label, min, max, default)` is a numeric box.
- `if st.button("Predict"):` is True only on the run triggered by the click.
- `st.metric(label, value)` shows a big KPI-style number. `f"${x:,.0f}"` formats with thousands separators and 0 decimals, e.g. `$412,345`.
- `st.file_uploader` lets the user upload a CSV. It returns a file object, or `None` before any upload.
- `st.dataframe(...)` shows an interactive table. `st.download_button` lets the user download the predictions.
- **Run it** with `streamlit run streamlit_app.py`; it opens at `localhost:8501`. To share it for free, deploy on Streamlit Community Cloud from a GitHub repo.
- Tip: wrap the model loading in a function decorated with `@st.cache_resource`, so it isn't reloaded on every rerun.

## 7.5 Docker (the course's `DOCKER Setup`)

::: terms
**Key terms for §7.5**

| Term | Meaning |
|---|---|
| **API** | Application Programming Interface: a defined way for programs to talk to each other. A web API receives HTTP requests and returns responses (usually JSON). |
| **Port** | A numbered "door" on a machine that a server listens on (Flask 5000, FastAPI 8000, Streamlit 8501). |
| **Docker image / container** | A packaged, read-only template containing the code, Python, the libraries and the settings / a running instance of an image. |
| **Dockerfile** | The recipe (a text file of instructions) for building an image. |
| **Registry** | Where images are stored and shared (Docker Hub, Azure Container Registry). |
| **Environment variable / `.env`** | Settings stored outside the code (API keys); `.env` is a file of them, loaded with `python-dotenv`. Never commit it. |
:::


**Why Docker?** "It works on my machine" isn't good enough. A container packages your code **together with** the exact Python version, libraries and settings, so it runs identically on a laptop, a server or the cloud.

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "california_app:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Line by line**

- `FROM python:3.11-slim` starts from an official base image that already has Python 3.11 on a minimal Linux. ("slim" means smaller.)
- `WORKDIR /app` sets the working folder inside the container. Later commands run there.
- `COPY requirements.txt .` copies the dependency list into the container first. **Why first?** Docker caches each step as a *layer*. If only your code changes, the slow `pip install` layer is reused, so rebuilds take seconds.
- `RUN pip install --no-cache-dir -r requirements.txt` installs the libraries at **build** time. `--no-cache-dir` keeps the image smaller.
- `COPY . .` copies the rest of the project (the code and the `.joblib`/`.pkl` model). A `.dockerignore` file excludes data, `.env` and `.git`.
- `EXPOSE 8000` documents that the app listens on port 8000.
- `CMD [...]` is the command run when a container **starts**. `--host 0.0.0.0` is essential: it accepts connections from outside the container. (`127.0.0.1` would only be reachable from inside it.)

```bash
docker build -t california-api .
docker run -p 8000:8000 california-api
docker ps; docker logs <container_id>; docker stop <container_id>
docker tag california-api <dockerhub_user>/california-api:1.0
docker push <dockerhub_user>/california-api:1.0
```

**Line by line**

- `docker build -t california-api .` builds an image from the Dockerfile in the current folder (`.`) and **tags** (names) it.
- `docker run -p 8000:8000 california-api` starts a container. `-p host:container` maps your machine's port 8000 to the container's port 8000, so `localhost:8000/docs` works. Add `-d` to run it in the background.
- `docker ps` lists running containers; `docker logs` shows their output (for debugging); `docker stop` stops one.
- `docker tag` / `docker push` give the image a registry name with a version, then upload it, so a cloud service can pull and run it: Azure App Service or Container Apps, AWS App Runner or ECS, Google Cloud Run. The course's RAG project uses an **Azure** pipeline.

## 7.6 Git and GitHub (from the course's `Git actions.txt`)

::: terms
**Key terms for §7.6**

| Term | Meaning |
|---|---|
| **Git / GitHub** | Version control: tracks every change to your files / the website that hosts Git repositories for collaboration. |
| **Repository (repo)** | A project folder tracked by Git, including its full history. |
| **Commit / branch / merge / pull request** | A saved snapshot / an independent line of work / combining branches / a request to review and merge a branch. |
:::


```bash
git clone https://github.com/<user>/<repo>.git
git branch -a
git checkout -b dev
git add .
git commit -m "Add EDA notebook"
git push -u origin dev
git pull origin main
git checkout main && git merge dev
git log --oneline; git status; git diff
```

**Line by line**

- `git clone <url>` downloads a copy of a repository, with its full history.
- `git branch -a` lists the local and remote branches (`remotes/origin/...` are the ones on GitHub).
- `git checkout -b dev` creates a new branch called `dev` and switches to it. A branch is an independent line of work, so `main` stays stable while you experiment. (Newer Git also has `git switch -c dev`.)
- `git add .` **stages** all the changed files: it marks them to go into the next snapshot. You can add individual files instead.
- `git commit -m "message"` saves a **snapshot** of the staged changes with a description. Write messages that say *what and why*.
- `git push -u origin dev` uploads your commits to GitHub (`origin` is the default remote name). `-u` remembers the link, so next time `git push` is enough.
- `git pull origin main` fetches others' changes and merges them into your branch. Do this before starting work to avoid conflicts.
- `git checkout main && git merge dev` brings dev's work into main. On teams this is usually done through a **pull request (PR)** on GitHub, with code review.
- `git log --oneline` shows the history; `git status` shows what's changed or staged; `git diff` shows the exact line changes.

Use a **`.gitignore`** file to exclude data files, `.env` (secrets), `__pycache__/` and large model files. **Never commit API keys**: if one is pushed, assume it is stolen and revoke it.

## 7.7 MLOps in brief

::: terms
**Key terms for §7.7**

| Term | Meaning |
|---|---|
| **MLOps** | DevOps practices for ML: tracking, versioning, automated deployment, monitoring and retraining. |
:::


Production ML is more than a model file. It also needs:

- **Experiment tracking:** MLflow logs each run's parameters, metrics and model, so you can compare runs and reproduce the best one.
- **Reproducibility:** pinned versions in `requirements.txt`, random seeds, and data versioning (DVC).
- **CI/CD:** GitHub Actions automatically runs tests and builds and deploys the Docker image on every push.
- **Monitoring:** watch for **data drift** (the inputs change; e.g. incomes inflate), **concept drift** (the relationship changes), and latency and errors.
- **Retraining:** a schedule or a trigger when performance decays.

::: watch
**▶ Watch for Part 7 (deployment)**

1. **Corey Schafer: "Python Flask Tutorial: Full-Featured Web App"** series (Part 1: Getting Started; Part 2: Templates). §7.2.
2. **freeCodeCamp: "FastAPI Course for Beginners"** (or search *"FastAPI tutorial"* by Patrick Loeber or ArjanCodes). §7.3.
3. **freeCodeCamp: "Build 12 Data Science Apps with Python and Streamlit – Full Course"** (Data Professor). §7.4.
4. **TechWorld with Nana: "Docker Tutorial for Beginners [FULL COURSE in 3 Hours]"**, or her shorter *"Docker Crash Course for Absolute Beginners"*. §7.5.
5. **freeCodeCamp: "Git and GitHub for Beginners – Crash Course"**. §7.6.
6. **Krish Naik**: his *end-to-end ML project with deployment* videos (the same Flask → Docker → cloud flow as your course).
7. **DataTalksClub: "MLOps Zoomcamp"** (free on YouTube and GitHub). §7.7.
:::
