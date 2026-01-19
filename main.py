#!/usr/bin/env python3
"""
Avi Load Balancer Test Automation Framework
Main entry point for executing test cases
"""

import yaml
import logging
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import List, Dict
from core.test_executor import TestExecutor
from core.logger import setup_logger

def load_config(config_path: str) -> Dict:
    """Load YAML configuration file"""
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)

def execute_test_case(test_case: Dict, config: Dict) -> Dict:
    """Execute a single test case"""
    logger = logging.getLogger(__name__)
    test_name = test_case.get('name', 'Unknown')
    
    logger.info(f"Starting test case: {test_name}")
    
    try:
        executor = TestExecutor(config, test_case)
        result = executor.run()
        
        logger.info(f"Test case '{test_name}' completed with status: {result['status']}")
        return result
    except Exception as e:
        logger.error(f"Test case '{test_name}' failed with error: {str(e)}")
        return {
            'test_case': test_name,
            'status': 'FAILED',
            'error': str(e)
        }

def run_parallel_tests(test_cases: List[Dict], config: Dict, max_workers: int = 2) -> List[Dict]:
    """Execute test cases in parallel"""
    logger = logging.getLogger(__name__)
    results = []
    
    logger.info(f"Executing {len(test_cases)} test cases in parallel (max workers: {max_workers})")
    
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_to_test = {
            executor.submit(execute_test_case, tc, config): tc 
            for tc in test_cases
        }
        
        for future in as_completed(future_to_test):
            test_case = future_to_test[future]
            try:
                result = future.result()
                results.append(result)
            except Exception as e:
                logger.error(f"Exception in test case execution: {str(e)}")
                results.append({
                    'test_case': test_case.get('name', 'Unknown'),
                    'status': 'ERROR',
                    'error': str(e)
                })
    
    return results

def print_summary(results: List[Dict]):
    """Print test execution summary"""
    logger = logging.getLogger(__name__)
    
    total = len(results)
    passed = sum(1 for r in results if r['status'] == 'PASSED')
    failed = sum(1 for r in results if r['status'] == 'FAILED')
    error = sum(1 for r in results if r['status'] == 'ERROR')
    
    logger.info("=" * 60)
    logger.info("TEST EXECUTION SUMMARY")
    logger.info("=" * 60)
    logger.info(f"Total Tests: {total}")
    logger.info(f"Passed: {passed}")
    logger.info(f"Failed: {failed}")
    logger.info(f"Errors: {error}")
    logger.info("=" * 60)
    
    for result in results:
        status_symbol = "[PASS]" if result['status'] == 'PASSED' else "[FAIL]"
        logger.info(f"{status_symbol} {result['test_case']}: {result['status']}")
        if 'error' in result:
            logger.error(f"  Error: {result['error']}")

def main():
    parser = argparse.ArgumentParser(description='Avi Load Balancer Test Framework')
    parser.add_argument('--config', default='config/config.yaml', help='Path to config file')
    parser.add_argument('--test-cases', default='config/test_cases.yaml', help='Path to test cases file')
    parser.add_argument('--parallel', type=int, default=2, help='Number of parallel workers')
    parser.add_argument('--log-level', default='INFO', choices=['DEBUG', 'INFO', 'WARNING', 'ERROR'])
    
    args = parser.parse_args()
    
    # Setup logging
    setup_logger(args.log_level)
    logger = logging.getLogger(__name__)
    
    logger.info("Avi Load Balancer Test Automation Framework")
    logger.info("=" * 60)
    
    # Load configurations
    try:
        config = load_config(args.config)
        test_cases_config = load_config(args.test_cases)
        test_cases = test_cases_config.get('test_cases', [])
        
        if not test_cases:
            logger.error("No test cases found in configuration")
            return 1
        
        logger.info(f"Loaded {len(test_cases)} test case(s)")
        
        # Execute tests
        results = run_parallel_tests(test_cases, config, args.parallel)
        
        # Print summary
        print_summary(results)
        
        # Return exit code based on results
        failed_count = sum(1 for r in results if r['status'] in ['FAILED', 'ERROR'])
        return 0 if failed_count == 0 else 1
        
    except FileNotFoundError as e:
        logger.error(f"Configuration file not found: {e}")
        return 1
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        return 1

if __name__ == '__main__':
    exit(main())