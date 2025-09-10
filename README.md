# Flask + OpenAI Chat Microservice


## 1) Setup
python -m venv .venv
. .venv/bin/activate # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt


# put your key in .env
cp .env.example .env
# edit .env and set OPENAI_API_KEY=...


## 2) Run
python app.py
# service runs at http://localhost:5000


## 3) Test with curl
curl -X POST http://localhost:5000/chat \
-H "Content-Type: application/json" \
-d '{"message":"Write a haiku about Flask."}'


## 4) Postman
- Method: POST
- URL: http://localhost:5000/chat
- Body: raw JSON, e.g.
{
"message": "Explain decorators in Python in 2 sentences.",
"temperature": 0.3,
"max_tokens": 256
}


## Notes
- Change the model by setting `OPENAI_MODEL` in `.env`.
- Add auth to your Flask app before exposing it publicly.
- Handle rate limits and retries for production use.