def print_cnf(title, clauses):
    print("\n" + title)

    for i, clause in enumerate(clauses, 1):
        print(f"C{i}: {clause}")


cnf1 = [
    "~Employee(e) OR ~Assigned(e,p) OR Manager(f(e,p))",
    "~Employee(e) OR ~Assigned(e,p) OR Supervises(f(e,p),e)"
]

cnf2 = [
    "~Employee(e) OR ~Assigned(e,p) OR ~Manager(m) OR "
    "~Supervises(m,e) OR Resource(g(e,p,m))",

    "~Employee(e) OR ~Assigned(e,p) OR ~Manager(m) OR "
    "~Supervises(m,e) OR Allocates(m,p,g(e,p,m))"
]

cnf3 = [
    "~Student(s) OR ~Eligible(s) OR Completed(s)",
    "~Student(s) OR ~Eligible(s) OR ~Record(s)",
    "~Student(s) OR ~Completed(s) OR Record(s) OR Eligible(s)"
]

print_cnf("Statement 1: Employee and Manager", cnf1)
print_cnf("Statement 2: Resource Allocation", cnf2)
print_cnf("Statement 3: Student Eligibility", cnf3)