# 📍 Your Project Paths - Quick Reference

## Important Paths

### Flutter App (Smart App)
```
C:\Users\Samad\smart_app_samad
├── lib\
│   ├── main.dart
│   ├── screens\
│   │   ├── chatbot_page.dart (NEW)
│   │   ├── home_page.dart
│   │   └── ...
│   └── lab3\ (Reference only - NOT THE ACTUAL BACKEND)
├── pubspec.yaml (Updated)
└── Documentation files (*.md)
```

### Flask Backend (Lab3) - ACTUAL LOCATION
```
C:\Users\Samad\Desktop\Flutter_Fruits\samad_venv\
├── lab3\
│   ├── emsi_chatbot_RAG_flask.py (Main server)
│   ├── chatbot_client.html
│   ├── emsi_chatbot_RAG_fastapi.py
│   ├── chatbot_emsi.py
│   ├── chatbot_emsi_RAG.py
│   ├── debug_rag.txt
│   ├── templates\
│   ├── uploads\
│   └── __pycache__\
└── Scripts\
    ├── activate.bat (Virtual environment)
    └── ...
```

---

## Quick Start Commands

### Terminal 1: Start Ollama
```powershell
ollama serve
```
✓ Runs on port 11434

### Terminal 2: Start Flask Backend
```powershell
cd C:\Users\Samad\Desktop\Flutter_Fruits\samad_venv
.\samad_venv\Scripts\activate
cd lab3
python emsi_chatbot_RAG_flask.py
```
✓ Runs on `http://localhost:5000`

### Terminal 3: Run Flutter App
```powershell
cd C:\Users\Samad\smart_app_samad
flutter run
```
✓ Launches your app

---

## Key Configuration

### API URL (in chatbot_page.dart)
```dart
static const String API_URL = "http://localhost:5000";
```
✓ Points to your Flask backend on Desktop

### Backend File Paths
| File | Location |
|------|----------|
| Flask app | `C:\Users\Samad\Desktop\Flutter_Fruits\samad_venv\lab3\emsi_chatbot_RAG_flask.py` |
| Python venv | `C:\Users\Samad\Desktop\Flutter_Fruits\samad_venv` |
| Ollama | Local on port 11434 |

---

## File Structure Clarification

❌ **NOT HERE** (Reference only):
```
C:\Users\Samad\smart_app_samad\lib\lab3\
```
This is just a copy for reference in your Flutter project.

✅ **ACTUALLY HERE** (Where Flask runs):
```
C:\Users\Samad\Desktop\Flutter_Fruits\samad_venv\lab3\
```
This is where you run `python emsi_chatbot_RAG_flask.py`

---

## Quick Test

### Test Flask API Directly
```powershell
# Make sure Flask is running first!
curl -X POST http://localhost:5000/chat `
  -H "Content-Type: application/json" `
  -d '{
    "message": "Hello",
    "model": "llama3.2:latest",
    "temperature": 0.7,
    "max_tokens": 512,
    "top_k": 40
  }'
```

### Expected Response
```json
{
  "response": "Hello! How can I help you today?"
}
```

---

## Startup Sequence (Order Matters!)

```
1. Start Ollama
   └─> ollama serve (waits for connections)

2. Start Flask Backend
   └─> cd C:\Users\Samad\Desktop\Flutter_Fruits\samad_venv
   └─> .\samad_venv\Scripts\activate
   └─> cd lab3
   └─> python emsi_chatbot_RAG_flask.py (waits on port 5000)

3. Start Flutter App
   └─> cd C:\Users\Samad\smart_app_samad
   └─> flutter run (connects to Flask)
```

If Flask starts before Ollama, it will fail!

---

## Stopping Services (Reverse Order)

```
1. Stop Flutter App
   └─> Press Q or Ctrl+C in terminal

2. Stop Flask Backend
   └─> Press Ctrl+C in PowerShell

3. Stop Ollama
   └─> Press Ctrl+C in PowerShell
```

---

## Troubleshooting Path Reference

### "Connection refused" Error
1. ✓ Ollama running? → `ollama serve` in terminal
2. ✓ Flask running? → `python emsi_chatbot_RAG_flask.py` in correct folder
3. ✓ Correct path? → `C:\Users\Samad\Desktop\Flutter_Fruits\samad_venv\lab3`
4. ✓ Port 5000 free? → `netstat -ano | findstr :5000`

### "No module named flask"
```powershell
cd C:\Users\Samad\Desktop\Flutter_Fruits\samad_venv
.\samad_venv\Scripts\activate
pip list
```
Check if flask, requests, sentence-transformers, faiss-cpu, PyPDF2 are installed.

### Flask Won't Start
```powershell
# Make sure you're in the right directory
cd C:\Users\Samad\Desktop\Flutter_Fruits\samad_venv\lab3
dir  # Should see emsi_chatbot_RAG_flask.py

# Check Python version
python --version  # Should be 3.8+

# Try running directly
python emsi_chatbot_RAG_flask.py
```

---

## Port Reference

| Service | Port | Status |
|---------|------|--------|
| Ollama | 11434 | Local only |
| Flask | 5000 | Local only |
| Flutter App | N/A | Connects to port 5000 |

---

## Environment Variable (if needed)

```powershell
# Check virtual environment is active
echo $env:VIRTUAL_ENV

# Should show:
# C:\Users\Samad\Desktop\Flutter_Fruits\samad_venv
```

---

## File Locations for Reference

### Documentation You Created
Located in: `C:\Users\Samad\smart_app_samad\`
- README_CHATBOT.md (Now updated with correct paths)
- CHATBOT_QUICK_START.md (Now updated with correct paths)
- CHATBOT_SETUP_GUIDE.md (Now updated with correct paths)
- And 5 others...

### Backend You're Using
Located in: `C:\Users\Samad\Desktop\Flutter_Fruits\samad_venv\lab3\`
- emsi_chatbot_RAG_flask.py (Main Flask app)
- All supporting files

### Flutter App
Located in: `C:\Users\Samad\smart_app_samad\`
- main.dart
- chatbot_page.dart
- All other files

---

## Remember!

✅ All documentation has been updated with correct paths
✅ API_URL in code already points to localhost:5000
✅ Everything should work as documented
✅ Just follow the quick start guide!

---

**Last Updated**: December 13, 2025  
**Status**: ✅ Paths Verified and Updated
