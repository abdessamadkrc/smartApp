# 🔧 ChatBot Debugging Guide

## Issue: Chatbot Doesn't Respond to Messages

### Quick Checklist

- [ ] **Ollama running?** Port 11434
  ```powershell
  netstat -ano | findstr 11434
  ```
  Should show a process listening

- [ ] **Flask running?** Port 5000
  ```powershell
  netstat -ano | findstr 5000
  ```
  Should show a process listening

- [ ] **Test Flask API manually**
  ```powershell
  $body = '{"message":"Hello","model":"llama3.2:latest","temperature":0.7,"max_tokens":512,"top_k":40}'
  Invoke-WebRequest -Uri "http://localhost:5000/chat" -Method POST -Headers @{"Content-Type"="application/json"} -Body $body -UseBasicParsing
  ```
  Should return JSON with `"response": "..."`

---

## Step-by-Step Troubleshooting

### Step 1: Verify Backend Services

**Check Ollama:**
```powershell
curl http://localhost:11434/api/tags
```
✅ Should return JSON with models list

**Check Flask:**
```powershell
curl http://localhost:5000/
```
✅ Should respond (might show "Method not allowed" - that's OK)

### Step 2: Check Flutter Console Logs

When you run `flutter run`, look for:
```
[DEBUG] Sending message to: http://localhost:5000/chat
[DEBUG] Message: Your test message
[DEBUG] Response status: 200
[DEBUG] Response body: {"response":"..."}
```

### Step 3: Test Complete Flow

1. **Open Flutter app**
   ```powershell
   cd C:\Users\Samad\smart_app_samad
   flutter run
   ```

2. **Navigate to ChatBot** (drawer → "Emsi CHATBOT")

3. **Send test message** in app

4. **Check output** in terminal for debug logs

---

## Common Error Messages & Solutions

### Error: "Connection refused"

**Cause**: Flask not running

**Solution**:
```powershell
cd C:\Users\Samad\Desktop\Flutter_Fruits\samad_venv
.\samad_venv\Scripts\activate
cd lab3
python emsi_chatbot_RAG_flask.py
```

**Check**:
```powershell
netstat -ano | findstr 5000
```

---

### Error: "Request took too long (>120 seconds)"

**Cause**: Ollama not responding or very slow

**Solutions**:
1. Check Ollama is running
   ```powershell
   curl http://localhost:11434/api/tags
   ```

2. Try with shorter max_tokens in settings (512 instead of 2048)

3. Try with faster model: `mistral:latest` (smaller than llama3.2)

4. Check if Ollama is loading model:
   ```powershell
   # On Windows, check Task Manager → Ollama process
   # Should show high CPU/memory if processing
   ```

---

### Error: "Failed to get response: 500"

**Cause**: Flask server error

**Solution**: Check Flask console for error message:
- Look for Python traceback
- Common issues:
  - Ollama not responding
  - Model not found
  - FAISS indexing error

**Debug**: Test Flask directly:
```powershell
$body = '{"message":"test","model":"llama3.2:latest","temperature":0.7,"max_tokens":512,"top_k":40}'
Invoke-WebRequest -Uri "http://localhost:5000/chat" -Method POST -Headers @{"Content-Type"="application/json"} -Body $body -UseBasicParsing
```

---

### Error: "No response received"

**Cause**: API returned 200 but missing "response" field

**Solution**: Check Flask response format:
```powershell
$body = '{"message":"Hello","model":"llama3.2:latest"}'
$response = Invoke-WebRequest -Uri "http://localhost:5000/chat" -Method POST -Headers @{"Content-Type"="application/json"} -Body $body -UseBasicParsing
$response.Content
```

Should include: `"response": "..."`

---

## Debug Logs Locations

### Flutter Console (when running `flutter run`)
Look for lines starting with `[DEBUG]`:
```
[DEBUG] Sending message to: http://localhost:5000/chat
[DEBUG] Message: Hello
[DEBUG] Payload: {"message":"Hello",...}
[DEBUG] Response status: 200
[DEBUG] Response body: {"response":"..."}
```

### Flask Terminal
Look for:
```
127.0.0.1 - - [13/Dec/2025 11:04:43] "POST /chat HTTP/1.1" 200 -
```

### Ollama Logs
Look for model loading:
```
pulling manifest
...
success
```

---

## Port Checking Commands

### Find what's using port 5000 (Flask)
```powershell
netstat -ano | findstr 5000
```
Returns: `PID` (Process ID)

Kill it (if stuck):
```powershell
taskkill /PID <number> /F
```

### Find what's using port 11434 (Ollama)
```powershell
netstat -ano | findstr 11434
```

---

## Manual API Testing

### Test 1: Basic Chat
```powershell
$body = '{"message":"Hello","model":"llama3.2:latest","temperature":0.7,"max_tokens":512,"top_k":40}'
Invoke-WebRequest -Uri "http://localhost:5000/chat" -Method POST `
  -Headers @{"Content-Type"="application/json"} `
  -Body $body -UseBasicParsing | Select-Object -ExpandProperty Content
```

**Expected**:
```json
{
  "response": "Hello! How can I help you today?"
}
```

### Test 2: Long Message
```powershell
$body = '{"message":"Tell me a story about a dragon in 2 sentences","model":"llama3.2:latest","temperature":0.7,"max_tokens":256,"top_k":40}'
Invoke-WebRequest -Uri "http://localhost:5000/chat" -Method POST `
  -Headers @{"Content-Type"="application/json"} `
  -Body $body -UseBasicParsing | Select-Object -ExpandProperty Content
```

### Test 3: Check Response Time
```powershell
$start = Get-Date
$body = '{"message":"Hi","model":"llama3.2:latest","temperature":0.7,"max_tokens":128,"top_k":40}'
Invoke-WebRequest -Uri "http://localhost:5000/chat" -Method POST `
  -Headers @{"Content-Type"="application/json"} `
  -Body $body -UseBasicParsing > $null
$duration = (Get-Date) - $start
Write-Host "Response time: $($duration.TotalSeconds) seconds"
```

---

## Startup Checklist (Correct Order!)

```
1. Start Ollama
   └─ ollama serve
   └─ Wait until "Listening on 127.0.0.1:11434"

2. Start Flask
   └─ cd C:\Users\Samad\Desktop\Flutter_Fruits\samad_venv
   └─ .\samad_venv\Scripts\activate
   └─ cd lab3
   └─ python emsi_chatbot_RAG_flask.py
   └─ Wait until "Running on http://127.0.0.1:5000"

3. Run Flutter
   └─ cd C:\Users\Samad\smart_app_samad
   └─ flutter run
   └─ Wait for app to launch

4. Test
   └─ Open app
   └─ Go to drawer → "Emsi CHATBOT"
   └─ Send message
   └─ Wait for response
```

---

## Network Configuration

### If Using Physical Device

**Change API URL in code:**
```dart
// Find your PC IP
ipconfig  // Look for "IPv4 Address"

// Update in chatbot_page.dart
static const String API_URL = "http://YOUR_IP:5000";
// Example: "http://192.168.1.100:5000"
```

**Allow firewall**:
- Windows Defender Firewall
- Allow Python (Flask) through firewall
- Port 5000 should be accessible from device

---

## Performance Tuning

### Response Too Slow?

**Option 1: Reduce max_tokens**
- Settings → Max Tokens: 256 (instead of 512)

**Option 2: Use faster model**
- Settings → Model: `mistral:latest`
- Download: `ollama pull mistral`

**Option 3: Reduce temp/top_k**
- Settings → Temperature: 0.5
- Settings → Top-K: 20

### Response Too Short?

- Settings → Max Tokens: 1024 or 2048

### Response Too Random?

- Settings → Temperature: 0.2 (more consistent)

---

## If Everything Fails

### Complete Reset

```powershell
# Kill all Python processes
taskkill /F /IM python.exe

# Kill all Ollama processes
taskkill /F /IM ollama.exe

# Wait 5 seconds
Start-Sleep -Seconds 5

# Start fresh
ollama serve
# Then in new terminal
cd C:\Users\Samad\Desktop\Flutter_Fruits\samad_venv
.\samad_venv\Scripts\activate
cd lab3
python emsi_chatbot_RAG_flask.py

# Then in new terminal
cd C:\Users\Samad\smart_app_samad
flutter run
```

---

## Enhanced Error Messages

The updated chatbot_page.dart now provides better error messages:

- **Shows HTTP status code** if API returns error
- **Shows timeout errors** with 120-second limit
- **Shows connection errors** with helpful troubleshooting
- **Copy button** in error dialog to copy full error

When you see an error in the app, it will now clearly say:
- What went wrong
- What to check
- Where each service should be running

---

## Getting Help

When reporting issues, provide:

1. **Error message** from app (take screenshot)
2. **Flask console output** (last 10 lines)
3. **Flutter debug output** (last 20 lines with [DEBUG])
4. **Port status** from:
   ```powershell
   netstat -ano | findstr 5000
   netstat -ano | findstr 11434
   ```

This will help diagnose the issue quickly!

---

**Status**: ✅ Debugging tools added to chatbot_page.dart

Now when you send a message, you'll see detailed logs and better error messages! 📊
