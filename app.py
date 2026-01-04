import os
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastmcp import Client
from google import genai

app = FastAPI()
os.environ["GEMINI_API_KEY"] = "YOUR_API_KEY"

# Simple HTML Chat UI
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head><title>MCP Bank Chat</title></head>
<body>
    <h2>🏦 Gemini Banking Portal</h2>
    <div id="chat" style="border:1px solid #ccc; height:300px; overflow-y:scroll; padding:10px;"></div>
    <input type="text" id="msg" placeholder="Ask about your balance or mortgage..." style="width:80%">
    <button onclick="send()">Send</button>
    <script>
        async def send() {
            const msg = document.getElementById('msg').value;
            const res = await fetch('/chat', {method: 'POST', body: JSON.stringify({prompt: msg})});
            const data = await res.json();
            document.getElementById('chat').innerHTML += `<p><b>You:</b> ${msg}</p><p><b>AI:</b> ${data.reply}</p>`;
        }
    </script>
</body>
</html>
"""

@app.get("/", response_class=HTMLResponse)
async def home():
    return HTML_TEMPLATE

@app.post("/chat")
async def chat(request: Request):
    body = await request.json()
    prompt = body.get("prompt")
    
    # Launch MCP Server as a subprocess and talk to Gemini
    async with Client("python banking_server.py") as mcp_client:
        gemini = genai.Client()
        response = await gemini.aio.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt,
            config=genai.types.GenerateContentConfig(tools=[mcp_client.session])
        )
        return {"reply": response.text}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)