import google.generativeai as genai
from newspaper import Article

# API Key
api_key = input("Enter Gemini API Key: ").strip()
genai.configure(api_key=api_key)

# Gemini Model
model = genai.GenerativeModel("gemini-2.5-flash")

print("\nChoose Input Method:")
print("1. Article URL")
print("2. Local File (article.txt)")

choice = input("Enter choice (1 or 2): ").strip()

try:
    if choice == "1":
        url = input("\nEnter article URL: ").strip()

        article = Article(url)
        article.download()
        article.parse()

        article_text = article.text

    elif choice == "2":
        with open("article.txt", "r", encoding="utf-8") as file:
            article_text = file.read()

    else:
        print("Invalid choice!")
        exit()

    print(f"\nArticle loaded successfully!")
    print(f"Word Count: {len(article_text.split())}")

    prompt = f"""
    Summarize the following article:
    
    Requirements:
    - Maximum 300 words
    - Maximum 20 sentences
    - Keep only the most important information
    - Use clear and concise language

    Article:
    {article_text}
    """

    response = model.generate_content(prompt)

    summary = response.text

    print("\n" + "=" * 50)
    print("SUMMARY")
    print("=" * 50)
    print(summary)

    with open("summary.txt", "w", encoding="utf-8") as file:
        file.write(summary)

    print("\nSummary saved to summary.txt")
    print("Summary Word Count:", len(summary.split()))

except Exception as e:
    print(f"\nError: {e}")