import os
import logging
from datetime import datetime
from flask import Flask, jsonify, request
from config import config

def create_app(config_name=None):
    """Application factory pattern."""
    app = Flask(__name__)
    
    # Load configuration
    config_name = config_name or os.environ.get('FLASK_ENV', 'default')
    app.config.from_object(config[config_name])
    
    # Configure logging
    logging.basicConfig(
        level=getattr(logging, app.config['LOG_LEVEL']),
        format='%(asctime)s %(levelname)s %(name)s %(message)s'
    )
    
    logger = logging.getLogger(__name__)
    
    @app.route('/')
    def index():
        """Root endpoint."""
        return jsonify({
            'message': 'Flask application is running',
            'environment': config_name,
            'timestamp': datetime.utcnow().isoformat()
        })
    
    @app.route('/health')
    def health_check():
        """Health check endpoint for Digital Ocean App Platform."""
        return jsonify({
            'status': 'healthy',
            'timestamp': datetime.utcnow().isoformat(),
            'version': '1.0.0'
        }), 200
    
    @app.route('/api/info')
    def api_info():
        """API information endpoint."""
        return jsonify({
            'api_version': '1.0.0',
            'flask_version': Flask.__version__,
            'python_version': os.sys.version,
            'environment': config_name
        })
    
    @app.errorhandler(404)
    def not_found(error):
        """Handle 404 errors."""
        logger.warning(f"404 error: {request.url}")
        return jsonify({
            'error': 'Not found',
            'message': 'The requested resource was not found'
        }), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        """Handle 500 errors."""
        logger.error(f"500 error: {str(error)}")
        return jsonify({
            'error': 'Internal server error',
            'message': 'An unexpected error occurred'
        }), 500
    
    # Log application startup
    logger.info(f"Flask application started in {config_name} mode")
    
    return app

# Create the app instance
app = create_app()

if __name__ == '__main__':
    # Only used for local development without gunicorn
    config_name = os.environ.get('FLASK_ENV', 'development')
    app_config = config[config_name]
    app.run(
        host=app_config.HOST,
        port=app_config.PORT,
        debug=app_config.DEBUG
    )