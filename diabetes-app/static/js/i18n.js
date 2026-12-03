/**
 * DiabetesCare AI - Internationalization (i18n) Engine
 * Full English & Bengali (বাংলা) Translations
 */

const translations = {
  en: {
    // Nav
    brandName: "DiabetesCare AI",
    navHome: "Home",
    navPredict: "Risk Assessment",
    navInsights: "Model Insights",
    navAbout: "About Research",
    btnCheckRisk: "Check My Risk",
    btnViewInsights: "View Research Insights",

    // Hero
    heroPill: "Research-Grade Explainable AI",
    heroTitlePrefix: "Early Diabetes Risk Prediction with ",
    heroTitleGradient: "Clinical Precision",
    heroSubtitle: "Empowering preventive healthcare with machine learning models trained on 100,000 clinical records. Instant, transparent, and patient-first risk intelligence.",
    statRecords: "100k",
    statRecordsDesc: "Clinical Records",
    statAccuracy: "97.3%",
    statAccuracyDesc: "Model Accuracy",
    statAuc: "0.98",
    statAucDesc: "Stacking ROC-AUC",
    statFeatures: "15",
    statFeaturesDesc: "Clinical Biomarkers",

    // Features Section
    featuresSectionTitle: "Why DiabetesCare AI?",
    featuresSectionSubtitle: "Bridging peer-reviewed medical research with modern, patient-first web intelligence.",
    feature1Title: "Clinical Machine Learning",
    feature1Desc: "Trained on 99,986 deduplicated patient records using Random Forest, Gradient Boosting, and Stacking ensembles with stratified validation.",
    feature2Title: "Explainable Biomarkers",
    feature2Desc: "Transparent insights identifying your key physiological risk drivers (HbA1c, glucose, BMI, and demographics) based on feature importance.",
    feature3Title: "Zero Data Retention",
    feature3Desc: "Strict privacy-by-design. Your biometric and personal health inputs are never stored, logged, or shared across servers.",

    // How It Works
    howTitle: "How It Works",
    howSubtitle: "Simple, transparent 3-step predictive workflow.",
    step1Title: "1. Input Biomarkers",
    step1Desc: "Enter standard metabolic readings including blood glucose, HbA1c, BMI, and medical history.",
    step2Title: "2. Ensemble Scoring",
    step2Desc: "Our 300-tree balanced Random Forest evaluates multivariate correlations across 15 clinical parameters.",
    step3Title: "3. Actionable Care Plan",
    step3Desc: "Receive an instant circular risk gauge, contributing factor breakdown, and physician-aligned lifestyle tips.",

    // Predict Page Form
    formTitle: "Diabetes Risk Assessment",
    formSubtitle: "Enter clinical biomarkers and lifestyle history to calculate an evidence-based diabetes risk assessment.",
    quickFillTitle: "Quick Sample Fill:",
    sampleHealthy: "Sample Healthy",
    sampleBorderline: "Sample Borderline",
    sampleHighRisk: "Sample High Risk",
    
    labelGender: "Gender",
    labelAge: "Age (Years)",
    labelHeight: "Height",
    labelWeight: "Weight",
    labelBmi: "Body Mass Index (BMI)",
    labelHypertension: "Hypertension (High BP)",
    labelHeartDisease: "Heart Disease History",
    labelSmoking: "Smoking History",
    labelHba1c: "HbA1c Level (%)",
    labelGlucose: "Blood Glucose Level (mg/dL)",
    
    hintHba1c: "Normal: <5.7%, Prediabetes: 5.7–6.4%, Diabetes: ≥6.5%",
    hintGlucose: "Fasting normal: 70–99 mg/dL, Diabetes: ≥126 mg/dL",
    hintBmi: "Normal: 18.5–24.9, Overweight: 25–29.9, Obese: ≥30",

    advancedTitle: "Advanced Demographics (Optional)",
    labelYear: "Survey Year",
    labelLocation: "Location / US State",
    labelRace: "Race / Ethnicity",

    btnCalculate: "Calculate Diabetes Risk",
    btnReset: "Reset Form",

    // Result Card
    resultTitle: "Assessment Result",
    resultPlaceholderTitle: "Ready for Assessment",
    resultPlaceholderDesc: "Fill in the parameters on the left and click 'Calculate Diabetes Risk' to generate your personalized clinical report.",
    riskGaugeTitle: "Calculated Diabetes Probability",
    contributingTitle: "Top Contributing Biomarkers",
    personalizedTipsTitle: "Personalized Action Plan",
    btnPrintPdf: "Download / Print Report (PDF)",
    btnRetest: "Perform Another Test",

    // Insights Page
    insightsHeroTitle: "Research Methodology & Model Performance",
    insightsHeroSubtitle: "Comprehensive benchmarking of 9 classification algorithms evaluated on the Kaggle 100k Clinical Dataset.",
    chartCompTitle: "Baseline & Ensemble Model Performance Comparison",
    chartCompDesc: "Evaluating Accuracy, Precision, Recall, F1-Score, and ROC-AUC on 20,000 stratified test records.",
    chartFeatTitle: "Global Feature Importance (Random Forest)",
    chartFeatDesc: "Percentage contribution of each biomarker to model decision splits.",
    cmTitle: "Random Forest Confusion Matrix (20,000 Test Records)",
    cmDesc: "Evaluating false positive vs false negative clinical trade-offs.",
    tableTitle: "Comparative Algorithm Performance Benchmark Table",
    thModel: "Algorithm / Model",
    thAccuracy: "Accuracy",
    thPrecision: "Precision",
    thRecall: "Recall",
    thF1: "F1-Score",
    thAuc: "ROC-AUC",

    // About Page
    aboutTitle: "About DiabetesCare AI Research",
    aboutSubtitle: "Explainable Machine Learning Framework for Early Diabetes Prediction Using Clinical and Demographic Features.",

    // Disclaimer
    disclaimerText: "Educational & Research Purpose Only: This tool provides probabilistic estimates based on machine learning models and does not constitute medical diagnosis, advice, or treatment. Always consult a qualified medical professional for health decisions.",
    footerCopyright: "© 2026 DiabetesCare AI Research Project. Built with Flask, Scikit-Learn & Explainable AI."
  },

  bn: {
    // Nav
    brandName: "ডায়াবেটিসকেয়ার এআই",
    navHome: "নীড়পাতা",
    navPredict: "ঝুঁকি নির্ণয়",
    navInsights: "মডেল পারফরম্যান্স",
    navAbout: "গবেষণা সম্পর্কে",
    btnCheckRisk: "ঝুঁকি যাচাই করুন",
    btnViewInsights: "গবেষণা তথ্য দেখুন",

    // Hero
    heroPill: "গবেষণাধর্মী ব্যাখ্যামূলক এআই",
    heroTitlePrefix: "ক্লিনিক্যাল নির্ভুলতায় ডায়াবেটিসের ",
    heroTitleGradient: "ঝুঁকি পূর্বাভাস",
    heroSubtitle: "১,০০,০০০ রোগীর ক্লিনিক্যাল ডেটাসেটের উপর প্রশিক্ষিত মেশিন লার্নিং মডেলের সাহায্যে তাৎক্ষণিক, স্বচ্ছ ও রোগীর জন্য নিরাপদ স্বাস্থ্য বিশ্লেষণ।",
    statRecords: "১ লাখ",
    statRecordsDesc: "ক্লিনিক্যাল রেকর্ড",
    statAccuracy: "৯৭.৩%",
    statAccuracyDesc: "মডেল নির্ভুলতা",
    statAuc: "০.৯৮",
    statAucDesc: "স্ট্যাকিং ROC-AUC",
    statFeatures: "১৫টি",
    statFeaturesDesc: "স্বাস্থ্য সূচক",

    // Features Section
    featuresSectionTitle: "কেন ডায়াবেটিসকেয়ার এআই?",
    featuresSectionSubtitle: "মেডিকেল গবেষণা ও আধুনিক কৃত্রিম বুদ্ধিমত্তার নিখুঁত সমন্বয়।",
    feature1Title: "ক্লিনিক্যাল মেশিন লার্নিং",
    feature1Desc: "র‍্যান্ডম ফরেস্ট, গ্র্যাডিয়েন্ট বুস্টিং এবং স্ট্যাকিং এনসেম্বলের মাধ্যমে ৯৯,৯৮৬টি যাচাইকৃত রেকর্ডে প্রশিক্ষিত।",
    feature2Title: "স্বচ্ছ বায়োমার্কার বিশ্লেষণ",
    feature2Desc: "HbA1c, গ্লুকোজ, বিএমআই এবং বয়স অনুযায়ী আপনার শরীরের মূল ঝুঁকি উপাদানগুলো স্পষ্টভাবে প্রদর্শন করে।",
    feature3Title: "ব্যক্তিগত গোপনীয়তা সুরক্ষা",
    feature3Desc: "আপনার স্বাস্থ্য তথ্য কখনো কোনো ডাটাবেজে সংরক্ষণ বা শেয়ার করা হয় না। শতভাগ নিরাপদ।",

    // How It Works
    howTitle: "কার্যপদ্ধতি",
    howSubtitle: "সহজ এবং স্বচ্ছ ৩-ধাপের প্রক্রিয়া।",
    step1Title: "১. বায়োমার্কার ইনপুট",
    step1Desc: "রক্তের গ্লুকোজ, HbA1c, বিএমআই এবং ব্যক্তিগত স্বাস্থ্য ইতিহাস পূরণ করুন।",
    step2Title: "২. এআই বিশ্লেষণ",
    step2Desc: "আমাদের ৩০০-ট্রি ব্যালেন্সড র‍্যান্ডম ফরেস্ট মডেল ১৫টি প্যারামিটারের জটিল সম্পর্ক বিশ্লেষণ করে।",
    step3Title: "৩. পরামর্শ ও রিপোর্ট",
    step3Desc: "তাৎক্ষণিক ঝুঁকি গেজ, প্রভাবক কারণ এবং চিকিৎসকদের পরামর্শ অনুযায়ী জীবনযাত্রার গাইডলাইন পান।",

    // Predict Page Form
    formTitle: "ডায়াবেটিস ঝুঁকি মূল্যায়ন",
    formSubtitle: "প্রমাণভিত্তিক ডায়াবেটিস ঝুঁকি হিসাব করতে শারীরিক সূচক এবং স্বাস্থ্য ইতিহাস প্রদান করুন।",
    quickFillTitle: "দ্রুত নমুনা পূরণ:",
    sampleHealthy: "নমুনা সুস্থ",
    sampleBorderline: "নমুনা সতর্কতামূলক",
    sampleHighRisk: "নমুনা উচ্চ ঝুঁকি",

    labelGender: "লিঙ্গ",
    labelAge: "বয়স (বছর)",
    labelHeight: "উচ্চতা",
    labelWeight: "ওজন",
    labelBmi: "বডি মাস ইনডেক্স (BMI)",
    labelHypertension: "উচ্চ রক্তচাপ (Hypertension)",
    labelHeartDisease: "হৃদরোগের ইতিহাস",
    labelSmoking: "ধূমপানের ইতিহাস",
    labelHba1c: "HbA1c মাত্রা (%)",
    labelGlucose: "রক্তে গ্লুকোজের মাত্রা (mg/dL)",

    hintHba1c: "স্বাভাবিক: <৫.৭%, প্রিডায়াবেটিস: ৫.৭–৬.৪%, ডায়াবেটিস: ≥৬.৫%",
    hintGlucose: "ফাস্টিং স্বাভাবিক: ৭০–৯৯ mg/dL, ডায়াবেটিস: ≥১২৬ mg/dL",
    hintBmi: "স্বাভাবিক: ১৮.৫–২৪.৯, অতিরিক্ত ওজন: ২৫–২৯.৯, স্থূলতা: ≥৩০",

    advancedTitle: "অতিরিক্ত তথ্য (ঐচ্ছিক)",
    labelYear: "সমীক্ষার বছর",
    labelLocation: "অবস্থান / ইউএস স্টেট",
    labelRace: "জাতিগত পরিচয়",

    btnCalculate: "ডায়াবেটিস ঝুঁকি নির্ণয় করুন",
    btnReset: "ফর্ম খালি করুন",

    // Result Card
    resultTitle: "বিশ্লেষণ ফলাফল",
    resultPlaceholderTitle: "ফলাফলের জন্য প্রস্তুত",
    resultPlaceholderDesc: "বামের ফর্মে প্রয়োজনীয় তথ্য পূরণ করে 'ডায়াবেটিস ঝুঁকি নির্ণয় করুন' বাটনে চাপ দিন।",
    riskGaugeTitle: "সম্ভাব্য ডায়াবেটিস ঝুঁকি",
    contributingTitle: "ঝুঁকির প্রধান কারণসমূহ",
    personalizedTipsTitle: "ব্যক্তিগত স্বাস্থ্য পরামর্শ",
    btnPrintPdf: "রিপোর্ট প্রিন্ট / ডাউনলোড করুন",
    btnRetest: "নতুন পরীক্ষা করুন",

    // Insights Page
    insightsHeroTitle: "গবেষণা পদ্ধতি ও মডেলের কার্যক্ষমতা",
    insightsHeroSubtitle: "ক্যাগল ১ লাখ ক্লিনিক্যাল ডেটাসেটে ৯টি ক্লাসিফিকেশন অ্যালগরিদমের তুলনামূলক মূল্যায়ন।",
    chartCompTitle: "মডেলসমূহের নির্ভুলতা ও কর্মক্ষমতা তুলনা",
    chartCompDesc: "২০,০০০ পরীক্ষামূলক রেকর্ডের ওপর এক্যুরেসি, প্রিসিশন, রিকল ও এফ১ স্কোরের বিশ্লেষণ।",
    chartFeatTitle: "গ্লোবাল ফিচার ইম্পরট্যান্স (র‍্যান্ডম ফরেস্ট)",
    chartFeatDesc: "মডেলের সিদ্ধান্ত গ্রহণে প্রতিটি স্বাস্থ্য সূচকের শতকরা অবদান।",
    cmTitle: "র‍্যান্ডম ফরেস্ট কনফিউশন ম্যাট্রিক্স (২০,০০০ টেস্ট রেকর্ড)",
    cmDesc: "সঠিক পজিটিভ ও ভুল সতর্কবার্তা সংক্রান্ত ক্লিনিক্যাল পর্যালোচনা।",
    tableTitle: "সকল অ্যালগরিদমের বিস্তারিত ফলাফল ছক",
    thModel: "অ্যালগরিদম / মডেল",
    thAccuracy: "এক্যুরেসি",
    thPrecision: "প্রিসিশন",
    thRecall: "রিকল",
    thF1: "এফ১-স্কোর",
    thAuc: "ROC-AUC",

    // About Page
    aboutTitle: "ডায়াবেটিসকেয়ার এআই গবেষণা পরিচিতি",
    aboutSubtitle: "ক্লিনিক্যাল ও ডেমোগ্রাফিক তথ্যের ওপর ভিত্তি করে প্রাথমিক ডায়াবেটিস ঝুঁকি শনাক্তকরণ ফ্রেমওয়ার্ক।",

    // Disclaimer
    disclaimerText: "শুধুমাত্র শিক্ষামূলক ও গবেষণার উদ্দেশ্যে: এই সিস্টেমটি এআই মডেল ভিত্তিক সম্ভাব্য ঝুঁকি প্রদান করে এবং এটি কোনো চিকিৎসাগত চূড়ান্ত রোগ নির্ণয় বা ব্যবস্থাপত্র নয়। যেকোনো স্বাস্থ্য সংক্রান্ত সিদ্ধান্তের জন্য সর্বদা অনুমোদিত চিকিৎসকের পরামর্শ নিন।",
    footerCopyright: "© ২০২৬ ডায়াবেটিসকেয়ার এআই গবেষণা প্রকল্প। ফ্লাস্ক ও সাইকিট-লার্ন দ্বারা নির্মিত।"
  }
};

let currentLanguage = localStorage.getItem("app_language") || "en";

function t(key) {
  if (translations[currentLanguage] && translations[currentLanguage][key]) {
    return translations[currentLanguage][key];
  }
  if (translations.en && translations.en[key]) {
    return translations.en[key];
  }
  return key;
}

function setLanguage(lang) {
  currentLanguage = (lang === "bn") ? "bn" : "en";
  localStorage.setItem("app_language", currentLanguage);
  applyTranslations();
  
  // Update toggle button text
  const btn = document.getElementById("langToggleBtn");
  if (btn) {
    btn.innerHTML = currentLanguage === "en" ? "🌐 বাংলা" : "🌐 English";
  }

  // Trigger custom event for page-specific chart re-rendering if needed
  window.dispatchEvent(new CustomEvent("languageChanged", { detail: { lang: currentLanguage } }));
}

function applyTranslations() {
  document.querySelectorAll("[data-i18n]").forEach(el => {
    const key = el.getAttribute("data-i18n");
    const translation = t(key);
    if (translation) {
      if (el.tagName === "INPUT" && el.getAttribute("placeholder")) {
        el.setAttribute("placeholder", translation);
      } else {
        el.textContent = translation;
      }
    }
  });

  document.querySelectorAll("[data-i18n-title]").forEach(el => {
    const key = el.getAttribute("data-i18n-title");
    const translation = t(key);
    if (translation) {
      el.setAttribute("title", translation);
    }
  });
}

document.addEventListener("DOMContentLoaded", () => {
  // Initialize toggle button
  const btn = document.getElementById("langToggleBtn");
  if (btn) {
    btn.innerHTML = currentLanguage === "en" ? "🌐 বাংলা" : "🌐 English";
    btn.addEventListener("click", () => {
      const nextLang = currentLanguage === "en" ? "bn" : "en";
      setLanguage(nextLang);
    });
  }
  applyTranslations();
});
