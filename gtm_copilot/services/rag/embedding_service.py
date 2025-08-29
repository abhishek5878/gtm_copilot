"""
Embedding Service for GTM Copilot

Generates text embeddings for RAG functionality.
"""

import asyncio
import numpy as np
from typing import Any, Dict, List, Optional

from ...utils.config import get_config
from ...utils.logging import get_logger


class EmbeddingService:
    """Embedding service for generating text embeddings"""
    
    def __init__(self):
        """Initialize embedding service"""
        self.logger = get_logger("embedding_service")
        self.config = get_config()
        
        # Simple mock embeddings (in production, use OpenAI, sentence-transformers, etc.)
        self.embedding_dim = 1536  # OpenAI ada-002 dimension
    
    async def get_embedding(self, text: str) -> List[float]:
        """
        Get embedding for text
        
        Args:
            text: Text to embed
            
        Returns:
            Text embedding
        """
        try:
            self.logger.debug(f"Generating embedding for text: {text[:100]}...")
            
            # For demo purposes, generate mock embeddings
            # In a real implementation, this would call OpenAI API or use sentence-transformers
            embedding = self._generate_mock_embedding(text)
            
            return embedding
            
        except Exception as e:
            self.logger.error(f"Failed to generate embedding: {str(e)}")
            # Return zero embedding as fallback
            return [0.0] * self.embedding_dim
    
    def _generate_mock_embedding(self, text: str) -> List[float]:
        """Generate mock embedding for demonstration"""
        
        # Simple hash-based embedding for demo
        # In production, use proper embedding models
        import hashlib
        
        # Create a hash of the text
        text_hash = hashlib.md5(text.encode()).hexdigest()
        
        # Convert hash to embedding
        embedding = []
        for i in range(0, len(text_hash), 2):
            if len(embedding) >= self.embedding_dim:
                break
            hex_val = text_hash[i:i+2]
            embedding.append((int(hex_val, 16) - 128) / 128.0)  # Normalize to [-1, 1]
        
        # Pad or truncate to required dimension
        while len(embedding) < self.embedding_dim:
            embedding.append(0.0)
        
        embedding = embedding[:self.embedding_dim]
        
        # Normalize
        norm = np.linalg.norm(embedding)
        if norm > 0:
            embedding = [x / norm for x in embedding]
        
        return embedding
    
    async def get_embeddings_batch(self, texts: List[str]) -> List[List[float]]:
        """
        Get embeddings for multiple texts
        
        Args:
            texts: List of texts to embed
            
        Returns:
            List of embeddings
        """
        try:
            self.logger.info(f"Generating embeddings for {len(texts)} texts")
            
            embeddings = []
            for text in texts:
                embedding = await self.get_embedding(text)
                embeddings.append(embedding)
            
            return embeddings
            
        except Exception as e:
            self.logger.error(f"Failed to generate batch embeddings: {str(e)}")
            return [[0.0] * self.embedding_dim] * len(texts)
    
    async def similarity(self, embedding1: List[float], embedding2: List[float]) -> float:
        """
        Calculate similarity between two embeddings
        
        Args:
            embedding1: First embedding
            embedding2: Second embedding
            
        Returns:
            Similarity score (0-1)
        """
        try:
            # Calculate cosine similarity
            vec1 = np.array(embedding1)
            vec2 = np.array(embedding2)
            
            dot_product = np.dot(vec1, vec2)
            norm1 = np.linalg.norm(vec1)
            norm2 = np.linalg.norm(vec2)
            
            if norm1 == 0 or norm2 == 0:
                return 0.0
            
            similarity = dot_product / (norm1 * norm2)
            return max(0.0, min(1.0, similarity))  # Clamp to [0, 1]
            
        except Exception as e:
            self.logger.error(f"Failed to calculate similarity: {str(e)}")
            return 0.0

