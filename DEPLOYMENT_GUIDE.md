# Deployment Guide: Streamlit Cloud & Hugging Face Spaces

## Option 1: Streamlit Cloud ☁️

### Prerequisites
- GitHub account
- Streamlit account (free)

### Steps

1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/YOUR_USERNAME/attrition-model.git
   git push -u origin main
   ```

2. **Deploy on Streamlit Cloud**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Click "New app"
   - Select your repository and branch
   - Set main file: `app.py`
   - Click "Deploy"

3. **Share the URL** with your peers
   - Your app will be available at: `https://YOUR_USERNAME-attrition-model.streamlit.app`

**Pros:**
- ✅ Completely free
- ✅ Automatic updates when you push to GitHub
- ✅ Easy to scale
- ✅ Built-in performance monitoring

---

## Option 2: Hugging Face Spaces 🤗

### Prerequisites
- Hugging Face account (free)
- Git installed

### Steps

1. **Create a Space on Hugging Face**
   - Go to [huggingface.co/spaces](https://huggingface.co/spaces)
   - Click "Create new Space"
   - Name: `employee-attrition-predictor`
   - License: Choose one (e.g., OpenRAIL)
   - Space SDK: **Streamlit** ⭐
   - Visibility: Public
   - Click "Create Space"

2. **Clone the Repository**
   ```bash
   git clone https://huggingface.co/spaces/YOUR_USERNAME/employee-attrition-predictor
   cd employee-attrition-predictor
   ```

3. **Add Your Files**
   - Copy these files into the cloned directory:
     - `app.py`
     - `attrition_model.pkl`
     - `requirements.txt`
   - Ensure folder structure:
     ```
     employee-attrition-predictor/
     ├── app.py
     ├── attrition_model.pkl
     ├── requirements.txt
     └── README.md
     ```

4. **Push to Hugging Face**
   ```bash
   git add .
   git commit -m "Add attrition prediction app"
   git push
   ```

5. **Wait for Build** (1-2 minutes)
   - Your app will be available at: `https://huggingface.co/spaces/YOUR_USERNAME/employee-attrition-predictor`

**Pros:**
- ✅ Free hosting
- ✅ Great community
- ✅ Easy model versioning
- ✅ Can embed in websites

---

## Comparison

| Feature | Streamlit Cloud | Hugging Face |
|---------|-----------------|--------------|
| **Cost** | Free | Free |
| **Setup Time** | 2-3 minutes | 2-3 minutes |
| **Auto-Deploy** | Yes (GitHub) | Yes (Git Push) |
| **Custom Domain** | Paid feature | Paid feature |
| **Community** | Streamlit focus | ML community |
| **Storage** | Included | Included |

---

## Important Notes

⚠️ **Before Deploying:**
- Ensure `attrition_model.pkl` is in the same directory as `app.py`
- All dependencies in `requirements.txt` are correct
- Test locally first: `streamlit run app.py`

⚠️ **Security:**
- Don't commit sensitive files (API keys, credentials)
- `.gitignore` is configured to exclude them
- For CSV datasets, they're ignored in `.gitignore` - upload them to cloud storage if needed

⚠️ **Model File Size:**
- If `attrition_model.pkl` is > 500MB, use Git LFS
- For Hugging Face: `git lfs install && git lfs track "*.pkl"`

---

## Troubleshooting

### App shows "File not found: attrition_model.pkl"
- Ensure the model file is in the root directory
- Check it's been committed and pushed to the repository

### Dependencies not installing
- Verify `requirements.txt` syntax
- Run locally first: `pip install -r requirements.txt`

### Slow startup
- Model loading can take time; add a progress indicator
- Consider using `@st.cache_resource` to cache the model

---

## Next Steps

✅ Choose your preferred platform  
✅ Create GitHub or Hugging Face account  
✅ Follow deployment steps  
✅ Share the link with your peers!

