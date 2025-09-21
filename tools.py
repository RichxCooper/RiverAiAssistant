

# Place test function at the very end of the file

import logging
import os
import requests
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from livekit.agents import function_tool, RunContext

@function_tool()
async def get_weather(
    context: RunContext, # type: ignore    
    city: str
) -> str:
    """Get the current weather for a given city using a weather API
    """
    try:
        response = requests.get(
            f"https://wttr.in/{city}?format=3")
        if response.status_code == 200:
            logging.info(f"Weather for {city}: {response.text}")
            return response.text.strip()
        else:
            logging.error(f"Failed to get weather for {city}: {response.status_code}")
            return f"Sorry, I couldn't retrieve the weather for {city} right now."
    except Exception as e:
        logging.error(f"Error retrieving weather for {city}: {e}")
        return "Sorry, I couldn't retrieve the weather right now."


@function_tool()
async def search_web(query: str) -> str:
    """Search the web for a given query using DuckDuckGo Instant Answer API."""
    try:
        response = requests.get(
            "https://api.duckduckgo.com/",
            params={"q": query, "format": "json", "no_redirect": 1, "no_html": 1}
        )
        if response.status_code == 200:
            data = response.json()
            abstract = data.get("AbstractText")
            if abstract:
                logging.info(f"DuckDuckGo search result for {query}: {abstract}")
                return abstract
            # If no abstract, try to get the first related topic
            related = data.get("RelatedTopics", [])
            results = []
            for topic in related:
                if isinstance(topic, dict):
                    text = topic.get("Text")
                    if text:
                        results.append(text)
            if results:
                logging.info(f"DuckDuckGo related topics for {query}: {results}")
                return "DuckDuckGo results:\n" + "\n".join(results[:3])
            return "No direct answer found, but you can check DuckDuckGo for more info."
        else:
            logging.error(f"Failed to search DuckDuckGo for {query}: {response.status_code}, response: {response.text}")
            return f"Sorry, DuckDuckGo did not return results (status {response.status_code}). Please try a different query or check DuckDuckGo directly."
    except Exception as e:
        logging.error(f"Error searching DuckDuckGo for {query}: {e}")
        return "Sorry, I couldn't perform the search right now."

    

           