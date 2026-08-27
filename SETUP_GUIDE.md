# Setup Guide — Do This in Order

You need to run these steps yourself (I can't access GitHub, OpenAI, or
Streamlit accounts on your behalf) — but each one is copy/paste simple.

## 1. Get an OpenAI API key (~2 min)
1. Go to https://platform.openai.com/signup and create an account
2. Go to https://platform.openai.com/api-keys → "Create new secret key"
3. Copy it somewhere safe (you won't see it again)
4. Add $5 credit at https://platform.openai.com/settings/organization/billing
   (this app costs fractions of a cent per question — $5 lasts a long time)

## 2. Put the code on GitHub (~5 min)
1. Go to https://github.com/new
2. Name it `rag-doc-qa`, keep it Public, don't add a README (we have one)
3. On your computer, open a terminal in this project folder and run:
   ```bash
   git init
   git add .
   git commit -m "Initial commit: RAG document Q&A app"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/rag-doc-qa.git
   git push -u origin main
   ```

## 3. Test it locally (~5 min, optional but recommended)
```bash
pip install -r requirements.txt
streamlit run app.py
```
It'll open in your browser. Paste your API key in the sidebar, upload any
PDF, and ask it a question.

## 4. Deploy it for free (~5 min)
1. Go to https://share.streamlit.io and sign in with GitHub
2. Click "New app" → select the `rag-doc-qa` repo → main branch →
   `app.py` as the file path
3. Click "Advanced settings" → add a secret:
   ```
   OPENAI_API_KEY = "sk-your-key-here"
   ```
4. Click Deploy — you'll get a public URL like
   `https://your-app.streamlit.app`

## 5. Update your LinkedIn and README
- Replace `[🔗 Live Demo](#)` in README.md with your real Streamlit URL
- Replace `[Your Name]` and the GitHub link placeholder with your details
- Add the live URL to your LinkedIn Featured section and About section

## 6. Post about it
Use Post 1 from your portfolio kit — fill in your real demo link, GitHub
link, and one honest thing you learned building it (chunk size tuning,
handling bad PDFs, etc. — whatever was actually true for you).

---

If anything errors out, paste the exact error message back to me and I'll
help you fix it.
