"""
RAG Service for GTM Copilot

Intelligent context retrieval and knowledge enhancement for GTM operations.
Provides relevant industry data, benchmarks, case studies, and best practices.
"""

import asyncio
import json
from datetime import datetime
from typing import Any, Dict, List, Optional, Union
from pathlib import Path

import numpy as np
from pydantic import BaseModel, Field

from .vector_store import VectorStore
from .document_processor import DocumentProcessor
from .embedding_service import EmbeddingService
from ...utils.config import get_config
from ...utils.logging import get_logger


class RAGQuery(BaseModel):
    """RAG query structure"""
    query: str
    filters: Optional[Dict[str, Any]] = None
    top_k: int = 5
    threshold: float = 0.7
    context_type: Optional[str] = None  # industry, company, product, etc.


class RAGResult(BaseModel):
    """RAG search result"""
    documents: List[Dict[str, Any]]
    scores: List[float]
    metadata: Dict[str, Any]
    query: str
    total_results: int
    search_time: float


class RAGService:
    """
    Main RAG service for GTM Copilot
    
    Provides intelligent context retrieval from:
    - Industry benchmarks and reports
    - Company profiles and case studies
    - Product information and reviews
    - Market research and trends
    - Best practices and playbooks
    """
    
    def __init__(self):
        """Initialize RAG service"""
        self.logger = get_logger("rag_service")
        self.config = get_config()
        
        # Initialize components
        self.embedding_service = EmbeddingService()
        self.vector_store = VectorStore()
        self.document_processor = DocumentProcessor()
        
        # Knowledge bases
        self.knowledge_bases = {
            "industry_benchmarks": "data/benchmarks/",
            "company_profiles": "data/companies/",
            "product_info": "data/products/",
            "market_research": "data/market_research/",
            "best_practices": "data/best_practices/",
            "case_studies": "data/case_studies/"
        }
        
        # Initialize knowledge bases
        self._initialize_knowledge_bases()
    
    async def search(self, query: str, top_k: int = 5, threshold: float = 0.7, 
                    filters: Optional[Dict[str, Any]] = None) -> Optional[Dict[str, Any]]:
        """
        Search for relevant context
        
        Args:
            query: Search query
            top_k: Number of results to return
            threshold: Similarity threshold
            filters: Additional filters
            
        Returns:
            RAG result with documents and metadata
        """
        try:
            start_time = datetime.utcnow()
            
            # Create RAG query
            rag_query = RAGQuery(
                query=query,
                filters=filters,
                top_k=top_k,
                threshold=threshold
            )
            
            # Get query embedding
            query_embedding = await self.embedding_service.get_embedding(query)
            
            # Search vector store
            search_results = await self.vector_store.search(
                query_embedding=query_embedding,
                top_k=top_k,
                threshold=threshold,
                filters=filters
            )
            
            if not search_results or not search_results.get("documents"):
                self.logger.info(f"No relevant context found for query: {query}")
                return None
            
            # Filter by threshold
            filtered_results = []
            for doc, score in zip(search_results["documents"], search_results["scores"]):
                if score >= threshold:
                    filtered_results.append({
                        "document": doc,
                        "score": score
                    })
            
            if not filtered_results:
                self.logger.info(f"No results above threshold {threshold} for query: {query}")
                return None
            
            # Sort by score
            filtered_results.sort(key=lambda x: x["score"], reverse=True)
            
            # Prepare result
            result = RAGResult(
                documents=[item["document"] for item in filtered_results],
                scores=[item["score"] for item in filtered_results],
                metadata={
                    "query": query,
                    "threshold": threshold,
                    "filters": filters,
                    "total_candidates": len(search_results["documents"]),
                    "filtered_count": len(filtered_results)
                },
                query=query,
                total_results=len(filtered_results),
                search_time=(datetime.utcnow() - start_time).total_seconds()
            )
            
            self.logger.info(f"RAG search completed: {len(filtered_results)} results for '{query}'")
            return result.dict()
            
        except Exception as e:
            self.logger.error(f"RAG search failed: {str(e)}")
            return None
    
    async def search_industry_context(self, industry: str, query: str, top_k: int = 3) -> Optional[Dict[str, Any]]:
        """
        Search for industry-specific context
        
        Args:
            industry: Target industry
            query: Search query
            top_k: Number of results
            
        Returns:
            Industry-specific context
        """
        filters = {"industry": industry.lower()}
        return await self.search(query, top_k=top_k, filters=filters)
    
    async def search_company_context(self, company_name: str, query: str, top_k: int = 3) -> Optional[Dict[str, Any]]:
        """
        Search for company-specific context
        
        Args:
            company_name: Target company
            query: Search query
            top_k: Number of results
            
        Returns:
            Company-specific context
        """
        filters = {"company": company_name.lower()}
        return await self.search(query, top_k=top_k, filters=filters)
    
    async def search_product_context(self, product_name: str, query: str, top_k: int = 3) -> Optional[Dict[str, Any]]:
        """
        Search for product-specific context
        
        Args:
            product_name: Target product
            query: Search query
            top_k: Number of results
            
        Returns:
            Product-specific context
        """
        filters = {"product": product_name.lower()}
        return await self.search(query, top_k=top_k, filters=filters)
    
    async def get_benchmark_data(self, industry: str, metric: str) -> Optional[Dict[str, Any]]:
        """
        Get industry benchmark data
        
        Args:
            industry: Target industry
            metric: Specific metric (e.g., 'cac', 'ltv', 'conversion_rate')
            
        Returns:
            Benchmark data
        """
        query = f"{industry} {metric} benchmark data"
        return await self.search_industry_context(industry, query, top_k=1)
    
    async def get_best_practices(self, topic: str, industry: Optional[str] = None) -> Optional[Dict[str, Any]]:
        """
        Get best practices for a specific topic
        
        Args:
            topic: Topic (e.g., 'lead generation', 'pricing strategy')
            industry: Optional industry filter
            
        Returns:
            Best practices
        """
        query = f"best practices {topic}"
        if industry:
            return await self.search_industry_context(industry, query, top_k=3)
        else:
            return await self.search(query, top_k=3)
    
    async def get_case_study(self, company: str, topic: str) -> Optional[Dict[str, Any]]:
        """
        Get case study for a company and topic
        
        Args:
            company: Company name
            topic: Topic (e.g., 'growth', 'pricing', 'acquisition')
            
        Returns:
            Case study data
        """
        query = f"{company} {topic} case study"
        return await self.search_company_context(company, query, top_k=2)
    
    async def get_market_trends(self, industry: str, timeframe: str = "recent") -> Optional[Dict[str, Any]]:
        """
        Get market trends for an industry
        
        Args:
            industry: Target industry
            timeframe: Timeframe (e.g., 'recent', '2024', 'q1')
            
        Returns:
            Market trends data
        """
        query = f"{industry} market trends {timeframe}"
        return await self.search_industry_context(industry, query, top_k=3)
    
    async def add_document(self, document: Dict[str, Any], knowledge_base: str = "general") -> bool:
        """
        Add a document to the knowledge base
        
        Args:
            document: Document to add
            knowledge_base: Target knowledge base
            
        Returns:
            Success status
        """
        try:
            # Process document
            processed_doc = await self.document_processor.process(document)
            
            # Get embedding
            embedding = await self.embedding_service.get_embedding(processed_doc["content"])
            
            # Add to vector store
            success = await self.vector_store.add_document(
                document=processed_doc,
                embedding=embedding,
                knowledge_base=knowledge_base
            )
            
            if success:
                self.logger.info(f"Document added to {knowledge_base}: {processed_doc.get('title', 'Untitled')}")
            
            return success
            
        except Exception as e:
            self.logger.error(f"Failed to add document: {str(e)}")
            return False
    
    async def update_knowledge_base(self, knowledge_base: str) -> bool:
        """
        Update a knowledge base with new documents
        
        Args:
            knowledge_base: Knowledge base to update
            
        Returns:
            Success status
        """
        try:
            base_path = Path(self.knowledge_bases.get(knowledge_base, ""))
            if not base_path.exists():
                self.logger.warning(f"Knowledge base path not found: {base_path}")
                return False
            
            # Process all documents in the knowledge base
            documents = []
            for file_path in base_path.rglob("*.json"):
                with open(file_path, 'r') as f:
                    doc = json.load(f)
                    documents.append(doc)
            
            # Add documents to vector store
            for doc in documents:
                await self.add_document(doc, knowledge_base)
            
            self.logger.info(f"Updated knowledge base {knowledge_base}: {len(documents)} documents")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to update knowledge base {knowledge_base}: {str(e)}")
            return False
    
    def _initialize_knowledge_bases(self):
        """Initialize knowledge bases with sample data"""
        # This would typically load from actual data sources
        # For now, we'll create some sample data
        
        sample_data = {
            "industry_benchmarks": [
                {
                    "title": "SaaS Industry Benchmarks 2024",
                    "content": "Average CAC for SaaS companies: $395. Average LTV: $3,000. Conversion rate: 2.5%",
                    "metadata": {"industry": "saas", "year": 2024, "type": "benchmark"}
                },
                {
                    "title": "Fintech Conversion Benchmarks",
                    "content": "Fintech companies see 1.8% conversion rates on average. CAC ranges from $200-800",
                    "metadata": {"industry": "fintech", "year": 2024, "type": "benchmark"}
                }
            ],
            "best_practices": [
                {
                    "title": "B2B Lead Generation Best Practices",
                    "content": "Focus on ICP alignment, use multi-channel approach, implement lead scoring",
                    "metadata": {"topic": "lead_generation", "type": "best_practice"}
                },
                {
                    "title": "SaaS Pricing Strategy",
                    "content": "Start with value-based pricing, offer freemium tier, use tiered pricing model",
                    "metadata": {"topic": "pricing", "type": "best_practice"}
                }
            ],
            "case_studies": [
                {
                    "title": "Slack Growth Case Study",
                    "content": "Slack achieved viral growth through freemium model and team collaboration features",
                    "metadata": {"company": "slack", "topic": "growth", "type": "case_study"}
                }
            ]
        }
        
        # Add sample data to vector store (in a real implementation, this would be done during setup)
        self.logger.info("RAG service initialized with sample knowledge bases")
    
    async def get_statistics(self) -> Dict[str, Any]:
        """Get RAG service statistics"""
        stats = await self.vector_store.get_statistics()
        return {
            "total_documents": stats.get("total_documents", 0),
            "knowledge_bases": list(self.knowledge_bases.keys()),
            "embedding_service": "active",
            "vector_store": "active"
        }
