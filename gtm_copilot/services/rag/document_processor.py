"""
Document Processor Service for GTM Copilot

Processes documents for RAG functionality.
"""

import asyncio
from typing import Any, Dict, List, Optional
import re

from ...utils.config import get_config
from ...utils.logging import get_logger


class DocumentProcessor:
    """Document processor for RAG functionality"""
    
    def __init__(self):
        """Initialize document processor"""
        self.logger = get_logger("document_processor")
        self.config = get_config()
    
    async def process(self, document: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process a document for RAG
        
        Args:
            document: Document to process
            
        Returns:
            Processed document
        """
        try:
            self.logger.info(f"Processing document: {document.get('title', 'Untitled')}")
            
            # Extract and clean content
            content = document.get("content", "")
            cleaned_content = self._clean_content(content)
            
            # Extract metadata
            metadata = self._extract_metadata(document)
            
            # Create processed document
            processed_doc = {
                "title": document.get("title", "Untitled"),
                "content": cleaned_content,
                "metadata": metadata,
                "processed_at": asyncio.get_event_loop().time()
            }
            
            self.logger.info(f"Document processed successfully. Content length: {len(cleaned_content)}")
            return processed_doc
            
        except Exception as e:
            self.logger.error(f"Failed to process document: {str(e)}")
            return document
    
    def _clean_content(self, content: str) -> str:
        """Clean and normalize content"""
        if not content:
            return ""
        
        # Remove extra whitespace
        content = re.sub(r'\s+', ' ', content)
        
        # Remove special characters but keep basic punctuation
        content = re.sub(r'[^\w\s\.\,\!\?\;\:\-\(\)]', '', content)
        
        # Normalize quotes
        content = content.replace('"', '"').replace('"', '"')
        content = content.replace(''', "'").replace(''', "'")
        
        # Strip leading/trailing whitespace
        content = content.strip()
        
        return content
    
    def _extract_metadata(self, document: Dict[str, Any]) -> Dict[str, Any]:
        """Extract metadata from document"""
        metadata = {}
        
        # Copy existing metadata
        if "metadata" in document:
            metadata.update(document["metadata"])
        
        # Extract additional metadata
        content = document.get("content", "")
        
        # Extract industry mentions
        industries = self._extract_industries(content)
        if industries:
            metadata["industries"] = industries
        
        # Extract company mentions
        companies = self._extract_companies(content)
        if companies:
            metadata["companies"] = companies
        
        # Extract technology mentions
        technologies = self._extract_technologies(content)
        if technologies:
            metadata["technologies"] = technologies
        
        # Extract document type
        doc_type = self._classify_document_type(content)
        metadata["document_type"] = doc_type
        
        return metadata
    
    def _extract_industries(self, content: str) -> List[str]:
        """Extract industry mentions from content"""
        industries = [
            "SaaS", "Fintech", "Healthcare", "E-commerce", "Education",
            "Manufacturing", "Retail", "Real Estate", "Transportation",
            "Energy", "Media", "Entertainment", "Telecommunications"
        ]
        
        found_industries = []
        content_lower = content.lower()
        
        for industry in industries:
            if industry.lower() in content_lower:
                found_industries.append(industry)
        
        return found_industries
    
    def _extract_companies(self, content: str) -> List[str]:
        """Extract company mentions from content"""
        # Simple pattern matching for company names
        # In production, use NER or more sophisticated extraction
        company_patterns = [
            r'\b[A-Z][a-z]+(?:[A-Z][a-z]+)*\s+(?:Inc|Corp|LLC|Ltd|Company|Technologies|Solutions)\b',
            r'\b[A-Z][a-z]+(?:[A-Z][a-z]+)*\s+(?:AI|Tech|Soft|Systems|Platform)\b'
        ]
        
        companies = []
        for pattern in company_patterns:
            matches = re.findall(pattern, content)
            companies.extend(matches)
        
        return list(set(companies))
    
    def _extract_technologies(self, content: str) -> List[str]:
        """Extract technology mentions from content"""
        technologies = [
            "Python", "JavaScript", "React", "Node.js", "AWS", "Azure", "GCP",
            "Docker", "Kubernetes", "PostgreSQL", "MongoDB", "Redis", "Elasticsearch",
            "TensorFlow", "PyTorch", "Machine Learning", "AI", "API", "REST",
            "GraphQL", "Microservices", "Serverless", "Blockchain", "IoT"
        ]
        
        found_technologies = []
        content_lower = content.lower()
        
        for tech in technologies:
            if tech.lower() in content_lower:
                found_technologies.append(tech)
        
        return found_technologies
    
    def _classify_document_type(self, content: str) -> str:
        """Classify document type based on content"""
        content_lower = content.lower()
        
        if any(word in content_lower for word in ["funding", "raise", "investment", "series"]):
            return "funding_announcement"
        elif any(word in content_lower for word in ["launch", "release", "new product", "feature"]):
            return "product_launch"
        elif any(word in content_lower for word in ["hiring", "job", "position", "recruiting"]):
            return "hiring_announcement"
        elif any(word in content_lower for word in ["acquisition", "merger", "buyout"]):
            return "acquisition_news"
        elif any(word in content_lower for word in ["partnership", "collaboration", "integration"]):
            return "partnership_announcement"
        else:
            return "general_announcement"

