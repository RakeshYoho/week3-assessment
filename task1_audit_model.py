# Task 1 - Check the ticket data, clean it, and test a small ML model
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split, cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score, f1_score, confusion_matrix
from sklearn.cluster import KMeans

# Step 1: read the raw file (tickets_raw.csv has duplicates, blanks and mixed casing)
raw = pd.read_csv("tickets_raw.csv")
print("Rows before:", len(raw))
print("% missing:\n", (raw.isna().mean() * 100).round(1))
print("Category counts (before):\n", raw.category.value_counts(dropna=False))

# Step 2: clean it - drop blanks, make everything lowercase, remove duplicates
clean = raw.dropna().copy()
clean["text"] = clean.text.str.lower().str.strip()
clean["category"] = clean.category.str.strip().str.capitalize()
clean = clean.drop_duplicates().reset_index(drop=True)
clean.to_csv("tickets_clean.csv", index=False)
print("\nRows:", len(raw), "->", len(clean))
print("Category counts (after):\n", clean.category.value_counts())

# Step 3: 80/20 split
X_train, X_test, y_train, y_test = train_test_split(
    clean.text, clean.category, test_size=0.2, random_state=42, stratify=clean.category)
labels = sorted(clean.category.unique())

# Baseline: always guess the most common category
baseline = [y_train.mode()[0]] * len(y_test)

# Model: TF-IDF + Logistic Regression
tfidf = TfidfVectorizer(stop_words="english")
model = LogisticRegression(max_iter=1000)
model.fit(tfidf.fit_transform(X_train), y_train)
pred = model.predict(tfidf.transform(X_test))

for name, p in [("Baseline", baseline), ("Model", pred)]:
    print(f"\n{name}: accuracy {accuracy_score(y_test, p):.2f}, macro F1 {f1_score(y_test, p, average='macro'):.2f}")
    print(labels)
    print(confusion_matrix(y_test, p, labels=labels))

# The test set is tiny, so I use cross-validation to find wrong predictions
cv_pred = cross_val_predict(make_pipeline(TfidfVectorizer(stop_words="english"),
                            LogisticRegression(max_iter=1000)), clean.text, clean.category, cv=5)
wrong = pd.DataFrame({"text": clean.text, "real": clean.category, "predicted": cv_pred})
print("\n3 wrong predictions:")
print(wrong[wrong.real != wrong.predicted].head(3).to_string(index=False))

# Step 4: KMeans without using labels
vectors = TfidfVectorizer(stop_words="english").fit_transform(clean.text)
clusters = KMeans(n_clusters=3, n_init=10, random_state=42).fit_predict(vectors)
print("\nClusters vs real categories:")
print(pd.crosstab(clusters, clean.category))
