"""
Vector Store Service for GTM Copilot

Provides vector storage and similarity search for RAG functionality.
"""

import asyncio
import numpy as np
from typing import Any, Dict, List, Optional
import json
import os

from ...utils.config import get_config
from ...utils.logging import get_logger


class VectorStore:
    """Simple vector store for RAG functionality"""
    
    def __init__(self):
        """Initialize vector store"""
        self.logger = get_logger("vector_store")
        self.config = get_config()
        
        # Simple in-memory storage (in production, use ChromaDB, Pinecone, etc.)
        self.documents = []
        self.embeddings = []
        self.metadata = []
        
        # Load existing data if available
        self._load_data()
    
    async def add_document(self, document: Dict[str, Any], embedding: List[float], 
                          knowledge_base: str = "general") -> bool:
        """
        Add a document to the vector store
        
        Args:
            document: Document to add
            embedding: Document embedding
            knowledge_base: Knowledge base name
            
        Returns:
            Success status
        """
        try:
            # Add document
            self.documents.append(document)
            self.embeddings.append(embedding)
            self.metadata.append({
                "knowledge_base": knowledge_base,
                "added_at": asyncio.get_event_loop().time()
            })
            
            # Save data
            self._save_data()
            
            self.logger.info(f"Added document to vector store: {document.get('title', 'Untitled')}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to add document: {str(e)}")
            return False
    
    async def search(self, query_embedding: List[float], top_k: int = 5, 
                    threshold: float = 0.7, filters: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Search for similar documents
        
        Args:
            query_embedding: Query embedding
            top_k: Number of results to return
            threshold: Similarity threshold
            filters: Additional filters
            
        Returns:
            Search results
        """
        try:
            if not self.embeddings:
                return {"documents": [], "scores": [], "metadata": {}}
            
            # Calculate similarities
            similarities = []
            for embedding in self.embeddings:
                similarity = self._cosine_similarity(query_embedding, embedding)
                similarities.append(similarity)
            
            # Get top results
            top_indices = np.argsort(similarities)[::-1][:top_k]
            
            results = {
                "documents": [],
                "scores": [],
                "metadata": {}
            }
            
            for idx in top_indices:
                if similarities[idx] >= threshold:
                    results["documents"].append(self.documents[idx])
                    results["scores"].append(similarities[idx])
            
            self.logger.info(f"Vector search completed: {len(results['documents'])} results")
            return results
            
        except Exception as e:
            self.logger.error(f"Vector search failed: {str(e)}")
            return {"documents": [], "scores": [], "metadata": {}}
    
    def _cosine_similarity(self, vec1: List[float], vec2: List[float]) -> float:
        """Calculate cosine similarity between two vectors"""
        try:
            vec1 = np.array(vec1)
            vec2 = np.array(vec2)
            
            dot_product = np.dot(vec1, vec2)
            norm1 = np.linalg.norm(vec1)
            norm2 = np.linalg.norm(vec2)
            
            if norm1 == 0 or norm2 == 0:
                return 0.0
            
            return dot_product / (norm1 * norm2)
            
        except Exception:
            return 0.0
    
    def _save_data(self):
        """Save data to disk"""
        try:
            data = {
                "documents": self.documents,
                "embeddings": self.embeddings,
                "metadata": self.metadata
            }
            
            # Create directory if it doesn't exist
            os.makedirs("data/vector_store", exist_ok=True)
            
            with open("data/vector_store/data.json", "w") as f:
                json.dump(data, f, default=str)
                
        except Exception as e:
            self.logger.warning(f"Failed to save vector store data: {str(e)}")
    
    def _load_data(self):
        """Load data from disk"""
        try:
            data_path = "data/vector_store/data.json"
            if os.path.exists(data_path):
                with open(data_path, "r") as f:
                    data = json.load(f)
                
                self.documents = data.get("documents", [])
                self.embeddings = data.get("embeddings", [])
                self.metadata = data.get("metadata", [])
                
                self.logger.info(f"Loaded {len(self.documents)} documents from vector store")
                
        except Exception as e:
            self.logger.warning(f"Failed to load vector store data: {str(e)}")
    
    async def get_statistics(self) -> Dict[str, Any]:
        """Get vector store statistics"""
        return {
            "total_documents": len(self.documents),
            "total_embeddings": len(self.embeddings),
            "knowledge_bases": list(set(meta.get("knowledge_base", "general") for meta in self.metadata))
        }

