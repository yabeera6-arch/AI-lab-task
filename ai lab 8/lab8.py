campus_map = {
    "Helpdesk": ["Library", "Registration"],
    "Library": ["Helpdesk", "IT Support"],
    "Registration": ["Helpdesk", "Fees", "Exam Office"],
    "Fees": ["Registration", "Exam Office"],
    "IT Support": ["Library"],
    "Exam Office": ["Registration", "Fees"],
}
service_rules = {
    "Library": (["library", "book", "books", "borrow"], "The Library can help you find and borrow books."),
    "Registration": (["registration", "register", "enroll", "admission"], "Registration can help with admission and course enrollment."),
    "Fees": (["fee", "fees", "pay", "payment", "challan"], "The Fees office can help with payment and challan matters."),
    "IT Support": (["password", "login", "wifi", "internet", "computer"], "IT Support can help with login, wifi and computer problems."),
    "Exam Office": (["exam", "result", "marks", "grade"], "The Exam Office can help with exams, marks and results."),
}

def clean_words(query):
    text = query.lower()
    for mark in "?.!,;:'\"":
        text = text.replace(mark, " ")
    return text.split()

def match_service(words):
    for service, (keywords, reply) in service_rules.items():
        if any(word in keywords for word in words):
            return service, reply
    return "Unknown", "Sorry, I could not understand. Please ask at the Helpdesk."

def find_route(goal):
    queue = [["Helpdesk"]]
    seen = {"Helpdesk"}
    while queue:
        path = queue.pop(0)
        if path[-1] == goal:
            return path
        for place in campus_map[path[-1]]:
            if place not in seen:
                seen.add(place)
                queue.append(path + [place])
    return ["Helpdesk"]

def guide_student(query):
    words = clean_words(query)
    service, reply = match_service(words)
    route = find_route(service) if service != "Unknown" else ["Helpdesk"]
    print("Query:", query)
    print("Words:", words)
    print("Service:", service)
    print("Route:", " -> ".join(route))
    print("Response:", reply)
    print()

def show_part_two():
    print("Part 2: PEAS and Labs 1-7 Concepts")
    print("Performance: correct service, valid route and safe fallback")
    print("Environment: student queries and the small campus map")
    print("Actuators: printed service, route and response")
    print("Sensors: the query typed by the student")
    print("Environment type: partially observable and deterministic")
    print("Campus map:", campus_map)
    print("Lab 1: simple rule-based AI")
    print("Lab 2: agent, PEAS and environment type")
    print("Lab 3: BFS search for the route")
    print("Lab 4: informed search is not needed, as BFS suits this small map")
    print("Lab 5: adversarial search is not needed, as there is no opponent")
    print("Lab 6: text cleaning and tokenization")
    print("Lab 7: one combined assistant using rules, search and NLP")
    print("Revision checklist: PEAS, keyword rules, BFS route, fallback test")
    print()

def main():
    print("Student Campus Guide")
    print("Part 1: Campus Guide Program\n")
    test_queries = ["I need help with the library", "Where is the registration office?",
                    "How can I pay my fee?", "Where is the cricket ground?"]
    for query in test_queries:
        guide_student(query)
    show_part_two()
    own_query = input("Type your own query, or press Enter to finish: ")
    if own_query.strip():
        guide_student(own_query)

if __name__ == "__main__":
    main()
