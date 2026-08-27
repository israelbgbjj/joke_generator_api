# 🎭 Random Joke Generator API

A Python application that generates random jokes using multiple external APIs. Includes both a command-line interface and a full-featured REST API built with Flask.

## 🌟 Features

- **Multiple Joke Sources**:
  - 🎪 JokeAPI (https://jokeapi.dev)
  - 😂 Dad Jokes (https://icanhazdadjoke.com)
  - 🎯 Official Joke API (https://official-joke-api.appspot.com)

- **Flexible Categories**:
  - General
  - Programming
  - Dark/Edgy
  - Knock-Knock
  - Puns
  - Spooky
  - Christmas
  - Miscellaneous

- **Multiple Formats**:
  - Single joke generation
  - Batch jokes (up to 20 at once)
  - Specific source selection
  - Category-based filtering

- **Web API Features**:
  - RESTful endpoints
  - Joke history tracking
  - Usage statistics
  - Error handling
  - JSON responses

## 📦 Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/joke_generator_api.git
cd joke_generator_api
```

2. Create a virtual environment (optional but recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## 🚀 Usage

### Command Line Interface

```bash
python joke_generator.py
```

This will:
1. Fetch a random joke from any source
2. Fetch a classic dad joke
3. Fetch a programming joke
4. Fetch 3 random jokes
5. Fetch from Official API

### Web API

Start the Flask server:
```bash
python joke_generator_web.py
```

The server will run on `http://localhost:5000`

## 📡 API Endpoints

### Get Random Joke
```bash
GET /joke
```

**Response:**
```json
{
  "success": true,
  "data": {
    "source": "JokeAPI",
    "joke": "Why do programmers prefer dark mode? Because light attracts bugs!",
    "category": "programming",
    "type": "single"
  }
}
```

### Get Dad Joke
```bash
GET /joke/dadjoke
```

### Get Programming Joke
```bash
GET /joke/programming
```

### Get Dark Joke
```bash
GET /joke/dark
```

⚠️ **Warning**: May contain mature content

### Get Joke by Category
```bash
GET /joke/category/<category>
```

**Valid Categories:**
- `general`
- `knock-knock`
- `programming`
- `misc`
- `dark`
- `pun`
- `spooky`
- `christmas`

**Example:**
```bash
curl http://localhost:5000/joke/category/programming
```

### Get Multiple Jokes
```bash
GET /jokes/<count>
```

**Parameters:**
- `count`: Number of jokes (1-20)

**Example:**
```bash
curl http://localhost:5000/jokes/5
```

### Get Joke from Specific Source
```bash
GET /source/<source>
```

**Valid Sources:**
- `jokeapi`
- `dadjoke`
- `official`

**Example:**
```bash
curl http://localhost:5000/source/dadjoke
```

### Get Joke History
```bash
GET /history?limit=10
```

### Clear Joke History
```bash
DELETE /history
```

### Get Statistics
```bash
GET /stats
```

**Response:**
```json
{
  "success": true,
  "total_jokes_fetched": 25,
  "by_source": {
    "JokeAPI": 10,
    "icanhazdadjoke": 8,
    "Official Joke API": 7
  },
  "by_category": {
    "programming": 5,
    "general": 3,
    "dark": 2
  }
}
```

## 💻 Python Usage Examples

### Basic Usage
```python
from joke_generator import JokeGenerator

generator = JokeGenerator()

# Get a random joke
joke = generator.get_random_joke()
generator.print_joke(joke)
```

### Get Specific Types
```python
# Dad joke
dad_joke = generator.get_dad_joke()

# Programming joke
prog_joke = generator.get_programming_joke()

# Dark joke
dark_joke = generator.get_dark_joke()
```

### Get Multiple Jokes
```python
jokes = generator.get_multiple_jokes(count=5)
for joke in jokes:
    generator.print_joke(joke)
```

### Get by Category
```python
joke = generator.get_joke_by_category('knock-knock')
generator.print_joke(joke)
```

### Get from Specific Source
```python
joke = generator.get_random_joke(source='dadjoke')
joke = generator.get_random_joke(source='jokeapi')
joke = generator.get_random_joke(source='official')
```

## 🔧 Configuration

You can customize the generator:

```python
# Set custom timeout for API requests
generator = JokeGenerator(timeout=10)  # Default is 5 seconds
```

## 📊 API Sources Comparison

| Feature | JokeAPI | Dad Jokes | Official API |
|---------|---------|-----------|---------------|
| Categories | ✅ Multiple | ❌ None | ✅ Limited |
| Safe Mode | ✅ Yes | ✅ All Safe | ✅ Yes |
| Two-part Jokes | ✅ Yes | ❌ No | ✅ Yes |
| Rate Limit | 🟢 High | 🟢 High | 🟢 High |
| Consistency | 🟢 Excellent | 🟢 Good | 🟡 Fair |

## 🚨 Error Handling

The application gracefully handles:
- Network timeouts
- API failures
- Invalid parameters
- Rate limiting
- Malformed responses

## 📝 License

MIT License - Feel free to use this in your projects!

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📧 Support

For issues and questions, please open an issue on GitHub.

## 🎯 Roadmap

- [ ] Add database persistence for jokes
- [ ] Implement joke caching
- [ ] Add authentication for API
- [ ] Create web UI dashboard
- [ ] Add more joke sources
- [ ] Implement user preferences
- [ ] Add Docker support
- [ ] Create mobile app

## 🙏 Acknowledgments

- JokeAPI (https://jokeapi.dev)
- icanhazdadjoke (https://icanhazdadjoke.com)
- Official Joke API (https://official-joke-api.appspot.com)

---

**Made with ❤️ by your coding buddy**
