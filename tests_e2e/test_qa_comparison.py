import yaml
import requests
import argparse
import json
import sys
import subprocess
import os
from typing import Dict, List, Any
from pathlib import Path

from loguru import logger

logger.remove()
logger.add(
    sys.stdout,
    level="INFO",
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level:7}</level> | <level>{message}</level>",
    colorize=True
)


def get_terraform_output(output_name: str) -> str:
    """Get a specific Terraform output value."""
    try:
        terraform_dir = Path("terraform")
        current_dir = os.getcwd()

        os.chdir(terraform_dir)

        result = subprocess.run(
            ["terraform", "output", "-raw", output_name],
            capture_output=True,
            text=True,
            check=True
        )

        os.chdir(current_dir)

        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        logger.error(f"Error getting Terraform output {output_name}: {e}")
        logger.error(f"Stderr: {e.stderr}")
        return ""
    except Exception as e:
        logger.error(f"Unexpected error getting Terraform output: {e}")
        return ""


def load_qa_database(yaml_path: str) -> List[Dict[str, Any]]:
    try:
        with open(yaml_path, 'r') as file:
            data = yaml.safe_load(file)
            return data if isinstance(data, list) else []
    except Exception as e:
        logger.error(f"Error loading YAML database: {e}")
        sys.exit(1)


def get_api_url(api_type: str, path: str) -> str:
    """Get the full API URL based on the API type and path."""
    if api_type == "tools":
        domain = get_terraform_output("soc_api_tools_domain")
    elif api_type == "agents":
        domain = get_terraform_output("soc_api_agents_domain")
    else:
        logger.error(f"Unknown API type: {api_type}")
        return ""

    # Ensure path starts with a slash
    if not path.startswith("/"):
        path = f"/{path}"

    return f"https://{domain}{path}"


def send_request_to_api(question: str, api_config: Dict[str, str], method: str) -> str:
    """Send a request to the API with the given question."""

    if "url" in api_config:
        url = api_config["url"]
    else:
        api_type = api_config.get("api_type", "")
        path = api_config.get("path", "")
        url = get_api_url(api_type, path)
        if not url:
            return f"Error: Could not determine API URL for {api_type} - {path}"
    try:
        if method.upper() == "GET":
            if "=" in question:
                if "?" in url:
                    full_url = f"{url}&{question}"
                else:
                    full_url = f"{url}?{question}"
                response = requests.get(full_url)
            else:
                response = requests.get(url)
        else:
            request_data = {"message": question}
            response = requests.post(url, json=request_data)

        response.raise_for_status()

        try:
            result = response.json()
            if 'recommendation' in result:
                return result['recommendation']
            elif "message" in result:
                return result["message"]
            return json.dumps(result)
        except json.JSONDecodeError:
            return response.text
    except Exception as e:
        logger.error(f"Error sending request to API: {e}")
        return f"API Error: {str(e)}"


def compare_answers(expected: str, actual: str) -> Dict[str, Any]:
    if expected.strip() == actual.strip():
        return {
            "is_correct": True,
            "explanation": "Exact match",
            "score": 100
        }

    if expected.strip() in actual.strip() or actual.strip() in expected.strip():
        return {
            "is_correct": True,
            "explanation": "Partial match",
            "score": 80
        }

    expected_words = set(expected.lower().split())
    actual_words = set(actual.lower().split())
    common_words = expected_words.intersection(actual_words)

    if not expected_words or not actual_words:
        similarity = 0
    else:
        similarity = len(common_words) / max(len(expected_words), len(actual_words)) * 100

    return {
        "is_correct": similarity >= 50,
        "explanation": f"Similarity: {similarity:.2f}%",
        "score": int(similarity)
    }


def main():
    parser = argparse.ArgumentParser(description="Test QA system with YAML database")
    parser.add_argument("--yaml", type=str, default="tests_e2e/qa_database.yaml", help="Path to YAML database file")
    parser.add_argument("--answer-len", type=int, default=200, help="max len of answer string")
    args = parser.parse_args()

    qa_pairs = load_qa_database(args.yaml)
    alen = args.answer_len

    tools_domain = get_terraform_output("soc_api_tools_domain")
    agents_domain = get_terraform_output("soc_api_agents_domain")

    if not tools_domain or not agents_domain:
        logger.warning("Could not get Terraform outputs. Make sure Terraform has been applied.")
        logger.warning("Using hardcoded URLs from the YAML file as fallback.")

    for qa in qa_pairs:
        question_id = qa['id']
        question = qa["question"]
        expected_answer = qa["answer"]
        method = qa["method"]

        api_config = qa.get("api_config", {})

        if not api_config and "url" in qa:
            url = qa["url"]
            logger.warning(f"Using hardcoded URL: {url}")
            api_config = {"url": url}

        logger.info(f'[START] [{question_id}] {question[:alen]}')

        actual_answer = send_request_to_api(question, api_config, method)
        comparison = compare_answers(expected_answer, actual_answer)

        status = "PASS" if comparison.get("is_correct", False) else "FAIL"
        score = comparison.get("score", 0)

        if status == "PASS":
            logger.info(f"[{status}] [{score}%] [{question_id}] {question[:alen]}")
        else:
            logger.warning(f"[{status}] [{score}%] [{question_id}] {question[:alen]}")
            explanation = comparison.get("explanation", "No explanation provided")
            logger.warning(f"  Reason: {explanation}")
            logger.warning(f"  Expected: {expected_answer[:alen]}...")
            logger.warning(f"  Actual: {actual_answer[:alen]}...")


if __name__ == "__main__":
    main()
