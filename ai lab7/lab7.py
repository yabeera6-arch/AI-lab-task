from collections import deque

graph = {
    "Helpdesk": ["Registration", "Library", "IT Support"],
    "Registration": ["Helpdesk", "Fees", "Exam Office"],
    "Fees": ["Registration"], "Library": ["Helpdesk", "IT Support"],
    "IT Support": ["Helpdesk", "Library"], "Exam Office": ["Registration"],
}
rules = [
    (["registration", "register", "enroll", "admission"], "Registration", "Please visit Registration for course registration help."),
    (["fee", "fees", "payment", "pay", "challan"], "Fees", "Please visit Fees for payment and challan help."),
    (["book", "books", "library", "borrow"], "Library", "Please visit the Library for book help."),
    (["password", "wifi", "login", "computer", "internet"], "IT Support", "Please visit IT Support for account and internet help."),
    (["exam", "result", "marks", "grade"], "Exam Office", "Please visit the Exam Office for exam and result help."),
]

def clean_query(query):
    text = query.lower()
    for mark in "?.!,;:'\"":
        text = text.replace(mark, " ")
    return text.split()

def find_service(words):
    for keywords, service, message in rules:
        if any(word in keywords for word in words):
            return service, message
    return None, "Sorry, I could not understand. Please ask at the Helpdesk."

def bfs(start, goal):
    queue = deque([[start]])
    visited = {start}
    while queue:
        path = queue.popleft()
        if path[-1] == goal:
            return path
        for next_place in graph[path[-1]]:
            if next_place not in visited:
                visited.add(next_place)
                queue.append(path + [next_place])
    return []

def show_peas():
    print("PEAS: Performance = correct service, valid route, safe fallback")
    print("Environment = student queries and campus support graph")
    print("Actuators = printed service, route and response")
    print("Sensors = query typed by the student")
    print("Environment type: partially observable and deterministic")
    print("Labs 1-6: rule-based AI, PEAS agent, BFS, no A*/minimax needed, NLP keywords")
    print()

def answer_query(query):
    words = clean_query(query)
    service, message = find_service(words)
    route = bfs("Helpdesk", service) if service else ["Helpdesk"]
    print("Query:", query)
    print("Words:", words)
    print("Service:", service or "Unknown")
    print("Route:", " -> ".join(route))
    print("Response:", message)
    print()

def main():
    print("Campus Helpdesk Assistant")
    print("Note: This is a simple guide only, not official university advice.\n")
    show_peas()
    queries = ["Where can I get help with registration?", "How can I pay my fee?",
               "I forgot my password, please help", "Where is the cricket ground?"]
    for query in queries:
        answer_query(query)
    own_query = input("Type your own query, or press Enter to finish: ")
    if own_query.strip():
        answer_query(own_query)

if __name__ == "__main__":
    main()
