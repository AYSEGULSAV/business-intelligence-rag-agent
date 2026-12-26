from pathlib import Path
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
import chromadb

BASE_DIR = Path(__file__).parent
DOC_DIR = BASE_DIR / "sample_docs"
CHROMA_DIR = BASE_DIR / "data" / "chroma"
COLLECTION_NAME = "company_knowledge"

class KnowledgeBase:
    def __init__(self):
        self.embedder = SentenceTransformer("all-MiniLM-L6-v2")
        self.client = chromadb.PersistentClient(path=str(CHROMA_DIR))
        self.collection = self.client.get_or_create_collection(COLLECTION_NAME)
        if self.collection.count() == 0:
            self.ingest_documents()

    def read_file(self, path):
        if path.suffix.lower() == ".pdf":
            reader = PdfReader(str(path))
            return "\n".join(page.extract_text() or "" for page in reader.pages)
        return path.read_text(encoding="utf-8")

    def chunks(self, text, size=850, overlap=120):
        text = " ".join(text.split())
        result, start = [], 0
        while start < len(text):
            end = min(start + size, len(text))
            result.append(text[start:end])
            if end == len(text):
                break
            start = end - overlap
        return result

    def ingest_documents(self):
        ids, docs, metas = [], [], []
        for path in DOC_DIR.glob("*"):
            if path.suffix.lower() not in [".txt", ".pdf"]:
                continue
            content = self.read_file(path)
            for i, chunk in enumerate(self.chunks(content)):
                ids.append(f"{path.stem}-{i}")
                docs.append(chunk)
                metas.append({"source": path.name, "chunk": i})
        if docs:
            embeddings = self.embedder.encode(docs).tolist()
            self.collection.add(ids=ids, documents=docs, metadatas=metas, embeddings=embeddings)

    def search(self, question, k=4):
        query_embedding = self.embedder.encode([question]).tolist()
        result = self.collection.query(query_embeddings=query_embedding, n_results=min(k, max(1, self.collection.count())))
        matches = []
        for doc, meta, distance in zip(result["documents"][0], result["metadatas"][0], result["distances"][0]):
            matches.append({"source": meta["source"], "text": doc, "distance": round(float(distance), 4)})
        return matches

_kb = None
def search_knowledge_base(question):
    global _kb
    if _kb is None:
        _kb = KnowledgeBase()
    return {"matches": _kb.search(question)}
