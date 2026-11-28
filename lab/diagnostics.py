"""Concise repair guidance from observed Python failures; no code execution."""
import re


def interface_prompt(interface):
    return ('\nREFERENCE ONLY — NOT AN INSTALLED MODULE: ' + interface['name']
            + '\nThese signatures describe objects/callables supplied by the caller. '
              'This file is NOT mounted in the test runtime. Do not import it. '
              'Use the arguments passed to your function. Types mentioned below are '
              'documentation, not predeclared names in your generated module. '
              'Omit optional annotations or explicitly import available standard-library types.\n'
            + interface['contract'])


def explain_failure(result, interfaces, target_file):
    """Keep raw output and add bounded hints only for actual runtime exceptions."""
    if result.get('passed') or result.get('blocked'):
        return result
    output = result.get('output', '')
    missing_module = re.findall(r"(?m)^ModuleNotFoundError: No module named ['\"]([^'\"\n]+)['\"]", output)
    missing_name = re.findall(r"(?m)^NameError: name ['\"]([^'\"\n]+)['\"] is not defined", output)
    hint = None
    if missing_module:
        name = missing_module[-1][:200]
        described = {item['module'] for item in interfaces}
        if name in described:
            hint = (f"Module '{name}' is reference-only interface documentation, not a runtime dependency. "
                    'Remove that import and use the collaborators passed as function arguments. ')
        else:
            hint = (f"Module '{name}' is unavailable in this test environment. "
                    'Check the task runtime dependencies and module spelling; do not invent packages or install dependencies. ')
    elif missing_name:
        name = missing_name[-1][:200]
        hint = (f"Name '{name}' is undefined at runtime. Inspect the indicated line. "
                'If it is only a type annotation, omit it or import its real available definition; '
                'otherwise use the specified function argument or define the required local value. ')
    if hint is None:
        return result
    locations = re.findall(r'File "(/candidate/[^"\n]+)", line (\d+)', output)
    if locations:
        hint += f'Candidate location: {locations[-1][0]}:{locations[-1][1]}. '
    hint += f'Generated module: {target_file}. Preserve the required behavior and public API.'
    return {**result, 'repair_hint': hint[:1800]}
