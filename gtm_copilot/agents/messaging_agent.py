"""
Messaging Agent for GTM Copilot

Generates personalized messaging and positioning strategies.
"""

import asyncio
from datetime import datetime
from typing import Any, Dict, List, Optional, Union
from pydantic import BaseModel, Field

from .base_agent import BaseAgent, AgentConfig
from ...utils.logging import get_logger


class MessageTemplate(BaseModel):
    """Message template structure"""
    company: str
    type: str  # outreach, follow_up, demo_request, etc.
    tone: str  # professional, casual, friendly, etc.
    content: str
    subject_line: str
    call_to_action: str
    customization_level: str = "high"


class MessagingAgent(BaseAgent):
    """
    Messaging Agent for generating personalized messaging
    
    Uses RAG to enhance messaging with:
    - Company-specific insights and pain points
    - Industry best practices and trends
    - Competitive positioning
    - Personalized value propositions
    """
    
    def __init__(self, config: Optional[AgentConfig] = None):
        """Initialize Messaging Agent"""
        super().__init__("messaging_agent", config)
        
        # Messaging configuration
        self.message_types = {
            "outreach": {"tone": "professional", "length": "medium"},
            "follow_up": {"tone": "friendly", "length": "short"},
            "demo_request": {"tone": "professional", "length": "medium"},
            "case_study": {"tone": "informative", "length": "long"},
            "newsletter": {"tone": "casual", "length": "medium"}
        }
        
        # Performance tracking
        self.messaging_metrics = {
            "messages_generated": 0,
            "personalization_level": 0.0,
            "rag_enhanced_messages": 0
        }
    
    async def run(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Main messaging generation execution
        
        Args:
            input_data: Input data containing leads and messaging parameters
            
        Returns:
            Generated messages with metadata
        """
        try:
            # Extract messaging parameters
            leads = input_data.get("leads", [])
            message_type = input_data.get("message_type", "outreach")
            tone = input_data.get("tone", "professional")
            customization_level = input_data.get("customization_level", "high")
            include_cta = input_data.get("include_cta", True)
            
            # Get RAG context for messaging
            rag_context = await self._get_messaging_context(input_data)
            
            # Generate messages for each lead
            messages = []
            for lead in leads:
                message = await self._generate_lead_message(
                    lead, message_type, tone, customization_level, include_cta, rag_context
                )
                messages.append(message)
            
            # Update metrics
            self._update_messaging_metrics(messages, rag_context)
            
            return {
                "messages": [msg.dict() for msg in messages],
                "metadata": {
                    "total_messages": len(messages),
                    "message_type": message_type,
                    "tone": tone,
                    "customization_level": customization_level,
                    "rag_enhanced": bool(rag_context)
                }
            }
            
        except Exception as e:
            self.logger.error(f"Messaging generation failed: {str(e)}")
            raise
    
    def get_prompt_template(self) -> str:
        """Get prompt template for message generation"""
        return """
        You are a GTM Messaging Expert. Generate a personalized message for the following lead:
        
        Company: {company_name}
        Industry: {industry}
        Company Size: {company_size}
        Pain Points: {pain_points}
        
        Message Type: {message_type}
        Tone: {tone}
        Customization Level: {customization_level}
        
        RAG Context: {rag_context}
        
        Please provide:
        1. Subject line
        2. Personalized message content
        3. Call-to-action
        4. Key value propositions
        5. Follow-up suggestions
        """
    
    async def _generate_lead_message(self, lead: Dict[str, Any], message_type: str, tone: str,
                                   customization_level: str, include_cta: bool, 
                                   rag_context: Optional[Dict[str, Any]]) -> MessageTemplate:
        """
        Generate personalized message for a lead
        
        Args:
            lead: Lead data
            message_type: Type of message to generate
            tone: Tone of the message
            customization_level: Level of personalization
            include_cta: Whether to include call-to-action
            rag_context: RAG context for enhancement
            
        Returns:
            Generated message template
        """
        try:
            company_name = lead.get("company_name", "Unknown")
            industry = lead.get("industry", "Technology")
            company_size = lead.get("company_size", "Unknown")
            
            # Extract pain points and opportunities
            pain_points = self._extract_pain_points(lead, rag_context)
            
            # Generate message content
            content = await self._generate_message_content(
                company_name, industry, company_size, pain_points, 
                message_type, tone, customization_level, rag_context
            )
            
            # Generate subject line
            subject_line = self._generate_subject_line(company_name, message_type, tone)
            
            # Generate call-to-action
            call_to_action = self._generate_call_to_action(message_type, include_cta)
            
            message = MessageTemplate(
                company=company_name,
                type=message_type,
                tone=tone,
                content=content,
                subject_line=subject_line,
                call_to_action=call_to_action,
                customization_level=customization_level
            )
            
            return message
            
        except Exception as e:
            self.logger.error(f"Failed to generate message for {lead.get('company_name', 'Unknown')}: {str(e)}")
            # Return default message
            return MessageTemplate(
                company=lead.get("company_name", "Unknown"),
                type=message_type,
                tone=tone,
                content="Thank you for your interest. We'd love to connect and discuss how we can help.",
                subject_line="Quick question about your business",
                call_to_action="Schedule a call",
                customization_level="low"
            )
    
    def _extract_pain_points(self, lead: Dict[str, Any], rag_context: Optional[Dict[str, Any]]) -> List[str]:
        """Extract pain points and opportunities for the lead"""
        pain_points = []
        
        # Extract from lead data
        intent_signals = lead.get("intent_signals", [])
        for signal in intent_signals:
            if "hiring" in signal.get("type", "").lower():
                pain_points.append("Scaling team and operations")
            elif "funding" in signal.get("type", "").lower():
                pain_points.append("Growth and expansion challenges")
            elif "product_launch" in signal.get("type", "").lower():
                pain_points.append("Product development and go-to-market")
        
        # Add industry-specific pain points
        industry = lead.get("industry", "").lower()
        if "saas" in industry:
            pain_points.extend(["Customer acquisition", "Churn reduction", "Product-market fit"])
        elif "fintech" in industry:
            pain_points.extend(["Compliance", "Security", "Customer trust"])
        elif "healthcare" in industry:
            pain_points.extend(["Regulatory compliance", "Patient data security", "Interoperability"])
        
        # Add RAG-enhanced pain points
        if rag_context:
            pain_points.extend(["Market competition", "Technology adoption", "Operational efficiency"])
        
        return list(set(pain_points))  # Remove duplicates
    
    async def _generate_message_content(self, company_name: str, industry: str, company_size: str,
                                      pain_points: List[str], message_type: str, tone: str,
                                      customization_level: str, rag_context: Optional[Dict[str, Any]]) -> str:
        """Generate personalized message content"""
        
        # Base message templates
        templates = {
            "outreach": {
                "professional": "Hi {company_name} team,\n\nI noticed {company_name} is {industry_context} and thought you might be interested in how we're helping similar companies {value_prop}.\n\n{personalization}\n\n{call_to_action}",
                "casual": "Hey {company_name} team!\n\nI came across {company_name} and was impressed by your work in {industry}. We've been helping companies like yours {value_prop}.\n\n{personalization}\n\n{call_to_action}",
                "friendly": "Hello {company_name}!\n\nI've been following {company_name}'s journey in {industry} and wanted to reach out. We specialize in helping companies {value_prop}.\n\n{personalization}\n\n{call_to_action}"
            },
            "follow_up": {
                "professional": "Hi {company_name},\n\nI wanted to follow up on my previous message about {value_prop}. I believe this could be particularly relevant given {company_name}'s focus on {industry}.\n\n{personalization}\n\n{call_to_action}",
                "casual": "Hey {company_name}!\n\nJust wanted to check in about {value_prop}. Given your work in {industry}, I think this could be a great fit.\n\n{personalization}\n\n{call_to_action}"
            }
        }
        
        # Get template
        template = templates.get(message_type, {}).get(tone, templates["outreach"]["professional"])
        
        # Generate context and personalization
        industry_context = self._get_industry_context(industry)
        value_prop = self._get_value_proposition(industry, pain_points, rag_context)
        personalization = self._get_personalization(company_name, industry, pain_points, customization_level)
        call_to_action = self._get_call_to_action(message_type)
        
        # Fill template
        content = template.format(
            company_name=company_name,
            industry_context=industry_context,
            value_prop=value_prop,
            personalization=personalization,
            call_to_action=call_to_action
        )
        
        return content
    
    def _get_industry_context(self, industry: str) -> str:
        """Get industry-specific context"""
        contexts = {
            "saas": "growing rapidly in the SaaS space",
            "fintech": "innovating in financial technology",
            "healthcare": "transforming healthcare delivery",
            "e-commerce": "scaling e-commerce operations",
            "manufacturing": "modernizing manufacturing processes"
        }
        return contexts.get(industry.lower(), f"operating in {industry}")
    
    def _get_value_proposition(self, industry: str, pain_points: List[str], rag_context: Optional[Dict[str, Any]]) -> str:
        """Get value proposition based on industry and pain points"""
        value_props = {
            "saas": "reduce churn and increase customer lifetime value",
            "fintech": "improve compliance and security while scaling operations",
            "healthcare": "enhance patient care while maintaining compliance",
            "e-commerce": "optimize operations and increase conversion rates",
            "manufacturing": "streamline processes and reduce costs"
        }
        
        base_vp = value_props.get(industry.lower(), "achieve their business goals")
        
        # Enhance with RAG context
        if rag_context:
            base_vp += " with data-driven insights"
        
        return base_vp
    
    def _get_personalization(self, company_name: str, industry: str, pain_points: List[str], 
                           customization_level: str) -> str:
        """Get personalized content based on customization level"""
        if customization_level == "low":
            return f"I'd love to learn more about {company_name}'s challenges and see if we can help."
        
        elif customization_level == "medium":
            pain_point = pain_points[0] if pain_points else "business challenges"
            return f"Given {company_name}'s focus on {industry} and challenges around {pain_point}, I think we could provide significant value."
        
        else:  # high customization
            pain_points_text = ", ".join(pain_points[:2]) if pain_points else "business growth"
            return f"Based on {company_name}'s work in {industry} and the challenges you're facing with {pain_points_text}, our solution could help you achieve your goals faster."
    
    def _generate_subject_line(self, company_name: str, message_type: str, tone: str) -> str:
        """Generate subject line"""
        if message_type == "outreach":
            if tone == "professional":
                return f"Quick question about {company_name}"
            elif tone == "casual":
                return f"Hey {company_name} - quick question"
            else:
                return f"Connecting with {company_name}"
        elif message_type == "follow_up":
            return f"Following up - {company_name}"
        else:
            return f"Message for {company_name}"
    
    def _generate_call_to_action(self, message_type: str, include_cta: bool) -> str:
        """Generate call-to-action"""
        if not include_cta:
            return ""
        
        ctas = {
            "outreach": "Would you be open to a 15-minute call to discuss how we might help?",
            "follow_up": "I'd love to schedule a quick call to explore this further.",
            "demo_request": "I'd be happy to show you a demo of our solution.",
            "case_study": "Would you like to see how we've helped similar companies?"
        }
        
        return ctas.get(message_type, "I'd love to connect and discuss this further.")
    
    async def _get_messaging_context(self, input_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Get RAG context for messaging
        
        Args:
            input_data: Input data for context generation
            
        Returns:
            RAG context if available
        """
        try:
            # Generate context query
            leads = input_data.get("leads", [])
            message_type = input_data.get("message_type", "outreach")
            
            # Extract industries from leads
            industries = list(set(lead.get("industry", "") for lead in leads if lead.get("industry")))
            
            query_parts = [f"{message_type} messaging best practices"]
            if industries:
                query_parts.extend([f"{industry} industry messaging" for industry in industries])
            
            query = " ".join(query_parts)
            
            # Get RAG context
            context = await self.rag_service.search(
                query=query,
                top_k=3,
                threshold=0.6
            )
            
            return context
            
        except Exception as e:
            self.logger.warning(f"Failed to get messaging context: {str(e)}")
            return None
    
    def _update_messaging_metrics(self, messages: List[MessageTemplate], rag_context: Optional[Dict[str, Any]]):
        """Update messaging metrics"""
        self.messaging_metrics["messages_generated"] += len(messages)
        
        # Calculate average personalization level
        if messages:
            avg_personalization = sum(1 for msg in messages if msg.customization_level == "high") / len(messages)
            self.messaging_metrics["personalization_level"] = avg_personalization
        
        if rag_context:
            self.messaging_metrics["rag_enhanced_messages"] += 1
    
    async def get_messaging_statistics(self) -> Dict[str, Any]:
        """Get messaging statistics"""
        return {
            "agent_id": self.agent_id,
            "messaging_metrics": self.messaging_metrics,
            "performance_metrics": self.performance_metrics,
            "message_types": list(self.message_types.keys())
        }

