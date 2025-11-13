"""
Data collection module for fetching market data about sectors.
Simulates API calls and web scraping for market information.
"""

import logging
import json
from typing import Dict, List, Optional
from datetime import datetime
import asyncio

logger = logging.getLogger(__name__)


# Mock market data - in production, this would come from real APIs
MARKET_DATA_CACHE = {
    "pharmaceuticals": {
        "sector": "Pharmaceuticals",
        "market_size": "Rs 2.5 trillion",
        "growth_rate": "8-10% annually",
        "recent_news": [
            "India becomes 3rd largest pharma market by volume",
            "Generic drug exports reach all-time high",
            "Biotech sector sees increased investment",
            "API manufacturing shows strong growth"
        ],
        "key_trends": [
            "Personalized medicine gaining traction",
            "Digital health integration in pharma",
            "Sustainable manufacturing practices",
            "Contract manufacturing boom"
        ],
        "major_players": ["Sun Pharma", "Cipla", "Dr. Reddy's", "Lupin", "Aurobindo"],
        "regulations": "DCGI oversight, WHO-GMP compliant facilities"
    },
    "technology": {
        "sector": "Technology",
        "market_size": "Rs 1.8 trillion",
        "growth_rate": "12-15% annually",
        "recent_news": [
            "IT services exports reach record levels",
            "Semiconductor manufacturing investments announced",
            "AI and ML adoption accelerating",
            "Cloud infrastructure expansion"
        ],
        "key_trends": [
            "Edge computing becoming mainstream",
            "Cybersecurity spending increasing",
            "Green technology initiatives",
            "Digital transformation accelerating"
        ],
        "major_players": ["TCS", "Infosys", "Wipro", "HCL Tech", "Tech Mahindra"],
        "regulations": "Data localization requirements, Digital India framework"
    },
    "agriculture": {
        "sector": "Agriculture",
        "market_size": "Rs 2.8 trillion",
        "growth_rate": "3-5% annually",
        "recent_news": [
            "Farm mechanization accelerating",
            "Agri-tech startups raising funds",
            "Organic farming adoption increasing",
            "Cold chain infrastructure improving"
        ],
        "key_trends": [
            "Precision agriculture adoption",
            "Farmers using mobile apps for market prices",
            "Processing and value-add growing",
            "Export opportunities expanding"
        ],
        "major_players": ["IFFCO", "NAFED", "State trading corporations", "Private agritech firms"],
        "regulations": "APMC regulations, MSP support, Export policies"
    }
}


"""
Fetch live market data and headlines from DuckDuckGo Instant Answer API.
"""

import httpx
import logging

logger = logging.getLogger(__name__)

async def fetch_market_data(sector: str):
    """
    Fetches recent market-related headlines for a sector using DuckDuckGo.
    """
    try:
        url = f"https://api.duckduckgo.com/?q={sector}+sector+India&format=json&no_html=1&skip_disambig=1"
        async with httpx.AsyncClient() as client:
            response = await client.get(url, timeout=10)
            data = response.json()

        related = data.get("RelatedTopics", [])
        news_items = []

        for item in related[:5]:
            if isinstance(item, dict) and "Text" in item:
                news_items.append({
                    "title": item.get("Text"),
                    "url": item.get("FirstURL", "")
                })

        if not news_items:
            news_items = [{"title": f"No live results found for {sector}.", "url": ""}]

        logger.info(f"✅ Retrieved {len(news_items)} news items for sector: {sector}")
        return {"sector": sector, "news": news_items}

    except Exception as e:
        logger.error(f"❌ Error fetching data for {sector}: {str(e)}")
        return {"sector": sector, "news": [{"title": "Data unavailable", "url": ""}]}
