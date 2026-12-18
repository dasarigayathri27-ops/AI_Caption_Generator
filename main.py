
def regenerate_content():
    topic = input("Enter topic to regenerate: ").strip()

    if not topic:
        print("Topic cannot be empty!")
        return

    prompt = f"""
    Create a fresh and improved social media caption about {topic}.
    Make it engaging, creative, and include relevant hashtags.
    """

    print("\nGenerating content... Please wait.")
    output = generate_response(prompt)

    print("\n========== GENERATED CONTENT ==========")
    print(output)
    print("======================================")

    history.add("regenerated", topic, output)
