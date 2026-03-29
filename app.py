def ask_question(question):
    # Simple knowledge base
    knowledge_base = {
        "what is ai": "AI (Artificial Intelligence) is the simulation of human intelligence in machines.",
        "what is devops": "DevOps is a set of practices that combines software development and IT operations.",
        "what is python": "Python is a high-level programming language used for automation, web development, and data analysis.",
        "what is cloud computing": "Cloud computing is the delivery of computing services over the internet.",
        "what is docker": "Docker is a tool used to create, deploy, and run applications in containers."
    }

    question = question.lower()

    for key in knowledge_base:
        if key in question:
            return knowledge_base[key]

    return "Sorry, I don't have an answer for that question right now."

if __name__ == "__main__":
    print("=== AI Q&A System ===")
    while True:
        question = input("\nAsk a question (or type exit): ")
        if question.lower() == "exit":
            print("Goodbye!")
            break
        answer = ask_question(question)
        print("Answer:", answer)