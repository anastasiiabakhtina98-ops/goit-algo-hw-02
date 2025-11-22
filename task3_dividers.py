def check_brackets(expr):
    stack = []
    brackets = {'(': ')', '{': '}', '[': ']'}
    opening = set(brackets.keys())
    closing = set(brackets.values())

    for ch in expr:
        if ch in opening:
            stack.append(ch)
        elif ch in closing:
            if not stack:
                return "Asymmetrically"
            last_open = stack.pop()
            if brackets[last_open] != ch:
                return "Asymmetrically"
    return "Symmetrically" if not stack else "Asymmetrically"

print(check_brackets("( ){[ 1 ]( 1 + 3 )( ){ }}"))          # Symmetrically
print(check_brackets("( 23 ( 2 - 3);"))                    # Asymmetrically
print(check_brackets("( 11 }"))                            # Asymmetrically
