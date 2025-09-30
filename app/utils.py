# ./app/utils.py

#  utility functions for the application


import logging
from typing import Any, Dict

# set up the logger
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def log_info(message: str, extra_data: Dict[str, Any] = None):
    """log a message at INFO level"""
    if extra_data:
        logger.info(f"{message} - {extra_data}")
    else:
        logger.info(message)

def log_error(message: str, error: Exception = None):
    """log an error"""
    if error:
        logger.error(f"{message} - {error}")
    else:
        logger.error(message)

def validate_priority(priority: str) -> bool:
    """validate the priority"""
    valid_priorities = ["low", "medium", "high"]
    return priority.lower() in valid_priorities

def validate_status(status: str) -> bool:
    """validate the status"""
    valid_statuses = ["pending", "in_progress", "completed"]
    return status.lower() in valid_statuses
