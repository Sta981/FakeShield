# 🩺 FraudSurgeon — WhatsApp Fraud Detection Bot

Forward any suspicious WhatsApp message to this bot and it will analyze it for scam patterns in real-time.

---

## 📁 Project Structure

```
fraud_surgeon/
├── app.py              ← Flask webhook (main entry)
├── fraud_detector.py   ← NLP fraud analysis engine
├── requirements.txt    ← Dependencies
└── README.md
```

---

## ⚙️ Setup — Step by Step

### Step 1: Install dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Create Twilio account
1. Go to → https://www.twilio.com/try-twilio
2. Sign up (free, no credit card needed for sandbox)
3. Go to → **Messaging → Try it out → Send a WhatsApp message**
4. You'll see a sandbox number like `+1 415 523 8886`
5. Follow instructions to join sandbox (send a WhatsApp message to that number with a join code)

### Step 3: Install & run ngrok
ngrok exposes your localhost to the internet so Twilio can reach it.

```bash
# Download ngrok from https://ngrok.com/download
# Then run:
ngrok http 5000
```

You'll get a URL like: `https://abc123.ngrok.io`

### Step 4: Set Twilio webhook
1. In Twilio console → Messaging → Sandbox Settings
2. Set **"When a message comes in"** to:
   ```
   https://abc123.ngrok.io/webhook
   ```
   (replace with your actual ngrok URL)
3. Method: POST
4. Click Save

### Step 5: Run Flask
```bash
python app.py
```

### Step 6: Test!
Send any suspicious message to your Twilio sandbox WhatsApp number.

---

## 🧪 Test Messages (Try These)

**Scam message:**
```
Congratulations! You have won Rs 50,000 in lucky draw. 
Click this link to claim: bit.ly/win-prize. Offer expires in 24 hours. Send your CNIC immediately.
```

**Job scam:**
```
Part time job available. Work from home. Earn Rs 2000 daily. No experience needed. 
Send your bank account number for registration. 100% genuine.
```

**Safe message:**
```
Hey are you coming to university tomorrow? Let me know.
```

---

## 🔬 How Detection Works

The bot uses **rule-based NLP** — pattern matching across 8 fraud categories:

| Category | Examples |
|---|---|
| Prize / Lottery Lure | "You won", "lucky draw", "inaam" |
| Money / Earning Bait | "Earn daily", "ghar baithe paise" |
| Urgency Pressure | "Act now", "24 hours", "jaldi karo" |
| Suspicious Links | bit.ly, tinyurl, shortened URLs |
| Personal Info Harvesting | CNIC, OTP, bank account, ATM PIN |
| Job Scam | "Work from home", "registration fee" |
| Impersonation | "JazzCash team", "NADRA official" |
| Forward Chain Bait | "Share to all", "sabko bhejo" |

Risk score is calculated from weighted pattern matches → Verdict: SCAM / SUSPICIOUS / POSSIBLY UNSAFE / LOOKS SAFE

---

## 🛠️ Technologies

- **Python** — Core language  
- **Flask** — Web framework / webhook handler  
- **Twilio WhatsApp API** — Message in/out via WhatsApp  
- **re (regex)** — NLP pattern matching  
- **ngrok** — Local tunnel for development  

---

## 👨‍💻 Author
Syed Tahir — BS Artificial Intelligence, Superior University Lahore  
Lab 10 — Programming for Artificial Intelligence
