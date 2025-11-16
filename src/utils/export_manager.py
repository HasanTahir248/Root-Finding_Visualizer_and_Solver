"""
Export functionality for results
"""

import csv
import json
from datetime import datetime

class ExportManager:
    """Handles exporting results to various formats"""
    
    @staticmethod
    def export_to_csv(results, filename):
        """
        Export results to CSV file
        
        Args:
            results: list of (method_name, result_dict) tuples
            filename: output filename
        """
        with open(filename, 'w', newline='') as f:
            writer = csv.writer(f)
            
            # Write header
            writer.writerow(['Timestamp', datetime.now().isoformat()])
            writer.writerow([])
            writer.writerow(['Method', 'Iteration', 'a', 'b', 'c/x', 'f(x)', 'Error'])
            
            # Write data
            for method_name, result in results:
                iterations = result.get('iterations', [])
                for it in iterations:
                    row = [
                        method_name,
                        it.get('iter', ''),
                        it.get('a', ''),
                        it.get('b', ''),
                        it.get('c', it.get('x', '')),
                        it.get('f(c)', it.get('f(x)', '')),
                        it.get('error', '')
                    ]
                    writer.writerow(row)
                
                # Summary row
                writer.writerow([])
                writer.writerow([f'{method_name} Summary'])
                writer.writerow(['Root', result.get('root', 'N/A')])
                writer.writerow(['Total Iterations', len(iterations)])
                writer.writerow([])
    
    @staticmethod
    def export_to_json(results, filename):
        """
        Export results to JSON file
        
        Args:
            results: list of (method_name, result_dict) tuples
            filename: output filename
        """
        data = {
            'timestamp': datetime.now().isoformat(),
            'results': []
        }
        
        for method_name, result in results:
            data['results'].append({
                'method': method_name,
                'root': result.get('root'),
                'iterations': result.get('iterations', [])
            })
        
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)