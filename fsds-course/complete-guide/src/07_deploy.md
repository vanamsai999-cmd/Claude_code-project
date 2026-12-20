# Part 7: From notebook to product: saving, APIs, apps, Docker, Git

The course goes from model to pickle, then to a Flask or FastAPI endpoint, then a Streamlit UI, then a Docker image, then the cloud, using the California housing model.

## 7.1 Saving the model *and* its preprocessing

```python
import joblib
from sklearn.pipeline import Pipeline
pipe = Pipeline([("scaler", StandardScaler()), ("model", LinearRegression())]).fit(X_train, y_train)
joblib.dump(pipe, "california.joblib")      # saves scaler + model together
pipe = joblib.load("california.joblib")
pipe.predict(new_df[X_train.columns])       # same column order as in training
```

> If you pickle only the model and forget the scaler, the API receives raw inputs and returns nonsense. (The course's real-time example predicted −1113 for that reason.) Saving the **whole pipeline** avoids this.

## 7.2 Flask (from the course's `Flask/ex1–5.py`)

```python
from flask import Flask, request, jsonify, render_template
import joblib, pandas as pd
app = Flask(__name__)
pipe = joblib.load("california.joblib")

@app.route("/")
def home():
    return render_template("index.html")            # a form in templates/index.html

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()                       # {"MedInc": 8.3, "HouseAge": 41, ...}
    X = pd.DataFrame([data])
    return jsonify({"prediction": float(pipe.predict(X)[0])})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
```

Test it with Postman, or with `curl -X POST localhost:5000/predict -H "Content-Type: application/json" -d '{...}'`.

## 7.3 FastAPI (the course's Docker app uses this)

FastAPI is faster than Flask, validates the request body automatically with **Pydantic**, and generates interactive docs at `/docs`.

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

# Run with: uvicorn california_app:app --reload --port 8000   -> open http://localhost:8000/docs
```

## 7.4 Streamlit (a UI with no HTML)

```python
import streamlit as st, joblib, pandas as pd
pipe = joblib.load("california.joblib")
st.title("California House Price Predictor")
inc = st.slider("Median income (×$10k)", 0.5, 15.0, 3.5)
age = st.number_input("House age", 1, 52, 20)
# ... the other inputs ...
if st.button("Predict"):
    X = pd.DataFrame([{"MedInc": inc, "HouseAge": age, ...}])
    st.metric("Predicted value", f"${pipe.predict(X)[0]*100_000:,.0f}")
uploaded = st.file_uploader("Or upload a CSV")      # batch predictions
# Run with: streamlit run streamlit_app.py
```

## 7.5 Docker (the course's `DOCKER Setup`)

A **container** packages the code, Python and its libraries so the app runs identically everywhere. An **image** is the recipe; a **container** is a running instance of it.

```dockerfile
FROM python:3.11-slim            # base image
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt   # copy requirements first -> layer caching
COPY . .
EXPOSE 8000
CMD ["uvicorn", "california_app:app", "--host", "0.0.0.0", "--port", "8000"]
```

```bash
docker build -t california-api .
docker run -p 8000:8000 california-api          # host port : container port
docker ps; docker logs <id>; docker stop <id>
docker tag california-api <user>/california-api:1.0 && docker push <user>/california-api:1.0
```

From there, deploy to Azure App Service or Container Apps, AWS ECS or App Runner, or Google Cloud Run. The course's RAG project uses an Azure pipeline.

## 7.6 Git and GitHub (from the course's `Git actions.txt`)

```bash
git clone <repo-url>              # copy a repository
git branch -a                     # list local + remote branches
git checkout -b dev               # create and switch to the dev branch
git add . && git commit -m "Add EDA notebook"
git push -u origin dev            # publish the branch
git pull origin main              # fetch + merge the latest main
git merge dev                     # (on main) bring dev's work in
git log --oneline; git status; git diff
```

Typical workflow: work on a feature branch, push it, open a pull request, have it reviewed, merge into main. Use **`.gitignore`** for data files, `.env` secrets and `__pycache__`. **Never commit API keys**: put them in `.env` and load them with `python-dotenv`, as the Gen AI notebooks do.

## 7.7 MLOps in one paragraph

Production ML is more than a model. It also needs:

- **Experiment tracking** (MLflow: parameters, metrics, artifacts).
- **Reproducibility** (pinned `requirements.txt`, random seeds, data versioning with DVC).
- **CI/CD** (GitHub Actions running tests and building the image).
- **Monitoring** (data drift, prediction drift, latency).
- **Retraining** when performance decays.



# Part 8: Deep learning

## 8.1 The artificial neuron and the ANN

A neuron computes a weighted sum plus a bias, then applies an **activation**: $a = g(z)$, where $z = w^Tx + b$. Without a non-linear $g$, any stack of layers collapses to a single linear model.

A network has an **input layer** (the features; no parameters), one or more **hidden layers**, and an **output layer** (1 sigmoid neuron for binary classification, $K$ softmax neurons for multiclass, 1 linear neuron for regression).

### Counting parameters (the class's 3–2–1 network)

A dense layer has $(\text{inputs} \times \text{neurons}) + \text{neurons}$ parameters (weights + biases).

- Hidden layer: $3 \times 2 + 2 = 8$.
- Output layer: $2 \times 1 + 1 = 3$.
- **Total: 11**.

*A larger example:* Fashion-MNIST with input 784, then Dense(128), Dense(64), Dense(10):

- $784 \times 128 + 128 = 100{,}480$
- $128 \times 64 + 64 = 8{,}256$
- $64 \times 10 + 10 = 650$
- **Total: 109,386**.

### Forward propagation and backpropagation (a fully worked example)

The network is 2–2–1 with sigmoid activations everywhere. The input is $x = (1, 2)$ and the target is $y = 1$. The weights are

$$W_1 = \begin{pmatrix} 0.1 & 0.3 \\ 0.2 & 0.4 \end{pmatrix}, \qquad W_2 = (0.5, 0.6),$$

with all biases 0 and learning rate $\eta = 0.5$.

**Forward pass.**

1. Hidden pre-activations:
   - $z_{1} = 1(0.1) + 2(0.2) = 0.5$
   - $z_{2} = 1(0.3) + 2(0.4) = 1.1$
2. Hidden activations: $h = \sigma(z) = (0.6225,\ 0.7503)$.
3. Output: $z_o = 0.5(0.6225) + 0.6(0.7503) = 0.7614$, so $\hat y = \sigma(0.7614) = 0.6817$.
4. Loss (BCE): $L = -\ln 0.6817 = 0.383$.

**Backward pass (the chain rule).**

1. For sigmoid with BCE, $\dfrac{\partial L}{\partial z_o} = \hat y - y = -0.3183$. (The sigmoid derivative cancels neatly.)
2. Output weights: $\dfrac{\partial L}{\partial W_2} = (\hat y - y)\,h = (-0.1982,\ -0.2388)$.
3. Back into the hidden layer:
$$\frac{\partial L}{\partial z_h} = (\hat y - y)\,W_2 \odot h(1-h) = -0.3183 \times (0.5, 0.6) \odot (0.2350, 0.1874) = (-0.0374,\ -0.0358).$$
4. Hidden weights: $\dfrac{\partial L}{\partial W_1} = x\,(\partial L/\partial z_h)^T = \begin{pmatrix} -0.0374 & -0.0358 \\ -0.0748 & -0.0716 \end{pmatrix}$.

**Update** ($w \leftarrow w - \eta\,\nabla$):

- $W_2 = (0.5 + 0.0991,\ 0.6 + 0.1194) = (0.599,\ 0.719)$.
- $W_1 = \begin{pmatrix} 0.119 & 0.318 \\ 0.237 & 0.436 \end{pmatrix}$.

Every weight moved in the direction that pushes $\hat y$ towards 1. One forward plus one backward pass over the whole dataset is an **epoch**.

## 8.2 Activation functions and the vanishing-gradient problem

| Activation | Formula | Range | Derivative | Use |
|---|---|---|---|---|
| Sigmoid | $\frac{1}{1+e^{-z}}$ | (0, 1) | $\sigma(1-\sigma) \le 0.25$ | binary output |
| Tanh | $\frac{e^z - e^{-z}}{e^z + e^{-z}}$ | (−1, 1) | $1 - \tanh^2 \le 1$ | RNNs, zero-centred |
| **ReLU** | $\max(0, z)$ | [0, ∞) | 0 or 1 | **default for hidden layers** |
| Leaky ReLU | $\max(0.01z, z)$ | ℝ | 0.01 or 1 | fixes "dead ReLU" |
| Softmax | $\frac{e^{z_k}}{\sum_j e^{z_j}}$ | probabilities summing to 1 | – | multiclass output |

**Vanishing gradients.** Backprop multiplies one derivative per layer. With sigmoid, each factor is at most 0.25, so after 10 layers the gradient is at most $0.25^{10} \approx 10^{-6}$ and the early layers stop learning. **Exploding gradients** are the opposite: factors above 1 blow up. Fixes:

- ReLU-family activations.
- Good weight initialisation: **He** for ReLU ($\text{Var} = 2/n_{in}$), **Xavier/Glorot** for tanh/sigmoid.
- Batch normalisation.
- Residual (skip) connections.
- Gradient clipping (for exploding gradients).
- LSTM/GRU for sequences.

## 8.3 Gradient descent variants and optimisers

| Variant | Gradient computed on | Pros / cons |
|---|---|---|
| Batch GD | all $n$ rows | stable but slow; heavy on memory |
| Stochastic GD | 1 row | fast, noisy (the noise can escape local minima) |
| **Mini-batch GD** | a batch of 32–256 rows | the standard compromise; uses the GPU well |

*Example:* with 60,000 images and batch size 32, there are $\lceil 60000/32\rceil = 1875$ weight updates (iterations) per epoch.

**Optimisers** (which find good minima faster):

- **Momentum:** $v \leftarrow \beta v + \nabla$, then $w \leftarrow w - \eta v$ (with $\beta \approx 0.9$). It accelerates along consistent directions and damps zig-zags.
- **AdaGrad:** a per-parameter learning rate $\eta/\sqrt{\sum g^2}$. Good for sparse features, but the learning rate decays to zero.
- **RMSProp:** like AdaGrad, but uses an *exponential moving average* $s \leftarrow \beta s + (1-\beta)g^2$, so the rate doesn't die.
- **Adam** = momentum + RMSProp with bias correction:
$$m \leftarrow \beta_1 m + (1-\beta_1)g, \quad s \leftarrow \beta_2 s + (1-\beta_2)g^2, \quad \hat m = \frac{m}{1-\beta_1^t}, \quad \hat s = \frac{s}{1-\beta_2^t}, \quad w \leftarrow w - \eta\,\frac{\hat m}{\sqrt{\hat s} + \epsilon}.$$
The defaults ($\eta = 0.001$, $\beta_1 = 0.9$, $\beta_2 = 0.999$) work almost everywhere.

*Adam's first step:* with $g = 2$, $m = 0.2$ and $\hat m = 0.2/0.1 = 2$; $s = 0.004$ and $\hat s = 0.004/0.001 = 4$. The step is $\eta \times 2/\sqrt 4 = \eta$. Adam's early steps have size about $\eta$ whatever the gradient's scale.

**Regularisation in deep learning:** dropout (randomly zero a fraction $p$ of neurons during training), L2 weight decay, early stopping (stop when the validation loss rises), data augmentation, and **batch normalisation**: normalise each layer's inputs per mini-batch, $\hat z = \frac{z - \mu_B}{\sqrt{\sigma_B^2 + \epsilon}}$, then rescale with $\gamma\hat z + \beta$. This stabilises and speeds up training.

## 8.4 Softmax and cross-entropy

**Softmax worked example.** The logits for (dog, cat, rabbit) are $z = (2.0, 1.0, 0.1)$.

1. Exponentiate: $e^{2} = 7.389$, $e^{1} = 2.718$, $e^{0.1} = 1.105$. The sum is 11.212.
2. Divide by the sum: $p = (0.659,\ 0.242,\ 0.099)$.

**Categorical cross-entropy.** $L = -\sum_k y_k\ln p_k$. If the image really is a dog, $L = -\ln 0.659 = 0.417$. If the model had said $p_\text{dog} = 0.05$, the loss would be $-\ln 0.05 = 3.0$: confident wrong answers are punished hard.

- Binary problems: **binary cross-entropy** $-[y\ln p + (1-y)\ln(1-p)]$.
- Keras: `categorical_crossentropy` for one-hot labels, `sparse_categorical_crossentropy` for integer labels.

```python
import tensorflow as tf
from tensorflow import keras
(X_tr, y_tr), (X_te, y_te) = keras.datasets.fashion_mnist.load_data()
X_tr, X_te = X_tr / 255.0, X_te / 255.0                     # normalise pixels to [0, 1]
model = keras.Sequential([
    keras.layers.Input(shape=(28, 28)),
    keras.layers.Flatten(),
    keras.layers.Dense(128, activation="relu"),
    keras.layers.Dropout(0.2),
    keras.layers.Dense(64, activation="relu"),
    keras.layers.Dense(10, activation="softmax"),
])
model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
model.summary()                                             # Total params: 109,386
hist = model.fit(X_tr, y_tr, epochs=10, batch_size=32, validation_split=0.1,
                 callbacks=[keras.callbacks.EarlyStopping(patience=3, restore_best_weights=True)])
model.evaluate(X_te, y_te)                                  # about 88% test accuracy
```

## 8.5 Convolutional neural networks (CNN)

**Why CNNs?** A 1000×1000 RGB image has 3 million inputs. A dense layer of 1000 neurons would need about 3 billion weights. Convolutions instead slide a small **filter** (kernel) across the image, **sharing weights**. This extracts local features (edges, then textures, then parts, then objects) with very few parameters.

**Convolution worked example** (a vertical-edge detector). The 5×5 image has bright columns on the left and dark columns on the right:

$$I = \begin{pmatrix}10&10&10&0&0\\10&10&10&0&0\\10&10&10&0&0\\10&10&10&0&0\\10&10&10&0&0\end{pmatrix}, \qquad K = \begin{pmatrix}1&0&-1\\1&0&-1\\1&0&-1\end{pmatrix}.$$

Slide $K$ over $I$ and multiply element-wise, then sum.

- Top-left window: $(10 + 10 + 10) \times 1 + (10 + 10 + 10) \times 0 + (10 + 10 + 10) \times (-1) = 0$.
- The window shifted right by one: left column 10s, middle column 10s, right column 0s, giving $30 + 0 - 0 = 30$.

The output is
$$\begin{pmatrix}0&30&30\\0&30&30\\0&30&30\end{pmatrix}.$$
The large values mark exactly where the bright-to-dark edge is.

**Output size:**
$$O = \left\lfloor\frac{N - F + 2P}{S}\right\rfloor + 1.$$
Here $N = 5$, $F = 3$, $P = 0$, $S = 1$, so $O = 3$. With "same" padding $P = 1$: $O = 5$. A 32×32 input with a 5×5 filter and stride 1 gives $O = 28$.

**Pooling** downsamples: 2×2 max-pooling with stride 2 halves each side and keeps the strongest activation. It has no parameters.

**Conv parameters:** $(F \times F \times C_{in} + 1) \times C_{out}$. For example, 32 filters of 3×3 on an RGB input: $(3 \times 3 \times 3 + 1) \times 32 = 896$.

A typical architecture is `[Conv → ReLU → (BatchNorm) → Pool] × n → Flatten → Dense → Softmax`.

```python
model = keras.Sequential([
    keras.layers.Input(shape=(32, 32, 3)),                       # CIFAR-10
    keras.layers.Conv2D(32, (3, 3), activation="relu", padding="same"),   # 896 params
    keras.layers.MaxPooling2D((2, 2)),
    keras.layers.Conv2D(64, (3, 3), activation="relu", padding="same"),
    keras.layers.MaxPooling2D((2, 2)),
    keras.layers.Flatten(),
    keras.layers.Dense(128, activation="relu"), keras.layers.Dropout(0.5),
    keras.layers.Dense(10, activation="softmax"),
])
```

**Transfer learning.** Reuse a network pretrained on ImageNet (VGG16, ResNet50, MobileNet, EfficientNet). Freeze its convolutional base, add a new head, and train only the head. Then optionally unfreeze the top layers and fine-tune with a small learning rate. This works well with small datasets.

```python
base = keras.applications.MobileNetV2(input_shape=(224, 224, 3), include_top=False, weights="imagenet")
base.trainable = False
model = keras.Sequential([base, keras.layers.GlobalAveragePooling2D(), keras.layers.Dense(5, activation="softmax")])
```

**Computer vision in the course:** OpenCV (reading/writing images, colour conversion, resize, blur, edges, contours, video frames), Haar-cascade face and eye detection, **YOLO** (single-pass object detection: it predicts boxes and classes on a grid, filtered by IoU and non-max suppression), and number-plate extraction with a vision LLM (Groq).

## 8.6 Recurrent networks: RNN and LSTM

**RNN.** For sequences (text, time series), a hidden state carries memory:
$$h_t = \tanh(W_x x_t + W_h h_{t-1} + b), \qquad \hat y_t = g(W_y h_t).$$
The *same* weights are used at every time step. Training is backpropagation through time, and it multiplies by $W_h$ repeatedly, which causes **vanishing or exploding gradients**. Plain RNNs therefore have only short-term memory.

**LSTM.** An LSTM adds a **cell state** $c_t$ (a "conveyor belt") controlled by three sigmoid **gates**:

- **Forget gate:** $f_t = \sigma(W_f[h_{t-1}, x_t] + b_f)$ decides what to erase from $c_{t-1}$.
- **Input gate:** $i_t = \sigma(\cdots)$, with candidate $\tilde c_t = \tanh(\cdots)$, decides what to write.
- **Cell update:** $c_t = f_t \odot c_{t-1} + i_t \odot \tilde c_t$. *Additive*, so gradients flow across long spans.
- **Output gate:** $o_t = \sigma(\cdots)$ and $h_t = o_t \odot \tanh(c_t)$.

**Parameter count:** $4 \times [\,\text{units} \times (\text{units} + \text{input}) + \text{units}\,]$. For 64 units with 10 input features: $4 \times (64 \times 74 + 64) = 19{,}200$. A simple RNN of the same size has 4,800, one quarter as many. **GRU** merges the gates into two (update and reset), so it is lighter.

```python
model = keras.Sequential([
    keras.layers.Input(shape=(timesteps, n_features)),
    keras.layers.LSTM(64, return_sequences=False),      # 19,200 params when n_features = 10
    keras.layers.Dense(1),                              # next-value forecast
])
```


