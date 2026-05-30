import ollama

print(" Mini GenAI Assistant")
print("Type 'exit' to quit")

while True:

    question = input("\nYou: ")

    if question.lower() == "exit":
        print("Goodbye Sai!")
        break

    response = ollama.chat(
        model="llama3.2:1b",
        messages=[
            {
                "role": "system",
                "content":
                "VERY IMPORTANT RULES: "
                "Give only short answers. "
                "Maximum 2 sentences. "
                "Do not explain too much. "
                #ollama run llama3.2:1b
                #ollama run llama3