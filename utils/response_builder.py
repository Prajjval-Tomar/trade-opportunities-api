"""
Response builder module for constructing markdown reports.
"""

from typing import Dict, List
from datetime import datetime


def build_markdown_report(
    sector: str,
    market_data: Dict,
    ai_insights: Dict
) -> str:
    """
    Build a comprehensive markdown report from market data and AI analysis.
    
    Args:
        sector (str): Sector name
        market_data (dict): Market research data
        ai_insights (dict): AI-generated insights
        
    Returns:
        str: Formatted markdown report
    """
    report = f"""# Trade Opportunities Analysis: {sector.title()}

**Generated on:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

---

## Market Overview

### Current Market Size
**Market Size:** {market_data.get('market_size', 'N/A')}

**Growth Rate:** {market_data.get('growth_rate', 'N/A')}

### Key Trends
"""
    
    # Add key trends
    trends = market_data.get('key_trends', [])
    for trend in trends:
        report += f"- {trend}\n"
    
    report += f"""

### Recent Market News
"""
    
    # Add recent news
    news = market_data.get('recent_news', [])
    for item in news:
        report += f"- {item}\n"
    
    report += f"""

### Major Players in the Sector
"""
    
    # Add major players
    players = market_data.get('major_players', [])
    for player in players:
        report += f"- {player}\n"
    
    report += f"""
## Trade Opportunities

### Executive Summary
{ai_insights.get('analysis_summary', 'No summary available')}

### Identified Opportunities
"""
    
    # Add opportunities
    opportunities = ai_insights.get('opportunities', [])
    for i, opp in enumerate(opportunities, 1):
        report += f"{i}. {opp}\n"
    
    report += f"""
## Risk Analysis

### Risk Assessment
"""
    
    risks = ai_insights.get('risk_assessment', {})
    for risk_level, description in risks.items():
        report += f"- **{risk_level.replace('_', ' ').title()}:** {description}\n"
    
    report += f"""

## Strategic Recommendations

### Action Items
"""
    
    recommendations = ai_insights.get('recommendations', [])
    for i, rec in enumerate(recommendations, 1):
        report += f"{i}. {rec}\n"
    
    report += f"""

---

## Market Sentiment & Confidence

**Market Sentiment:** {ai_insights.get('market_sentiment', 'Neutral')}

**Analysis Confidence Score:** {ai_insights.get('confidence_score', 0.0):.2%}

---

## Regulatory Environment

**Regulations:** {market_data.get('regulations', 'N/A')}

---

## Conclusion

Based on comprehensive market analysis and AI-driven insights, the {sector} sector 
presents significant opportunities for growth and investment. The sector shows positive 
momentum with increasing demand, regulatory support, and technological advancement.

**Recommendation:** Consider strategic entry or expansion in this sector with proper 
due diligence and risk management.

---

*This report was generated automatically by the Trade Opportunities API.*
"""
    
    return report


def format_data_table(headers: List[str], data: List[List]) -> str:
    """
    Format data as a markdown table.
    
    Args:
        headers (list): Column headers
        data (list): Row data
        
    Returns:
        str: Formatted markdown table
    """
    if not headers or not data:
        return ""
    
    # Build header row
    table = "| " + " | ".join(headers) + " |\n"
    table += "|" + "|".join(["---" for _ in headers]) + "|\n"
    
    # Build data rows
    for row in data:
        table += "| " + " | ".join(str(cell) for cell in row) + " |\n"
    
    return table
