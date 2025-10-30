# api/orchestrator.py
from transformers import pipeline

# Load the text generation model once (it caches automatically)
generator = pipeline(
    "text-generation",
    model="tiiuae/falcon-7b-instruct",  # good open-source creative model
    device_map="auto"
)

def generate_game_concept(title, genre, theme, inspiration):
    prompt = f"""
    You are a creative game designer. Generate a new video game concept with:
    - Title: {title}
    - Genre: {genre}
    - Theme: {theme}
    - Inspiration: {inspiration}

    Provide:
    1. A short story (3 paragraphs max)
    2. Two characters (name + short role)
    3. A short art style description
    """

    # Generate AI text
    response = generator(
        prompt,
        max_new_tokens=300,
        temperature=0.8,
        do_sample=True,
        top_p=0.9
    )[0]["generated_text"]

    # Basic structure for now
    return {
        "title": f"Generated Game Concept: {title}",
        "genre": genre,
        "theme": theme,
        "inspiration": inspiration,
        "main_story": response,
        "characters": [
            {"name": "Character 1", "role": "Hero"},
            {"name": "Character 2", "role": "Villain"},
        ],
        "image": "https://example.com/placeholder-image.jpg",
    }


# def generate_game_concept(title, genre, theme, inspiration):
#     """
#     Stub function for orchestrator.
#     Returns a dummy game concept. Later replace with real AI calls.
#     """
#     return {
#         "id": 1,
#         "title": title or "Epic Adventure",
#         "genre": genre or "Fantasy",
#         "theme": theme or "Magic",
#         "inspiration": inspiration or "Lord of the Rings",
#         "story": "A hero embarks on a journey to save the kingdom.",
#         "characters": [
#             {"name": "Aria", "role": "Hero"},
#             {"name": "Borin", "role": "Sidekick"},
#         ],
#         "image": "https://via.placeholder.com/200x150.png?text=Concept"
#     }
