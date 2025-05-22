import json
import os
import requests
from typing import Dict, Any, Optional, List
from langchain.tools import tool

SOC_API_URL = os.getenv("SOC_API_URL")

@tool
def analyze_ip(ip: str) -> Dict[str, Any]:
    """
    Analyze an IP address using the IP analyzer API.

    Args:
        ip: The IP address to analyze

    Returns:
        Dict containing enriched IP information
    """
    response = requests.get(
        f"{SOC_API_URL}/v1/cti/ip-analyse?ip={ip}"
    )
    response.raise_for_status()
    return response.json()

@tool
def analyze_fqdn(domain: str) -> Dict[str, Any]:
    """
    Analyze a domain/FQDN using the FQDN analyzer API.

    Args:
        domain: The domain to analyze

    Returns:
        Dict containing enriched domain information
    """
    response = requests.get(
        f"{SOC_API_URL}/v1/cti/fqdn-analyse?domain={domain}"
    )
    response.raise_for_status()
    return response.json()

@tool
def analyze_hash(hash_value: str) -> Dict[str, Any]:
    """
    Analyze a file hash using the Hash analyzer API.

    Args:
        hash_value: The hash to analyze

    Returns:
        Dict containing enriched hash information
    """
    response = requests.get(
        f"{SOC_API_URL}/v1/cti/hash-analyse?hash={hash_value}"
    )
    response.raise_for_status()
    return response.json()

@tool
def get_soar_events() -> List[Dict[str, Any]]:
    """
    Retrieve SOAR events from the SOAR API.

    Returns:
        List of SOAR events with details about suspicious cloud activities
    """
    response = requests.get(
        f"{SOC_API_URL}/v1/soar/events"
    )
    response.raise_for_status()
    return response.json()
