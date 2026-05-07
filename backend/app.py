from flask import Flask
from flask_cors import CORS
import redis

app = Flask(__name__)
CORS(app)

# Connect to Redis container
redis_db = redis.Redis(
    host='redis',
    port=6379,
    decode_responses=True
)

@app.route('/')
def home():

    try:
        visits = redis_db.incr('counter')

        return f"""
        <h2>Backend API Connected Successfully!</h2>
        <p>Total Visits: {visits}</p>
        <p>Multi-Tier Docker Application Running Successfully</p>
        """

    except Exception as e:
        return f"Redis connection error: {str(e)}"


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)