# DermAI SkinCheck — AI-Powered Skin Lesion Screening SaMD

**Author:** Yoga Chaitanya  
**Project Type:** Regulatory De Novo Portfolio Piece & Interactive SaMD Prototype  

---

## 📌 Overview
**DermAI SkinCheck** is an AI-powered Software as a Medical Device (SaMD) prototype designed for decentralized skin lesion screening (melanoma vs. benign). Built with a complete **De Novo regulatory submission package** and a fully functional **TensorFlow.js web application** featuring real-world risk controls (image quality checks, Fitzpatrick skin tone validation, Grad-CAM explainability, and post-market surveillance history).

---

## 🚀 Key Features

1. **Real ML Model**: MobileNetV2 trained on the HAM10000 dataset (~86.6% validation accuracy), running locally in the browser via TensorFlow.js.
2. **Image Quality Gate**: Pixel-level brightness, blur (Laplacian variance), resolution, and centering checks to prevent garbage-in/garbage-out (ISO 14971 risk control).
3. **Health Equity**: Interactive quiz + visual swatches for Fitzpatrick skin types I–VI, ensuring subgroup performance tracking.
4. **AI Explainability**: Grad-CAM heatmap overlay showing which image regions drove the model's classification.
5. **Post-Market Surveillance**: Local storage scan history with longitudinal side-by-side comparison and an aggregated telemetry dashboard.
6. **Regulatory Compliance**: Complete traceability to ISO 14971, IEC 62304, IEC 62366-1, IEC 81001-5-1, ISO 13485, and EU MDR 2017/745.

---

## 📁 Repository Structure

```text
DermAI_SkinCheck_Portfolio/
├── dermai_skincheck_app.html      # Main interactive web app (rename to index.html for GitHub Pages)
├── tfjs_model/                    # Trained TensorFlow.js model weights & architecture
│   ├── model.json
│   ├── class_info.json
│   ├── group1-shard1of3.bin
│   ├── group1-shard2of3.bin
│   └── group1-shard3of3.bin
├── medtech_ra_project_plan.md     # 50-page De Novo regulatory submission package
├── deploy_guide.md                # Deployment instructions & portfolio tips
├── train_skin_model.py            # Python CNN training script for HAM10000
├── setup_instructions.md          # Step-by-step model training guide
└── final_portfolio_summary.txt    # Project summary & interview talking points
```

---

## 🌐 How to Run & Deploy

### Run Locally
1. Open `dermai_skincheck_app.html` in any web browser.
2. The app will automatically load the model weights from the `tfjs_model/` folder.

### Deploy to GitHub Pages
1. Create a GitHub repository named `dermai-skincheck`.
2. Upload all files from this folder (rename `dermai_skincheck_app.html` to `index.html`).
3. Go to **Settings → Pages** and set source to **main** branch / root folder.
4. Access your live app at `https://<your-username>.github.io/dermai-skincheck/`.

---

## ⚖️ Regulatory Notice
*Portfolio prototype and educational exercise. Not an FDA-cleared medical device. Not for clinical diagnosis.*
