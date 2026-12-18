"""Kelas AI: deteksi pesan penipuan dengan TF-IDF + Multinomial Naive Bayes."""
import re
from pathlib import Path

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

DATASET = Path(__file__).with_name("dataset_pesan.csv")


def bersihkan(teks: str) -> str:
    """Praproses: huruf kecil, ganti tautan/nomor/uang dengan penanda, buang tanda baca."""
    t = str(teks).lower()
    t = re.sub(r"\S+\.apk\b", " tokenapk ", t)
    t = re.sub(r"(https?://\S+|www\.\S+|\b[\w-]+\.(example|com|id|net|ly|xyz)\b\S*)", " tokenurl ", t)
    t = re.sub(r"\b(\+62|62|0)8\d{7,11}\b", " tokentelepon ", t)
    t = re.sub(r"rp\.?\s?\d[\d.,]*|\b\d[\d.,]*\s?(ribu|rb|juta|jt)\b", " tokenuang ", t)
    t = re.sub(r"\d+", " tokenangka ", t)
    t = re.sub(r"[^a-z\s]", " ", t)
    return " ".join(t.split())


class DetektorPesan:
    AMBANG_YAKIN = 0.60  # di bawah ini, pengguna diminta memeriksa sendiri

    def __init__(self, path_dataset=DATASET):
        self.data = pd.read_csv(path_dataset)
        self.pipeline = Pipeline([
            ("tfidf", TfidfVectorizer(preprocessor=bersihkan, ngram_range=(1, 2), sublinear_tf=True)),
            ("nb", MultinomialNB(alpha=0.3)),
        ])
        self.pipeline.fit(self.data["teks"], self.data["label"])

    def prediksi(self, teks: str):
        """Mengembalikan (label, {label: probabilitas}, kata_berpengaruh)."""
        proba = self.pipeline.predict_proba([teks])[0]
        kelas = list(self.pipeline.classes_)
        skor = {k: float(p) for k, p in zip(kelas, proba)}
        label = max(skor, key=skor.get)
        return label, skor, self._kata_berpengaruh(teks, kelas.index(label))

    def _kata_berpengaruh(self, teks, i, n=5):
        """Penjelasan: kata yang paling mendorong keputusan ke kelas terpilih."""
        tfidf, nb = self.pipeline["tfidf"], self.pipeline["nb"]
        vektor = tfidf.transform([teks])
        lain = [j for j in range(len(nb.classes_)) if j != i]
        beda = nb.feature_log_prob_[i] - nb.feature_log_prob_[lain].mean(axis=0)
        nama = tfidf.get_feature_names_out()
        kontribusi = [(nama[k], v * beda[k]) for k, v in zip(vektor.indices, vektor.data)]
        kontribusi.sort(key=lambda x: x[1], reverse=True)
        return [kata for kata, nilai in kontribusi[:n] if nilai > 0]

    def evaluasi(self):
        """Validasi silang 5-fold: setiap pesan diuji oleh model yang tidak melihatnya."""
        X, y = self.data["teks"], self.data["label"]
        cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
        y_pred = cross_val_predict(self.pipeline, X, y, cv=cv)
        label = list(self.pipeline.classes_)
        return {
            "akurasi": accuracy_score(y, y_pred),
            "laporan": classification_report(y, y_pred, output_dict=True),
            "matriks": confusion_matrix(y, y_pred, labels=label),
            "label": label,
        }


if __name__ == "__main__":
    d = DetektorPesan()
    h = d.evaluasi()
    print(f"Jumlah data: {len(d.data)}")
    print(f"Akurasi 5-fold: {h['akurasi']:.1%}")
    print(h["label"])
    print(h["matriks"])
    for k in h["label"]:
        r = h["laporan"][k]
        print(f"{k:10s} presisi={r['precision']:.2f} recall={r['recall']:.2f} f1={r['f1-score']:.2f}")
