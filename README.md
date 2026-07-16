# हॉस्टेल मॅनेजमेंट सिस्टीम बॅकएंड (Hostel Management System Backend)

हा Flask वापरून तयार केलेला एक व्यावसायिक बॅकएंड प्रोजेक्ट आहे.

## प्रोजेक्ट सेटअप आणि रन करण्याची माहिती (Setup & Run Guide)

### १. व्हर्च्युअल एन्व्हायरमेंट तयार आणि सुरू करणे:
```bash
# व्हर्च्युअल एन्व्हायरमेंट तयार करा
python -m venv venv

# व्हर्च्युअल एन्व्हायरमेंट सुरू (Activate) करा:
# Windows PowerShell साठी:
.\venv\Scripts\Activate.ps1

# Windows Command Prompt (cmd) साठी:
.\venv\Scripts\activate.bat

# Linux / macOS साठी:
source venv/bin/activate
```

### २. सर्व आवश्यक लायब्ररीज इन्स्टॉल करणे:
```bash
pip install -r requirements.txt
```

### ३. Environment Variables सेटअप करणे:
`.env.example` फाईल कॉपी करून नवीन `.env` फाईल बनवा आणि त्यामध्ये तुमच्या डेटाबेसचे आणि सेक्युरिटीचे कॉन्फिगरेशन लिहा.
```bash
cp .env.example .env
```

### ४. प्रोजेक्ट रन करणे:
```bash
flask run
# किंवा
python run.py
```
सर्व्हर सुरू झाल्यावर तुम्ही ब्राऊझरमध्ये `http://127.0.0.1:5000` वर जाऊन प्रोजेक्ट चालू आहे की नाही हे पाहू शकता.
