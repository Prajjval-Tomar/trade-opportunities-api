"""
AI analysis module for processing market data and generating insights.
Integrates with Google Gemini API for intelligent analysis.
"""

import logging
import json
from typing import Dict, Optional
import asyncio
import os
from google import genai 
from data_collection import fetch_market_data

logger = logging.getLogger(__name__)

# Initialize Gemini client
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
gemini_client = genai.Client(api_key=GEMINI_API_KEY) if GEMINI_API_KEY else None


async def analyze_sector(sector: str):
    """
    Fetches live market data for the given sector and generates an AI-driven summary.
    """
    # Step 1: Fetch market news from DuckDuckGo
    market_data = await fetch_market_data(sector)
    headlines = "\n".join([f"- {n['title']}" for n in market_data["news"]])

    # Step 2: Use Gemini to analyze the data (if available)
    if gemini_client:
        try:
            prompt = f"""
            Analyze the following real-world headlines about the {sector} sector in India:
            {headlines}

            Summarize your findings with:
            - Market sentiment (positive/neutral/negative)
            - Top 3 trade opportunities
            - 2-line conclusion
            """
            response = gemini_client.models.generate_content(
                model="gemini-1.5-flash",
                contents=prompt
            )
            ai_summary = response.text.strip()
            logger.info(f"✅ Gemini analysis completed for sector: {sector}")

        except Exception as e:
            logger.error(f"❌ Gemini API error: {str(e)}")
            ai_summary = f"Could not connect to Gemini. Here are the latest headlines:\n{headlines}"
    else:
        ai_summary = f"Gemini API not configured. Showing recent headlines:\n{headlines}"

    return {
        "sector": sector,
        "ai_summary": ai_summary,
        "market_news": market_data["news"]
    }


async def get_sector_predictions(
    sector: str,
    time_period_months: int = 6
) -> Optional[Dict]:
    """
    Get future predictions for a sector using AI analysis.
    
    Args:
        sector (str): Sector name
        time_period_months (int): Number of months to predict ahead
        
    Returns:
        dict: Predictions for the sector
    """
    try:
        await asyncio.sleep(0.8)

        predictions_prompt = f"""
Predict the {sector} sector's performance in India over the next {time_period_months} months.
Include:
- Expected growth percentage
- Key influencing factors
- Overall sentiment (Positive/Neutral/Negative)
Respond in structured JSON format.
"""

        response = gemini_client.models.generate_content(
            model="gemini-2.0-flash",
            contents=predictions_prompt
        )

        predictions_text = response.text if hasattr(response, "text") else str(response)

        # Attempt to parse JSON if Gemini returns structured data
        try:
            predictions = json.loads(predictions_text)
        except Exception:
            predictions = {
                "sector": sector,
                "prediction_period": f"{time_period_months} months",
                "raw_prediction_text": predictions_text,
            }

        logger.info(f"📈 Predictions generated for sector: {sector}")
        return predictions

    except Exception as e:
        logger.error(f"❌ Error generating predictions for {sector}: {str(e)}")
        return None
