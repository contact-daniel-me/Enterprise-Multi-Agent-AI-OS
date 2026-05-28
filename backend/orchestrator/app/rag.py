from dataclasses import dataclass
from typing import Protocol


@dataclass
class RetrievalResult:
    source: str
    content: str
    score: float


class VectorStore(Protocol):
    def search(self, query: str, top_k: int) -> list[RetrievalResult]:
        ...


class ChromaAdapter:
    def search(self, query: str, top_k: int) -> list[RetrievalResult]:
        return [RetrievalResult(source="chroma", content=f"Chroma match for {query}", score=0.81)]


class PineconeAdapter:
    def search(self, query: str, top_k: int) -> list[RetrievalResult]:
        return [RetrievalResult(source="pinecone", content=f"Pinecone match for {query}", score=0.84)]


class FaissAdapter:
    def search(self, query: str, top_k: int) -> list[RetrievalResult]:
        return [RetrievalResult(source="faiss", content=f"Faiss match for {query}", score=0.79)]


def hybrid_retrieve(query: str, top_k: int = 5) -> list[RetrievalResult]:
    stores: list[VectorStore] = [ChromaAdapter(), PineconeAdapter(), FaissAdapter()]
    merged: list[RetrievalResult] = []
    for store in stores:
        merged.extend(store.search(query, top_k))
    merged.sort(key=lambda item: item.score, reverse=True)
    return merged[:top_k]
