"""Examples of using the Joke Generator in different ways."""

from joke_generator import JokeGenerator
import json

def example_1_basic_usage():
    """Example 1: Basic single joke generation."""
    print("\n" + "="*60)
    print("📌 Example 1: Basic Single Joke")
    print("="*60)
    
    generator = JokeGenerator()
    joke = generator.get_random_joke()
    generator.print_joke(joke)

def example_2_specific_categories():
    """Example 2: Get jokes from specific categories."""
    print("\n" + "="*60)
    print("📌 Example 2: Specific Categories")
    print("="*60)
    
    generator = JokeGenerator()
    
    categories = ['programming', 'knock-knock', 'pun']
    
    for category in categories:
        print(f"\n🔹 Getting {category.upper()} joke...")
        joke = generator.get_joke_by_category(category)
        if joke:
            print(f"   {joke['joke']}")
        else:
            print(f"   Failed to fetch {category} joke")

def example_3_multiple_sources():
    """Example 3: Get jokes from different sources."""
    print("\n" + "="*60)
    print("📌 Example 3: Different Sources")
    print("="*60)
    
    generator = JokeGenerator()
    
    sources = ['jokeapi', 'dadjoke', 'official']
    
    for source in sources:
        print(f"\n🔹 Getting joke from {source.upper()}...")
        joke = generator.get_random_joke(source=source)
        if joke:
            print(f"   Source: {joke['source']}")
            print(f"   Joke: {joke['joke'][:100]}...")

def example_4_batch_jokes():
    """Example 4: Get multiple jokes at once."""
    print("\n" + "="*60)
    print("📌 Example 4: Batch Multiple Jokes")
    print("="*60)
    
    generator = JokeGenerator()
    
    print("\n🔹 Fetching 5 random jokes...\n")
    jokes = generator.get_multiple_jokes(count=5)
    
    for i, joke in enumerate(jokes, 1):
        print(f"{i}. [{joke['source']}] {joke['joke'][:60]}...")

def example_5_json_export():
    """Example 5: Export jokes as JSON."""
    print("\n" + "="*60)
    print("📌 Example 5: JSON Export")
    print("="*60)
    
    generator = JokeGenerator()
    
    jokes = generator.get_multiple_jokes(count=3)
    
    # Convert to JSON
    jokes_json = json.dumps(jokes, indent=2)
    
    print("\nJSON Output:")
    print(jokes_json)
    
    # Save to file
    with open('jokes_export.json', 'w') as f:
        json.dump(jokes, f, indent=2)
    
    print("\n✅ Jokes saved to 'jokes_export.json'")

def example_6_specialized_jokes():
    """Example 6: Get specialized joke types."""
    print("\n" + "="*60)
    print("📌 Example 6: Specialized Jokes")
    print("="*60)
    
    generator = JokeGenerator()
    
    # Programming joke
    print("\n🔹 Programming Joke:")
    prog_joke = generator.get_programming_joke()
    if prog_joke:
        generator.print_joke(prog_joke)
    
    # Dad joke
    print("\n🔹 Dad Joke:")
    dad_joke = generator.get_dad_joke()
    if dad_joke:
        generator.print_joke(dad_joke)

def example_7_error_handling():
    """Example 7: Error handling and fallback."""
    print("\n" + "="*60)
    print("📌 Example 7: Error Handling")
    print("="*60)
    
    generator = JokeGenerator(timeout=3)  # Short timeout for demo
    
    print("\n🔹 Attempting to get joke with error handling...")
    
    joke = generator.get_random_joke()
    
    if joke:
        print(f"\n✅ Success! Got joke: {joke['joke'][:60]}...")
    else:
        print("\n❌ Failed to get joke, but application handled it gracefully!")

def example_8_performance_test():
    """Example 8: Performance testing."""
    print("\n" + "="*60)
    print("📌 Example 8: Performance Test")
    print("="*60)
    
    import time
    
    generator = JokeGenerator()
    
    print("\n🔹 Fetching 10 jokes and measuring time...\n")
    
    start_time = time.time()
    jokes = generator.get_multiple_jokes(count=10)
    end_time = time.time()
    
    elapsed_time = end_time - start_time
    avg_time_per_joke = elapsed_time / len(jokes) if jokes else 0
    
    print(f"✅ Fetched {len(jokes)} jokes in {elapsed_time:.2f} seconds")
    print(f"   Average time per joke: {avg_time_per_joke:.2f} seconds")
    print(f"   Rate: {len(jokes)/elapsed_time:.1f} jokes/second")

def example_9_custom_callback():
    """Example 9: Using jokes with custom callback."""
    print("\n" + "="*60)
    print("📌 Example 9: Custom Processing")
    print("="*60)
    
    generator = JokeGenerator()
    
    def process_joke(joke):
        """Custom joke processor."""
        if joke:
            # Count words
            words = len(joke['joke'].split())
            # Count characters
            chars = len(joke['joke'])
            
            return {
                'joke': joke['joke'],
                'source': joke['source'],
                'word_count': words,
                'character_count': chars,
                'length_category': 'Short' if words < 20 else 'Medium' if words < 50 else 'Long'
            }
        return None
    
    jokes = generator.get_multiple_jokes(count=5)
    
    print("\n🔹 Processing jokes with custom callback:\n")
    for i, joke in enumerate(jokes, 1):
        processed = process_joke(joke)
        if processed:
            print(f"{i}. {processed['source']} ({processed['length_category']})")
            print(f"   Words: {processed['word_count']}, Characters: {processed['character_count']}")
            print()

def example_10_weekly_funny():
    """Example 10: Generate a "Funny of the Week" collection."""
    print("\n" + "="*60)
    print("📌 Example 10: Weekly Funny Collection")
    print("="*60)
    
    generator = JokeGenerator()
    
    categories = ['programming', 'knock-knock', 'pun', 'general']
    weekly_funny = {}
    
    print("\n🔹 Generating Funny of the Week from different categories...\n")
    
    for category in categories:
        joke = generator.get_joke_by_category(category)
        if joke:
            weekly_funny[category] = {
                'title': f"🎭 {category.title()} Joke of the Week",
                'joke': joke['joke'],
                'source': joke['source']
            }
    
    # Display as nice report
    for category, data in weekly_funny.items():
        print(f"\n{data['title']}")
        print("-" * 50)
        print(f"{data['joke']}")
        print(f"(via {data['source']})")

def main():
    """
    Run all examples.
    """
    print("\n\n")
    print("#" * 60)
    print("#" + " " * 58 + "#")
    print("#" + " 🎭  JOKE GENERATOR - COMPREHENSIVE EXAMPLES  🎭".center(58) + "#")
    print("#" + " " * 58 + "#")
    print("#" * 60)
    
    examples = [
        ("1", "Basic Usage", example_1_basic_usage),
        ("2", "Specific Categories", example_2_specific_categories),
        ("3", "Multiple Sources", example_3_multiple_sources),
        ("4", "Batch Multiple Jokes", example_4_batch_jokes),
        ("5", "JSON Export", example_5_json_export),
        ("6", "Specialized Jokes", example_6_specialized_jokes),
        ("7", "Error Handling", example_7_error_handling),
        ("8", "Performance Test", example_8_performance_test),
        ("9", "Custom Processing", example_9_custom_callback),
        ("10", "Weekly Funny", example_10_weekly_funny),
    ]
    
    print("\nAvailable Examples:")
    for num, title, _ in examples:
        print(f"  {num}. {title}")
    
    print("\n" + "="*60)
    print("Running all examples...")
    print("="*60)
    
    for num, title, func in examples:
        try:
            func()
        except Exception as e:
            print(f"\n❌ Error in Example {num}: {e}")
    
    print("\n\n")
    print("#" * 60)
    print("#" + " " * 58 + "#")
    print("#" + " ✅  ALL EXAMPLES COMPLETED!  ✅".center(58) + "#")
    print("#" + " " * 58 + "#")
    print("#" * 60)
    print("\n")

if __name__ == '__main__':
    main()
