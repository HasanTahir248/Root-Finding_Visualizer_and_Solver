"""
Gemini API Client for generating summaries of root-finding results.
"""

import google.generativeai as genai
import os
import yaml
import logging

logger = logging.getLogger(__name__)

class GeminiSummaryClient:
    def __init__(self):
        self.api_key = self._load_api_key()
        self.model = None
        if self.api_key:
            try:
                genai.configure(api_key=self.api_key)
                self.model = genai.GenerativeModel('gemini-1.5-flash')
            except Exception as e:
                logger.error(f"Failed to initialize Gemini model: {e}")

    def _load_api_key(self):
        # Try environment variable first
        api_key = os.environ.get("GEMINI_API_KEY")
        if api_key:
            return api_key
        
        # Try config.yaml
        try:
            config_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../config.yaml'))
            if os.path.exists(config_path):
                with open(config_path, 'r') as f:
                    config = yaml.safe_load(f)
                    return config.get('gemini_api_key')
        except Exception as e:
            logger.error(f"Error loading API key from config: {e}")
        
        return None

    def generate_summary(self, results, params):
        """
        Generate a summary of the root-finding results.
        
        Args:
            results: List of (method_name, result_dict)
            params: Dictionary of input parameters
            
        Returns:
            str: Summary text or "Summary unavailable" on failure
        """
        if not self.model:
            return "Summary unavailable (API key missing or model initialization failed)"

        try:
            # Prepare the prompt
            prompt = self._prepare_prompt(results, params)
            
            response = self.model.generate_content(prompt)
            if response and response.text:
                return response.text.strip()
            else:
                return "Summary unavailable (Empty response)"
        except Exception as e:
            logger.error(f"Error generating summary: {e}")
            return "Summary unavailable"

    def _prepare_prompt(self, results, params):
        prompt = f"Summarize the following root-finding analysis for the function f(x) = {params.get('function')}.\n\n"
        prompt += "Context:\n"
        prompt += f"- Search Interval: [{params.get('a')}, {params.get('b')}]\n"
        prompt += f"- Tolerance: {params.get('tolerance')}\n"
        prompt += f"- Max Iterations: {params.get('max_iter')}\n\n"
        
        prompt += "Results & Convergence Logs:\n"
        for method_name, result in results:
            prompt += f"- Method: {method_name}\n"
            if result.get('converged'):
                prompt += f"  - Status: Converged\n"
                prompt += f"  - Root: {result.get('root')}\n"
                prompt += f"  - Total Iterations: {result.get('iterations_count')}\n"
                
                # Add some iteration details as \"logs\"
                iters = result.get('iterations', [])
                if iters:
                    prompt += "  - Convergence Log (First 3 and Last 3 iterations):\n"
                    log_entries = []
                    for i, it in enumerate(iters):
                        if i < 3 or i >= len(iters) - 3:
                            val = it.get('c') or it.get('x')
                            err = it.get('error', 'N/A')
                            log_entries.append(f"    Iter {i+1}: x={val:.6f}, error={err}")
                    prompt += "\n".join(log_entries) + "\n"
            else:
                prompt += f"  - Status: Failed to converge\n"
                prompt += f"  - Reason: {result.get('error', 'Unknown error')}\n"
        
        prompt += "\nGraph Description:\n"
        prompt += f"The graph shows the function f(x) = {params.get('function')} over the interval [{params.get('a')}, {params.get('b')}]. "
        prompt += "It also plots the root approximations for each method and a convergence speed analysis (error vs iteration) on a log scale.\n"
        
        prompt += ("\nPlease provide a concise summary of the performance and accuracy of the methods used. "
                   "Mention which method performed best if multiple were used. Keep it professional and technical. "
                   "Limit your summary to a maximum of 200 words (preferably between 150 and 200 words). If the summary would be shorter, do not pad with unnecessary text.")
        return prompt
