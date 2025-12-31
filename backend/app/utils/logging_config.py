"""
Configuration du logging
"""
import logging
from logging.handlers import RotatingFileHandler
import sys

def setup_logging():
    """Configure le logging pour l'application"""
    
    # Formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    # Handler console
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    
    # Handler fichier
    file_handler = RotatingFileHandler(
        'smart_agri.log',
        maxBytes=10485760,  # 10MB
        backupCount=5
    )
    file_handler.setFormatter(formatter)
    
    # Logger racine
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.INFO)
    root_logger.addHandler(console_handler)
    root_logger.addHandler(file_handler)
    
    # Logger spécifique à l'application
    app_logger = logging.getLogger('smart_agri')
    app_logger.setLevel(logging.DEBUG)
    
    return app_logger