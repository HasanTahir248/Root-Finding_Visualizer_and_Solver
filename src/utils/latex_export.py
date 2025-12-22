"""
LaTeX Export Utility for Root-Finding Results
"""

def results_to_latex(results, function_expr=None):
    """
    Convert root-finding results to LaTeX code for academic reports.
    Args:
        results: List of (method_name, result_dict)
        function_expr: Optional string for the function expression
    Returns:
        str: LaTeX code as a string
    """
    latex = []
    if function_expr:
        latex.append(r"\section*{Root-Finding Results for $f(x) = %s$}" % function_expr)
    else:
        latex.append(r"\section*{Root-Finding Results}")
    for method_name, result in results:
        latex.append(r"\subsection*{%s}" % method_name)
        if result.get('converged'):
            latex.append(r"\textbf{Root found:} $%.6f$ \\" % result.get('root', 0))
            latex.append(r"\textbf{Iterations:} %d \\" % result.get('iterations_count', 0))
            latex.append(r"\textbf{Final Error:} %.2e \\" % result.get('final_error', 0.0))
        else:
            latex.append(r"\textcolor{red}{\textbf{Failed to converge.}} ")
            latex.append(r"Reason: %s \\" % result.get('error', 'Unknown'))
        # Table
        iters = result.get('iterations', [])
        if iters:
            latex.append(r"\begin{table}[h!]")
            latex.append(r"\centering")
            latex.append(r"\begin{tabular}{|c|c|c|}")
            latex.append(r"\hline")
            latex.append(r"Iter & $x_{new}$ & Error \\")
            latex.append(r"\hline")
            for it in iters:
                        iter_num = it.get('iter', '')
                        val = it.get('x') if 'x' in it else it.get('c', 0)
                        err = it.get('error', 0)
                        latex.append(f"{iter_num} & {val:.6f} & {err:.2e} \\")  # single backslash for LaTeX linebreak
            latex.append(r"\hline")
            latex.append(r"\end{tabular}")
            latex.append(r"\caption{Iterations for %s}" % method_name)
            latex.append(r"\end{table}")
        latex.append(r"\vspace{1em}")
    return '\n'.join(latex)
