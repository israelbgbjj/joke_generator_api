from flask import Flask, jsonify, request
import requests
import json
from joke_generator import JokeGenerator

app = Flask(__name__)
generator = JokeGenerator()

# Store some joke history
joke_history = []

@app.route('/', methods=['GET'])
def home():
    """
    Home endpoint with API documentation.
    """
    return jsonify({
        "title": "🎭 Random Joke Generator API",
        "version": "1.0.0",
        "description": "Get random jokes from multiple external APIs",
        "endpoints": {
            "GET /joke": "Get a random joke from any source",
            "GET /joke/dadjoke": "Get a classic dad joke",
            "GET /joke/programming": "Get a programming-related joke",
            "GET /joke/dark": "Get a dark/edgy joke",
            "GET /joke/category/<category>": "Get a joke by category",
            "GET /jokes/<count>": "Get multiple jokes",
            "GET /source/<source>": "Get joke from specific source (jokeapi, dadjoke, official)",
            "GET /history": "Get joke history",
            "DELETE /history": "Clear joke history"
        },
        "categories": [
            "general", "knock-knock", "programming", 
            "misc", "dark", "pun", "spooky", "christmas"
        ]
    })

@app.route('/joke', methods=['GET'])
def get_joke():
    """
    Get a random joke from any source.
    """
    joke = generator.get_random_joke()
    
    if joke:
        joke_history.append(joke)
        return jsonify({
            "success": True,
            "data": joke
        })
    else:
        return jsonify({
            "success": False,
            "error": "Failed to fetch joke"
        }), 500

@app.route('/joke/dadjoke', methods=['GET'])
def get_dad_joke():
    """
    Get a classic dad joke.
    """
    joke = generator.get_dad_joke()
    
    if joke:
        joke_history.append(joke)
        return jsonify({
            "success": True,
            "data": joke
        })
    else:
        return jsonify({
            "success": False,
            "error": "Failed to fetch dad joke"
        }), 500

@app.route('/joke/programming', methods=['GET'])
def get_programming_joke():
    """
    Get a programming-related joke.
    """
    joke = generator.get_programming_joke()
    
    if joke:
        joke_history.append(joke)
        return jsonify({
            "success": True,
            "data": joke
        })
    else:
        return jsonify({
            "success": False,
            "error": "Failed to fetch programming joke"
        }), 500

@app.route('/joke/dark', methods=['GET'])
def get_dark_joke():
    """
    Get a dark/edgy joke (mature content warning).
    """
    joke = generator.get_dark_joke()
    
    if joke:
        joke_history.append(joke)
        return jsonify({
            "success": True,
            "data": joke,
            "warning": "This joke may contain mature content"
        })
    else:
        return jsonify({
            "success": False,
            "error": "Failed to fetch dark joke"
        }), 500

@app.route('/joke/category/<category>', methods=['GET'])
def get_joke_by_category(category):
    """
    Get a joke by specific category.
    """
    valid_categories = [
        "general", "knock-knock", "programming", 
        "misc", "dark", "pun", "spooky", "christmas"
    ]
    
    if category not in valid_categories:
        return jsonify({
            "success": False,
            "error": f"Invalid category. Valid options: {', '.join(valid_categories)}"
        }), 400
    
    joke = generator.get_joke_by_category(category)
    
    if joke:
        joke_history.append(joke)
        return jsonify({
            "success": True,
            "data": joke
        })
    else:
        return jsonify({
            "success": False,
            "error": f"Failed to fetch joke from category: {category}"
        }), 500

@app.route('/jokes/<int:count>', methods=['GET'])
def get_multiple_jokes(count):
    """
    Get multiple jokes at once.
    """
    if count < 1 or count > 20:
        return jsonify({
            "success": False,
            "error": "Count must be between 1 and 20"
        }), 400
    
    jokes = generator.get_multiple_jokes(count=count)
    
    if jokes:
        joke_history.extend(jokes)
        return jsonify({
            "success": True,
            "count": len(jokes),
            "data": jokes
        })
    else:
        return jsonify({
            "success": False,
            "error": "Failed to fetch jokes"
        }), 500

@app.route('/source/<source>', methods=['GET'])
def get_joke_from_source(source):
    """
    Get a joke from a specific source.
    Valid sources: jokeapi, dadjoke, official
    """
    valid_sources = ["jokeapi", "dadjoke", "official"]
    
    if source.lower() not in valid_sources:
        return jsonify({
            "success": False,
            "error": f"Invalid source. Valid options: {', '.join(valid_sources)}"
        }), 400
    
    joke = generator.get_random_joke(source=source)
    
    if joke:
        joke_history.append(joke)
        return jsonify({
            "success": True,
            "data": joke
        })
    else:
        return jsonify({
            "success": False,
            "error": f"Failed to fetch joke from source: {source}"
        }), 500

@app.route('/history', methods=['GET'])
def get_history():
    """
    Get the history of jokes fetched in this session.
    """
    limit = request.args.get('limit', default=10, type=int)
    return jsonify({
        "success": True,
        "total": len(joke_history),
        "recent": joke_history[-limit:]
    })

@app.route('/history', methods=['DELETE'])
def clear_history():
    """
    Clear the joke history.
    """
    global joke_history
    count = len(joke_history)
    joke_history = []
    return jsonify({
        "success": True,
        "message": f"Cleared {count} jokes from history"
    })

@app.route('/stats', methods=['GET'])
def get_stats():
    """
    Get statistics about API usage.
    """
    sources = {}
    categories = {}
    
    for joke in joke_history:
        source = joke.get('source', 'Unknown')
        category = joke.get('category', 'N/A')
        
        sources[source] = sources.get(source, 0) + 1
        if category != 'N/A':
            categories[category] = categories.get(category, 0) + 1
    
    return jsonify({
        "success": True,
        "total_jokes_fetched": len(joke_history),
        "by_source": sources,
        "by_category": categories
    })

@app.errorhandler(404)
def not_found(error):
    """
    Handle 404 errors.
    """
    return jsonify({
        "success": False,
        "error": "Endpoint not found",
        "message": "Check the available endpoints at GET /"
    }), 404

@app.errorhandler(500)
def server_error(error):
    """
    Handle 500 errors.
    """
    return jsonify({
        "success": False,
        "error": "Internal server error",
        "message": str(error)
    }), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
