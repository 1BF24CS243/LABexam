# ==========================================
# BACKWARD CHAINING
# ==========================================

# Check whether a term is a variable
def is_variable(x):
    return x.islower()


# Apply substitutions recursively
def apply_substitution(theta, expr):

    if isinstance(expr, list):
        return [apply_substitution(theta, arg) for arg in expr]

    if isinstance(expr, str) and is_variable(expr):

        if expr in theta:
            return apply_substitution(theta, theta[expr])

        return expr

    return expr


# Parse a literal
def parse_literal(literal):

    literal = literal.strip()

    negation = False

    if literal.startswith("NOT "):
        literal = literal[4:].strip()
        negation = True

    elif literal.startswith("~") or literal.startswith("¬"):
        literal = literal[1:].strip()
        negation = True

    predicate = literal[:literal.index("(")].strip()

    args = literal[literal.index("(") + 1:literal.rindex(")")]

    args = [arg.strip() for arg in args.split(",")]

    return predicate, args, negation


# Format a literal
def format_literal(predicate, args, negation=False):

    result = predicate + "(" + ",".join(args) + ")"

    if negation:
        return "¬" + result

    return result


# Unify two literals
def unify_literals(l1, l2, theta):

    p1, a1, n1 = parse_literal(l1)
    p2, a2, n2 = parse_literal(l2)

    if p1 != p2 or n1 != n2 or len(a1) != len(a2):
        return None

    theta = theta.copy()

    for x, y in zip(a1, a2):

        x = apply_substitution(theta, x)
        y = apply_substitution(theta, y)

        if x == y:
            continue

        if is_variable(x):
            theta[x] = y

        elif is_variable(y):
            theta[y] = x

        else:
            return None

    return theta


# Parse a rule
def parse_rule(rule):

    rule = rule.strip()

    if "⟹" in rule:
        parts = rule.split("⟹")

    elif "=>" in rule:
        parts = rule.split("=>")

    elif "->" in rule:
        parts = rule.split("->")

    else:
        raise ValueError("Invalid rule")

    if len(parts) != 2:
        raise ValueError("Invalid rule format")

    body = parts[0].strip()
    head = parts[1].strip()

    # Normalize conjunction symbols
    for symbol in ["∧", "/\\", "^", "AND"]:
        body = body.replace(symbol, "&")

    premises = [p.strip() for p in body.split("&")]

    return {
        "body": premises,
        "head": head
    }


# Standardize rule variables to avoid conflicts
def standardize_rule(rule, counter):

    renamed = {}

    for literal in rule["body"] + [rule["head"]]:

        predicate, args, negation = parse_literal(literal)

        for arg in args:

            if is_variable(arg) and arg not in renamed:
                renamed[arg] = arg + "_" + str(counter)

    def rename_literal(literal):

        predicate, args, negation = parse_literal(literal)

        args = [renamed.get(arg, arg) for arg in args]

        return format_literal(predicate, args, negation)

    return {
        "body": [rename_literal(literal) for literal in rule["body"]],
        "head": rename_literal(rule["head"])
    }


# ==========================================
# BACKWARD CHAINING ENGINE
# ==========================================

step_count = 0
rule_counter = 0


def backward_chaining(goal, facts, rules, theta=None, depth=0):

    global step_count
    global rule_counter

    if theta is None:
        theta = {}

    goal = apply_substitution(theta, goal)

    step_count += 1
    current_step = step_count

    indent = "   " * depth

    print(f"\n{indent}{current_step}) {goal}")

    # Check whether goal matches a fact
    for fact in facts:

        new_theta = unify_literals(goal, fact, theta)

        if new_theta is not None:

            print(f"{indent}   FACT MATCHED: {fact}")

            return new_theta

    # Try rules
    for i, rule in enumerate(rules):

        rule_number = i + 1

        rule_counter += 1

        renamed_rule = standardize_rule(rule, rule_counter)

        new_theta = unify_literals(
            goal,
            renamed_rule["head"],
            theta
        )

        if new_theta is None:
            continue

        print(f"{indent}   R{rule_number} applied:")
        print(f"{indent}   {rule['body'][0]}" +
              ((" ∧ " + " ∧ ".join(rule["body"][1:]))
               if len(rule["body"]) > 1 else "")
              + " ⟹ " + rule["head"])

        # Show substitutions
        if new_theta:

            substitutions = []

            for key, value in new_theta.items():

                value = apply_substitution(new_theta, value)

                if key != value:
                    substitutions.append(f"{key}/{value}")

            if substitutions:
                print(f"{indent}   Substitution: {{{', '.join(substitutions)}}}")

        # Apply substitutions to rule premises
        premises = [
            apply_substitution(new_theta, premise)
            for premise in renamed_rule["body"]
        ]

        print(f"{indent}   Premises:")

        for premise in premises:
            print(f"{indent}      {premise}")

        # Recursively prove premises
        current_theta = new_theta.copy()

        success = True

        for premise in premises:

            result = backward_chaining(
                premise,
                facts,
                rules,
                current_theta,
                depth + 1
            )

            if result is None:

                success = False
                break

            current_theta = result

        if success:

            print(f"{indent}   R{rule_number} SUCCESS")

            return current_theta

    print(f"{indent}   FAILED: {goal}")

    return None


# ==========================================
# MAIN PROGRAM
# ==========================================

print("==========================================")
print("BACKWARD CHAINING")
print("==========================================")

print("\nSupported Symbols:")
print("  ->, =>, ⟹     : IMPLIES")
print("  &, ^, ∧, /\\   : AND")
print("  ¬, ~, NOT      : NEGATION")
print("  Predicates      : P(x), Parent(x,y), etc.")

# ------------------------------------------
# INPUT RULES
# ------------------------------------------

rules = []

print("\nEnter rules (DONE to finish):")

while True:

    rule_input = input("Rule: ").strip()

    if rule_input.upper() == "DONE":
        break

    try:
        rules.append(parse_rule(rule_input))

    except Exception as e:
        print("Invalid rule:", e)


# ------------------------------------------
# INPUT FACTS
# ------------------------------------------

facts = []

print("\nEnter facts (DONE to finish):")

while True:

    fact_input = input("Fact: ").strip()

    if fact_input.upper() == "DONE":
        break

    facts.append(fact_input)


# ------------------------------------------
# INPUT QUERY
# ------------------------------------------

query = input("\nEnter query: ").strip()


# ------------------------------------------
# EXECUTE BACKWARD CHAINING
# ------------------------------------------

print("\n==========================================")
print("BACKWARD CHAINING TRACE")
print("==========================================")

step_count = 0
rule_counter = 0

result = backward_chaining(query, facts, rules)


# ------------------------------------------
# FINAL RESULT
# ------------------------------------------

print("\n==========================================")
print("RESULT")
print("==========================================")

if result is not None:

    print("QUERY:", query)
    print("PROVED")

    if result:
        print("Substitutions:", result)

else:

    print("QUERY:", query)
    print("NOT PROVED")
