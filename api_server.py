#!/usr/bin/env python3
"""
Flask API Server - Connects frontend UI with test framework
Provides REST endpoints for test execution and management
"""

import yaml
import json
import logging
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from flask import Flask, jsonify, request
from flask_cors import CORS
from core.test_executor import TestExecutor
from core.logger import setup_logger

# Setup logging
setup_logger('INFO')
logger = logging.getLogger(__name__)

# Create Flask app
app = Flask(__name__)
CORS(app)  # Enable CORS for frontend communication

# Load configuration
CONFIG_FILE = Path('config/config.yaml')
TEST_CASES_FILE = Path('config/test_cases.yaml')

def load_config(file_path):
    """Load YAML configuration file"""
    with open(file_path, 'r') as f:
        return yaml.safe_load(f)

def load_test_cases(file_path):
    """Load test cases from YAML"""
    with open(file_path, 'r') as f:
        data = yaml.safe_load(f)
        return data.get('test_cases', [])

# Load configs on startup
config = load_config(CONFIG_FILE)
test_cases = load_test_cases(TEST_CASES_FILE)

logger.info(f"Loaded configuration from {CONFIG_FILE}")
logger.info(f"Loaded {len(test_cases)} test case(s) from {TEST_CASES_FILE}")

# ============================================================================
# API Routes
# ============================================================================

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'ok',
        'message': 'API server is running',
        'version': '1.0'
    }), 200

@app.route('/api/test-cases', methods=['GET'])
def get_test_cases():
    """Get list of all test cases"""
    logger.info("Request: GET /api/test-cases")
    
    # Return test cases with simplified structure
    cases = []
    for i, tc in enumerate(test_cases):
        cases.append({
            'index': i,
            'name': tc.get('name', f'Test {i}'),
            'description': tc.get('description', 'No description')
        })
    
    return jsonify({
        'test_cases': cases,
        'total': len(cases)
    }), 200

@app.route('/api/run-tests', methods=['POST'])
def run_tests():
    """Run selected test cases"""
    logger.info("Request: POST /api/run-tests")
    
    try:
        # Get request data
        data = request.get_json()
        selected_tests = data.get('test_cases', [])
        
        if not selected_tests:
            return jsonify({
                'error': 'No test cases selected',
                'results': []
            }), 400
        
        logger.info(f"Running {len(selected_tests)} test case(s)")
        
        # Execute tests in parallel
        results = execute_tests_parallel(selected_tests)
        
        # Calculate summary
        summary = {
            'total': len(results),
            'passed': sum(1 for r in results if r['status'] == 'PASSED'),
            'failed': sum(1 for r in results if r['status'] == 'FAILED'),
            'errors': sum(1 for r in results if r['status'] == 'ERROR')
        }
        
        logger.info(f"Tests completed: {summary}")
        
        return jsonify({
            'results': results,
            'summary': summary
        }), 200
        
    except Exception as e:
        logger.error(f"Error running tests: {str(e)}")
        return jsonify({
            'error': str(e),
            'results': []
        }), 500

@app.route('/api/run-tests', methods=['OPTIONS'])
def options():
    """Handle CORS preflight requests"""
    return '', 200

# ============================================================================
# Helper Functions
# ============================================================================

def execute_tests_parallel(selected_test_configs):
    """Execute selected test cases in parallel"""
    results = []
    max_workers = config.get('execution', {}).get('max_parallel_workers', 2)
    
    logger.info(f"Executing {len(selected_test_configs)} tests with {max_workers} workers")
    
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        # Submit all tasks
        future_to_test = {}
        for test_config in selected_test_configs:
            future = executor.submit(execute_single_test, test_config)
            future_to_test[future] = test_config
        
        # Collect results as they complete
        for future in as_completed(future_to_test):
            try:
                result = future.result()
                results.append(result)
            except Exception as e:
                test_config = future_to_test[future]
                logger.error(f"Test failed with exception: {str(e)}")
                results.append({
                    'test_case': test_config.get('name', 'Unknown'),
                    'status': 'ERROR',
                    'error': str(e)
                })
    
    return results

def execute_single_test(test_case_config):
    """Execute a single test case"""
    test_name = test_case_config.get('name', 'Unknown')
    logger.info(f"Executing test: {test_name}")
    
    try:
        # Create test executor
        executor = TestExecutor(config, test_case_config)
        
        # Run the test
        result = executor.run()
        
        return {
            'test_case': test_name,
            'status': result.get('status', 'UNKNOWN'),
            'error': result.get('error', None),
            'execution_time': result.get('execution_time', None),
            'details': result.get('details', None)
        }
        
    except Exception as e:
        logger.error(f"Test '{test_name}' failed: {str(e)}")
        return {
            'test_case': test_name,
            'status': 'FAILED',
            'error': str(e)
        }

# ============================================================================
# Error Handlers
# ============================================================================

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({
        'error': 'Endpoint not found',
        'message': 'The requested endpoint does not exist'
    }), 404

@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    logger.error(f"Server error: {str(error)}")
    return jsonify({
        'error': 'Internal server error',
        'message': 'An unexpected error occurred'
    }), 500

# ============================================================================
# Main
# ============================================================================

if __name__ == '__main__':
    logger.info("=" * 60)
    logger.info("Starting Avi Test Framework API Server")
    logger.info("=" * 60)
    logger.info(f"API Base URL: http://localhost:8000")
    logger.info(f"API Documentation: http://localhost:8000/health")
    logger.info(f"Test Execution: POST http://localhost:8000/api/run-tests")
    logger.info("=" * 60)
    
    # Start Flask server
    app.run(
        host='0.0.0.0',
        port=8000,
        debug=False,
        use_reloader=False
    )
