import unittest
from joke_generator import JokeGenerator
import time

class TestJokeGenerator(unittest.TestCase):
    """
    Unit tests for JokeGenerator class.
    """
    
    @classmethod
    def setUpClass(cls):
        """Set up test fixtures."""
        cls.generator = JokeGenerator(timeout=10)
    
    def test_jokeapi_joke(self):
        """Test getting a joke from JokeAPI."""
        joke = self.generator.get_joke_from_jokeapi()
        self.assertIsNotNone(joke)
        self.assertEqual(joke['source'], 'JokeAPI')
        self.assertIn('joke', joke)
        print(f"✅ JokeAPI Test Passed: {joke['joke'][:50]}...")
    
    def test_dad_joke(self):
        """Test getting a dad joke."""
        joke = self.generator.get_dad_joke()
        self.assertIsNotNone(joke)
        self.assertEqual(joke['source'], 'icanhazdadjoke')
        self.assertIn('joke', joke)
        print(f"✅ Dad Joke Test Passed: {joke['joke'][:50]}...")
    
    def test_official_joke_api(self):
        """Test getting a joke from Official Joke API."""
        joke = self.generator.get_official_joke_api()
        self.assertIsNotNone(joke)
        self.assertEqual(joke['source'], 'Official Joke API')
        self.assertIn('joke', joke)
        print(f"✅ Official API Test Passed: {joke['joke'][:50]}...")
    
    def test_random_joke(self):
        """Test getting a random joke."""
        joke = self.generator.get_random_joke()
        self.assertIsNotNone(joke)
        self.assertIn('source', joke)
        self.assertIn('joke', joke)
        print(f"✅ Random Joke Test Passed from {joke['source']}")
    
    def test_programming_joke(self):
        """Test getting a programming joke."""
        joke = self.generator.get_programming_joke()
        self.assertIsNotNone(joke)
        self.assertEqual(joke['source'], 'JokeAPI')
        self.assertEqual(joke['category'], 'programming')
        print(f"✅ Programming Joke Test Passed")
    
    def test_multiple_jokes(self):
        """Test getting multiple jokes."""
        jokes = self.generator.get_multiple_jokes(count=3)
        self.assertIsNotNone(jokes)
        self.assertEqual(len(jokes), 3)
        for joke in jokes:
            self.assertIn('joke', joke)
        print(f"✅ Multiple Jokes Test Passed: Got {len(jokes)} jokes")
    
    def test_specific_source_jokeapi(self):
        """Test getting joke from specific source (JokeAPI)."""
        joke = self.generator.get_random_joke(source='jokeapi')
        self.assertIsNotNone(joke)
        self.assertEqual(joke['source'], 'JokeAPI')
        print(f"✅ Specific Source (JokeAPI) Test Passed")
    
    def test_specific_source_dadjoke(self):
        """Test getting joke from specific source (Dad Jokes)."""
        joke = self.generator.get_random_joke(source='dadjoke')
        self.assertIsNotNone(joke)
        self.assertEqual(joke['source'], 'icanhazdadjoke')
        print(f"✅ Specific Source (Dad Jokes) Test Passed")
    
    def test_specific_source_official(self):
        """Test getting joke from specific source (Official API)."""
        joke = self.generator.get_random_joke(source='official')
        self.assertIsNotNone(joke)
        self.assertEqual(joke['source'], 'Official Joke API')
        print(f"✅ Specific Source (Official) Test Passed")
    
    def test_invalid_source(self):
        """Test handling of invalid source."""
        joke = self.generator.get_random_joke(source='invalid')
        self.assertIsNone(joke)
        print(f"✅ Invalid Source Test Passed: Correctly returned None")
    
    def test_joke_has_content(self):
        """Test that jokes have actual content."""
        joke = self.generator.get_random_joke()
        self.assertIsNotNone(joke['joke'])
        self.assertGreater(len(joke['joke']), 0)
        print(f"✅ Joke Content Test Passed")
    
    def test_multiple_jokes_different(self):
        """Test that multiple jokes are different."""
        jokes = self.generator.get_multiple_jokes(count=5)
        joke_texts = [j['joke'] for j in jokes]
        unique_jokes = len(set(joke_texts))
        # Should have at least some variety
        self.assertGreater(unique_jokes, 1)
        print(f"✅ Variety Test Passed: Got {unique_jokes} unique jokes out of {len(jokes)}")

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🎭 Running Joke Generator Tests")
    print("="*60 + "\n")
    
    unittest.main(verbosity=2, exit=False)
    
    print("\n" + "="*60)
    print("✅ All Tests Completed!")
    print("="*60 + "\n")
