"""
Gemini API Client for generating summaries of root-finding results.
"""

from google import genai
import os
import yaml
import logging

logger = logging.getLogger(__name__)

class GeminiSummaryClient:
    def __init__(self):
        self.api_key = self._load_api_key()
        self.client = None
        if self.api_key:
            try:
                self.client = genai.Client(api_key=self.api_key)
            except Exception as e:
                logger.error(f"Failed to initialize Gemini client: {e}")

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
                    return config.get('GEMINI_API_KEY')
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
        if not self.client:
            return "Summary unavailable (API key missing or client initialization failed)"

        try:
            # Prepare the prompt
            prompt = self._prepare_prompt(results, params)
            
            response = self.client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )
            if response and response.text:
                return response.text.strip()
            else:
                return "Summary unavailable (Empty response)"
        except Exception as e:
            logger.error(f"Error generating summary: {e}")
            return "Summary unavailable"

    def _prepare_prompt(self, results, params):
        prompt = f"Summarize the following root-finding analysis for the function f(x) = {params.get('function')}.\n\n"
        prompt += "=== CONTEXT ===\n"
        prompt += f"- Function: f(x) = {params.get('function')}\n"
        prompt += f"- Search Interval: [{params.get('a')}, {params.get('b')}]\n"
        prompt += f"- Tolerance: {params.get('tolerance')}\n"
        prompt += f"- Maximum Iterations: {params.get('max_iter')}\n\n"
        
        prompt += "=== VISUALIZATION ===\n"
        prompt += f"The graph displays:\n"
        prompt += f"1. The function curve f(x) = {params.get('function')} plotted over [{params.get('a')}, {params.get('b')}]\n"
        prompt += f"2. Root approximations for each method shown as distinct markers\n"
        prompt += f"3. A convergence speed analysis subplot showing error magnitude (log scale) vs iteration count\n"
        prompt += f"4. Grid lines for easy value reading\n\n"
        
        prompt += "=== RESULTS & METHOD ANALYSIS ===\n"
        for method_name, result in results:
            prompt += f"\n{method_name}:\n"
            if result.get('converged'):
                prompt += f"  • Status: ✓ Converged\n"
                prompt += f"  • Root Found: x ≈ {result.get('root'):.10f}\n"
                prompt += f"  • Total Iterations: {result.get('iterations_count')}\n"
                prompt += f"  • Final Error: {result.get('error', 'N/A')}\n"
                
                # Add convergence behavior details
                iters = result.get('iterations', [])
                if iters and len(iters) > 1:
                    first_error = iters[0].get('error', 'N/A')
                    last_error = iters[-1].get('error', 'N/A')
                    prompt += f"  • Convergence Behavior: Started at error {first_error}, ended at {last_error}\n"
                    prompt += f"  • Convergence Pattern: "
                    
                    # Analyze if linear or quadratic convergence
                    if len(iters) >= 3:
                        try:
                            e1 = float(str(iters[0].get('error', '0')).replace('(', '').replace(')', '').split('+')[0])
                            e2 = float(str(iters[1].get('error', '0')).replace('(', '').replace(')', '').split('+')[0])
                            e3 = float(str(iters[2].get('error', '0')).replace('(', '').replace(')', '').split('+')[0])
                            
                            if e1 > 0 and e2 > 0 and e3 > 0:
                                ratio1 = e2 / e1
                                ratio2 = e3 / e2
                                if ratio2 < ratio1 * 0.5:
                                    prompt += "Superlinear/Quadratic (error decreases rapidly)\n"
                                elif ratio1 < 0.5:
                                    prompt += "Superlinear convergence\n"
                                else:
                                    prompt += "Linear convergence\n"
                            else:
                                prompt += "Fast convergence\n"
                        except:
                            prompt += "Converges efficiently\n"
                    else:
                        prompt += "Fast convergence\n"
                    
                    # Show iteration snapshot
                    prompt += "  • Iteration Snapshot:\n"
                    snapshot_iters = min(3, len(iters))
                    for i in range(snapshot_iters):
                        it = iters[i]
                        val = it.get('c') or it.get('x')
                        err = it.get('error', 'N/A')
                        prompt += f"    - Iteration {i+1}: x ≈ {val:.8f}, error = {err}\n"
                    if len(iters) > snapshot_iters:
                        prompt += f"    ... ({len(iters) - snapshot_iters} more iterations) ...\n"
                        last_iter = iters[-1]
                        val = last_iter.get('c') or last_iter.get('x')
                        err = last_iter.get('error', 'N/A')
                        prompt += f"    - Iteration {len(iters)}: x ≈ {val:.8f}, error = {err}\n"
            else:
                prompt += f"  • Status: ✗ Failed to converge\n"
                prompt += f"  • Reason: {result.get('error', 'Unknown error')}\n"
                iters = result.get('iterations', [])
                if iters:
                    prompt += f"  • Iterations Performed: {len(iters)}\n"
        
        prompt += "\n=== PERFORMANCE SUMMARY ===\n"
        # Identify best method
        converged_results = [(name, res) for name, res in results if res.get('converged')]
        if converged_results:
            prompt += "Converged Methods: "
            best_method = min(converged_results, key=lambda x: x[1].get('iterations_count', float('inf')))
            prompt += f"{', '.join([name for name, _ in converged_results])}\n"
            prompt += f"Most Efficient: {best_method[0]} ({best_method[1].get('iterations_count')} iterations)\n"
        else:
            prompt += "No methods converged with the given parameters.\n"
        
        prompt += "\n=== ANALYSIS REQUEST ===\n"
        prompt += ("Please provide a concise, technical summary that:\n"
                   "1. Describes the function behavior in the given interval\n"
                   "2. Explains which root-finding method(s) worked best and why\n"
                   "3. Compares convergence efficiency if multiple methods were used\n"
                   "4. Provides insights into the convergence characteristics\n"
                   "5. Mentions the visualization aspects (function curve, error decay, etc.)\n"
                   "Keep the summary professional, between 150-250 words. Avoid padding with unnecessary text.")
        return prompt