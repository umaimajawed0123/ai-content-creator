# AI Content Generator: Poori Guide

Is guide mein shuru se aakhir tak sab kuch hai: kya install karna hai, kahan kya kholna hai, code kaise chalana hai, aur viva ki tayyari.

---

## Project folder mein kya hai

| File | Kaam |
|---|---|
| `app.py` | Main app (website ka UI aur LLM call) |
| `prompts.py` | Prompt templates, tones, few-shot examples |
| `check_models.py` | Batata hai kaun se Gemini models available hain |
| `requirements.txt` | Zaroori libraries ki list |
| `.env.example` | API key rakhne ka sample |
| `.gitignore` | GitHub par secret files upload hone se rokta hai |

---

## Step 1: Python install karein

1. Browser mein **python.org/downloads** kholein.
2. "Download Python" button dabayein aur file chalayein.
3. **Bohat zaroori:** install screen ke neeche **"Add python.exe to PATH"** wala box tick karein, phir "Install Now" dabayein.
4. Check karne ke liye: Windows Start menu mein `cmd` likh kar Command Prompt kholein aur likhein:
   ```
   python --version
   ```
   Agar `Python 3.x.x` likha aaye to theek hai.

## Step 2: VS Code install karein

1. **code.visualstudio.com** se VS Code download karke install karein.
2. VS Code kholein. Left side par **Extensions** ka icon (chaar chhote dabbay) dabayein.
3. Search mein `Python` likhein aur Microsoft wali extension **Install** karein.

## Step 3: Project folder kholein

1. Mujh se mili zip file ko **Extract** karein (right click > Extract All). Maslan `Desktop` par `content_generator` folder ban jaayega.
2. VS Code mein upar **File > Open Folder** dabayein aur `content_generator` folder select karein.
3. Agar poochay "Do you trust the authors?", to **Yes, I trust** dabayein.
4. Left side par saari files nazar aayengi.

## Step 4: Terminal kholein

VS Code mein upar menu se **Terminal > New Terminal** dabayein. Neeche ek black/white box khulega. Saari commands yahin likhni hain.

> Terminal khud hi aapke project folder mein khulta hai, is liye folder badalne ki zaroorat nahi.

## Step 5: Virtual environment banayein

Yeh project ki libraries ko alag "dabbay" mein rakhta hai. Terminal mein likhein:

```
python -m venv venv
```

Phir isay **activate** karein:

- **Windows:**
  ```
  venv\Scripts\activate
  ```
- **Mac/Linux:**
  ```
  source venv/bin/activate
  ```

Activate hone ke baad line ke shuru mein `(venv)` likha nazar aayega.

> **Windows par error aaye** ke "running scripts is disabled", to yeh command ek dafa chalayein, phir dobara activate karein:
> ```
> Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
> ```
> (Pooche to `Y` likh kar Enter dabayein.)

## Step 6: Libraries install karein

```
pip install -r requirements.txt
```

Is mein 1 se 2 minute lag sakte hain.

## Step 7: Free Gemini API key lein

1. Browser mein **aistudio.google.com** kholein aur Google account se login karein.
2. Left side ya upar **"Get API key"** dabayein.
3. **"Create API key"** dabayein, key ban jaayegi (lambi si line jo `AIza...` se shuru hoti hai).
4. Isay **copy** kar lein.

> API key apna password samjhein. Kisi ko na dein aur GitHub par upload na karein.

## Step 8: .env file banayein

1. VS Code mein left side par `.env.example` file par right click karein > **Copy**, phir khaali jagah right click > **Paste**.
2. Nayi file ka naam badal kar sirf **`.env`** rakhein (right click > Rename).
3. `.env` kholein aur `yahan_apni_key_paste_karein` ki jagah apni key paste karein:
   ```
   GEMINI_API_KEY=AIzaSyXXXXXXXXXXXXXXXX
   GEMINI_MODEL=gemini-flash-latest
   ```
4. **Ctrl + S** se save karein.

## Step 9: App chalayein 🎉

Terminal mein likhein:

```
streamlit run app.py
```

Browser mein khud hi app khul jaayegi (address hoga `http://localhost:8501`). Agar na khule to yeh address browser mein khud likh dein.

**Test karein:** Topic mein "Eid sale on clothes" likhein, Content type "Social Media Caption", Tone "Funny" chunein, aur **Generate content** dabayein.

**App band karne ke liye:** terminal mein **Ctrl + C** dabayein.

## Agli dafa app kaise chalayein

Har dafa sirf yeh 3 kaam:
1. VS Code mein folder kholein, **Terminal > New Terminal**.
2. `venv\Scripts\activate` (Mac par `source venv/bin/activate`)
3. `streamlit run app.py`

---

## Common errors aur hal

| Error | Hal |
|---|---|
| `python is not recognized` | Python dobara install karein aur "Add to PATH" tick karein |
| `No module named streamlit` | `(venv)` active nahi hai. Step 5 ka activate dobara karein, phir Step 6 |
| `API key nahi mili` | `.env` file ka naam theek hai? Key paste karke save kiya? |
| `404 model not found` | Terminal mein `python check_models.py` chalayein. List mein se koi "flash" model ka naam (maslan `gemini-2.5-flash`) `.env` mein `GEMINI_MODEL=` ke aage likh dein |
| `429 quota exceeded` | Free limit poori ho gayi. 1 minute ruk kar dobara try karein, ya agle din |
| `API key not valid` | AI Studio se nayi key bana kar `.env` mein daalein |

---

## Code kaise kaam karta hai (viva ke liye samjhein)

**Poora flow:**
```
User input (topic, type, tone)
        ↓
prompts.py: system prompt + user prompt (few-shot example ke saath)
        ↓
Gemini LLM (JSON mode, temperature)
        ↓
JSON output → json.loads() → Python dictionary
        ↓
Streamlit screen par dikhao + JSON download
```

**prompts.py mein:**
- `TONES`: har tone ke liye LLM ko instruction.
- `CONTENT_TYPES`: har content type ka template: task, JSON schema, aur ek few-shot example.
- `build_system_prompt()`: LLM ko role deta hai ("expert copywriter"), tone aur brand batata hai, aur kehta hai sirf JSON do.
- `build_user_prompt()`: task + JSON format + example + asal topic jor kar ek prompt banata hai.

**app.py mein:**
- `load_dotenv()`: `.env` file se API key parhta hai, taake key code mein na likhni pare.
- `generate_content()`: Gemini ko prompt bhejta hai. `response_mime_type="application/json"` se JSON milta hai. Agar JSON ghalat ho to ek dafa dobara try karta hai.
- `show_blog()`, `show_captions()`, `show_email()`: JSON ko achhe design mein dikhate hain.
- Sidebar mein **"Prompt dikhao"** checkbox hai. **Viva mein isay on karke teacher ko dikhayein** ke andar kya prompt ja raha hai. Is se bohat achha impression parta hai.

---

## Viva ke sawal aur jawab

**1. Aapka project kya karta hai?**
Yeh ek marketing tool hai jo blog posts, social media captions aur emails alag alag brand tones mein banata hai. Is mein reusable prompt templates, system prompts, few-shot examples aur JSON output use hua hai.

**2. System prompt kya hota hai?**
Yeh LLM ko di gayi background instruction hai jo uska role aur rules tay karti hai. Mere project mein system prompt LLM ko "expert marketing copywriter" banata hai, tone batata hai, aur kehta hai ke sirf JSON mein jawab do.

**3. System prompt aur user prompt mein kya farq hai?**
System prompt poori conversation ke liye rules set karta hai (role, tone). User prompt asal kaam batata hai (maslan "is topic par caption likho").

**4. Few-shot prompting kya hai?**
Prompt mein LLM ko kuch examples dena taake woh pattern samajh kar usi style aur format mein jawab de. Mere project mein har content type ke saath ek example input aur output diya gaya hai. Zero examples ho to "zero-shot", ek ho to "one-shot", kuch ho to "few-shot".

**5. Reusable prompt templates ka kya matlab hai?**
Har content type ka prompt ek baar likh kar save kar diya. Phir sirf topic, tone aur brand badal kar wahi template baar baar use hota hai. Is se code saaf rehta hai aur output consistent aata hai.

**6. JSON output kyun zaroori hai?**
Normal text mein har dafa format alag ho sakta hai. JSON fixed structure deta hai (title, body, hashtags alag alag), jis se app usay aasani se parh kar screen par dikha sakti hai ya kisi aur system ko bhej sakti hai.

**7. Agar LLM ghalat JSON de to?**
Teen hifazati qadam hain: (1) Gemini ka JSON mode (`response_mime_type`), (2) agar ```` ``` ```` laga ho to usay hata dena, (3) `try/except` se error pakar kar ek dafa dobara try karna.

**8. Temperature kya hai?**
Yeh LLM ki randomness control karta hai. 0 ke qareeb = zyada predictable aur consistent jawab. 1 ke qareeb = zyada creative aur mukhtalif jawab. Marketing ke liye 0.7 achha balance hai.

**9. API key code mein kyun nahi likhi?**
Security ke liye. Key `.env` file mein hai aur `.gitignore` ki wajah se GitHub par upload nahi hoti.

**10. Streamlit kyun use kiya?**
Is se Python mein hi chand lines mein web UI ban jaata hai (text box, dropdown, button), HTML/CSS likhne ki zaroorat nahi.

**11. LLM kya hai?**
Large Language Model, ek AI model jo bohat saare text par train hua hai aur insaani jaisa text samajh aur likh sakta hai. Main Google ka Gemini use kar raha hoon.

**12. Is project ko aur behtar kaise kar sakte hain?**
Aur content types add karna (LinkedIn post, product description), Urdu language option, generated content ki history save karna, ya multiple variations ek saath banana.

---

## GitHub par upload (portfolio ke liye)

1. **github.com** par account banayein, **New repository** dabayein, naam `ai-content-generator` rakhein, **Create** dabayein.
2. Repository page par **"uploading an existing file"** link dabayein.
3. Yeh files drag karein: `app.py`, `prompts.py`, `check_models.py`, `requirements.txt`, `.env.example`, `.gitignore`, `GUIDE.md`.
4. **`.env` aur `venv` folder upload NA karein.**
5. **Commit changes** dabayein.

Best of luck viva ke liye! 🎓
