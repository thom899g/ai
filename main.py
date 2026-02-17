"""
main.py

The main entry point for the AI agent. Coordinates various components and handles the overall workflow.

"""

import logging
from typing import Dict, Any
from knowledge_base import KnowledgeBase
from dashboard_interface import DashboardInterface

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('ai_agent.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

class AIAgent:
    """
    The main AI agent class that coordinates various components.
    
    Attributes:
        knowledge_base: Instance of KnowledgeBase for interacting with the knowledge base.
        dashboard_interface: Instance of DashboardInterface for dashboard interactions.
        config: Configuration parameters for the agent.
    """

    def __init__(self, config: Dict[str, Any]):
        """
        Initialize the AI agent.

        Args:
            config (Dict[str, Any]): Configuration parameters including
                knowledge_base_path, dashboard_url, etc.
        """
        self.knowledge_base = KnowledgeBase(config['knowledge_base_path'])
        self.dashboard_interface = DashboardInterface(
            config['dashboard_url'], 
            config['api_key']
        )
        self.config = config

    def process_request(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process a request from the dashboard or other components.

        Args:
            request (Dict[str, Any]): The request to be processed.

        Returns:
            Dict[str, Any]: The response to the request.
        """
        try:
            # Validate the request
            if not self._is_request_valid(request):
                logger.error("Invalid request received.")
                return {'error': 'Invalid request format'}

            # Log the request for debugging purposes
            logger.info(f"Processing request: {request}")

            # Use knowledge base to get relevant data
            response = self.knowledge_base.query(request['query'])

            # Update dashboard with processing status
            self.dashboard_interface.update_status('processing')

            return {'response': response, 'status': 'success'}

        except Exception as e:
            logger.error(f"Error processing request: {str(e)}", exc_info=True)
            # Rollback any partial changes if necessary
            self._handle_error()
            return {'error': str(e), 'status': 'failed'}

    def _is_request_valid(self, request: Dict[str, Any]) -> bool:
        """
        Validate the structure of the incoming request.

        Args:
            request (Dict[str, Any]): The request to be validated.

        Returns:
            bool: True if valid, False otherwise.
        """
        required_fields = ['query', 'user_id']
        return all(field in request for field in required_fields)

    def _handle_error(self) -> None:
        """
        Handle errors by rolling back changes and logging details.
        """
        logger.info("Attempting to rollback any partial changes.")
        # Implementation would depend on specific error handling needs
        pass

# Main execution
if __name__ == "__main__":
    try:
        config = {
            'knowledge_base_path': '/path/to/knowledge',
            'dashboard_url': 'http://localhost:8080',
            'api_key': 'your_api_key_here'
        }
        
        agent = AIAgent(config)
        request = {'query': 'What is the current status?', 'user_id': 1}
        response = agent.process_request(request)
        print(response)
    except Exception as e:
        logger.error(f"Application failed to start: {str(e)}", exc_info=True)