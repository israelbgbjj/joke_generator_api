import requests
import json
import random
from typing import Dict, List, Optional
import time

class JokeGenerator:
    """
    A versatile joke generator that uses multiple external APIs:
    - JokeAPI (https://jokeapi.dev)
    - Dad Jokes API (https://icanhazdadjoke.com)
    - Official Joke API (https://official-joke-api.appspot.com)
    """
    
    def __init__(self, timeout: int = 5):
        """Initialize the joke generator with timeout setting."""
        self.timeout = timeout
        self.jokes_cache = []
        
    def get_joke_from_jokeapi(self, category: Optional[str] = None, safe_mode: bool = True) -> Optional[Dict]:
        """
        Fetch a joke from JokeAPI (https://jokeapi.dev)
        
        Args:
            category: Optional category (general, knock-knock, programming, misc, dark, pun, spooky, christmas)
            safe_mode: If True, filters out explicit content
            
        Returns:
            Dictionary with joke data or None if request fails
        """
        try:
            base_url = "https://v2.jokeapi.dev/joke"
            
            if category:
                url = f"{base_url}/{category}"
            else:
                url = f"{base_url}/Any"
            
            params = {
                "format": "json",
                "safe-mode": safe_mode
            }
            
            response = requests.get(url, params=params, timeout=self.timeout)
            response.raise_for_status()
            
            data = response.json()
            
            if data.get("error"):
                return None
            
            if data.get("type") == "twopart":
                joke_text = f"{data.get('setup')}\n\n{data.get('delivery')}"
            else:
                joke_text = data.get("joke")
            
            return {
                "source": "JokeAPI",
                "joke": joke_text,
                "category": data.get("category"),
                "type": data.get("type"),
                "flags": data.get("flags", {})
            }
            
        except requests.exceptions.RequestException as e:
            print(f"❌ Error fetching from JokeAPI: {e}")
            return None
    
    def get_dad_joke(self) -> Optional[Dict]:
        """
        Fetch a classic dad joke from icanhazdadjoke.com
        
        Returns:
            Dictionary with joke data or None if request fails
        """
        try:
            url = "https://icanhazdadjoke.com/"
            headers = {"Accept": "application/json"}
            
            response = requests.get(url, headers=headers, timeout=self.timeout)
            response.raise_for_status()
            
            data = response.json()
            
            return {
                "source": "icanhazdadjoke",
                "joke": data.get("joke"),
                "id": data.get("joke_id"),
                "rating": "Dad Joke"
            }
            
        except requests.exceptions.RequestException as e:
            print(f"❌ Error fetching Dad Joke: {e}")
            return None
    
    def get_official_joke_api(self) -> Optional[Dict]:
        """
        Fetch a joke from Official Joke API
        
        Returns:
            Dictionary with joke data or None if request fails
        """
        try:
            url = "https://official-joke-api.appspot.com/random_joke"
            
            response = requests.get(url, timeout=self.timeout)
            response.raise_for_status()
            
            data = response.json()
            
            joke_text = f"{data.get('setup')}\n\n{data.get('punchline')}"
            
            return {
                "source": "Official Joke API",
                "joke": joke_text,
                "type": data.get("type"),
                "id": data.get("id")
            }
            
        except requests.exceptions.RequestException as e:
            print(f"❌ Error fetching from Official Joke API: {e}")
            return None
    
    def get_random_joke(self, source: Optional[str] = None) -> Optional[Dict]:
        """
        Get a random joke from any available source.
        
        Args:
            source: Specific source ('jokeapi', 'dadjoke', 'official') or None for random
            
        Returns:
            Dictionary with joke data or None if all requests fail
        """
        if source:
            source = source.lower()
            if source == "jokeapi":
                return self.get_joke_from_jokeapi()
            elif source == "dadjoke":
                return self.get_dad_joke()
            elif source == "official":
                return self.get_official_joke_api()
            else:
                print(f"❌ Unknown source: {source}")
                return None
        else:
            # Random source
            sources = [self.get_joke_from_jokeapi, self.get_dad_joke, self.get_official_joke_api]
            random.shuffle(sources)
            
            for source_func in sources:
                joke = source_func()
                if joke:
                    return joke
            
            return None
    
    def get_joke_by_category(self, category: str) -> Optional[Dict]:
        """
        Get a joke by specific category (JokeAPI only).
        
        Args:
            category: One of: general, knock-knock, programming, misc, dark, pun, spooky, christmas
            
        Returns:
            Dictionary with joke data or None if request fails
        """
        return self.get_joke_from_jokeapi(category=category, safe_mode=False)
    
    def get_multiple_jokes(self, count: int = 5, source: Optional[str] = None) -> List[Dict]:
        """
        Get multiple jokes at once.
        
        Args:
            count: Number of jokes to fetch
            source: Specific source or None for random
            
        Returns:
            List of joke dictionaries
        """
        jokes = []
        for i in range(count):
            joke = self.get_random_joke(source=source)
            if joke:
                jokes.append(joke)
            # Small delay to avoid rate limiting
            if i < count - 1:
                time.sleep(0.3)
        
        return jokes
    
    def get_programming_joke(self) -> Optional[Dict]:
        """
        Get a programming-related joke.
        
        Returns:
            Dictionary with joke data or None if request fails
        """
        return self.get_joke_from_jokeapi(category="programming", safe_mode=True)
    
    def get_dark_joke(self) -> Optional[Dict]:
        """
        Get a dark/edgy joke (Warning: may contain mature content).
        
        Returns:
            Dictionary with joke data or None if request fails
        """
        return self.get_joke_from_jokeapi(category="dark", safe_mode=False)
    
    def print_joke(self, joke: Dict) -> None:
        """
        Pretty print a joke with formatting.
        
        Args:
            joke: Dictionary containing joke data
        """
        if not joke:
            print("❌ No joke to display")
            return
        
        print("\n" + "="*60)
        print(f"🎭 Joke from {joke.get('source', 'Unknown')}")
        print("="*60)
        print(f"\n{joke.get('joke', 'N/A')}\n")
        
        if joke.get('category'):
            print(f"📂 Category: {joke.get('category')}")
        if joke.get('type'):
            print(f"📝 Type: {joke.get('type')}")
        print("="*60 + "\n")


def main():
    """Main function demonstrating the joke generator."""
    print("🎯 Welcome to the Random Joke Generator!\n")
    
    generator = JokeGenerator()
    
    # Example 1: Random joke from any source
    print("\n📌 Example 1: Random Joke\n")
    joke = generator.get_random_joke()
    generator.print_joke(joke)
    
    # Example 2: Dad Joke
    print("\n📌 Example 2: Dad Joke\n")
    dad_joke = generator.get_dad_joke()
    generator.print_joke(dad_joke)
    
    # Example 3: Programming Joke
    print("\n📌 Example 3: Programming Joke\n")
    prog_joke = generator.get_programming_joke()
    generator.print_joke(prog_joke)
    
    # Example 4: Multiple Jokes
    print("\n📌 Example 4: Get 3 Random Jokes\n")
    jokes = generator.get_multiple_jokes(count=3)
    for i, joke in enumerate(jokes, 1):
        print(f"\n--- Joke {i} ---")
        generator.print_joke(joke)
    
    # Example 5: Specific Source
    print("\n📌 Example 5: Joke from Official API\n")
    official_joke = generator.get_official_joke_api()
    generator.print_joke(official_joke)


if __name__ == "__main__":
    main()
