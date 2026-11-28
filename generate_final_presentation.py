import os
import sys
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def build_presentation(output_path):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Couleurs
    c_navy     = RGBColor(26, 54, 93)       # #1A365D
    c_blue     = RGBColor(43, 108, 176)     # #2B6CB0
    c_coral    = RGBColor(221, 107, 32)     # #DD6B20
    c_green    = RGBColor(47, 133, 90)      # #2F855A
    c_red      = RGBColor(197, 48, 48)      # #C53030
    c_dark     = RGBColor(45, 55, 72)       # #2D3748
    c_gray     = RGBColor(113, 128, 150)    # #718096
    c_light_bg = RGBColor(247, 250, 252)    # #F7FAFC
    c_card_bg  = RGBColor(237, 242, 247)    # #EDF2F7
    c_card_blue= RGBColor(235, 248, 255)    # #EBF8FF
    c_border   = RGBColor(203, 213, 224)    # #CBD5E0
    c_white    = RGBColor(255, 255, 255)

    # Images du projet
    img_dir = Path(r"C:\Users\chann\.gemini\antigravity\brain\3e099b8a-9cea-401f-bf45-55dfdea4aa44\.user_uploaded")
    img_churn_phenomene = str(img_dir / "media_churn_phenomene_clean.png")
    img_double_defi     = str(img_dir / "media_1795903207651_9f67e45a.png")
    img_6_sources       = str(img_dir / "media_6_sources_clean.png")
    img_parquet_bench   = str(img_dir / "media_1795902084711_bc320812.png")
    img_csv_bench       = str(img_dir / "media_1795902109461_ff966c14.png")
    img_dash_kpi        = str(img_dir / "media_1795902164955_9171d213.png")
    img_dash_charts     = str(img_dir / "media_1795902170866_476eebeb.png")
    img_dash_table      = str(img_dir / "media_1795902190905_9019fed5.png")
    img_dash_campaign   = str(img_dir / "media_1795902207567_8b57fa24.png")

    def add_header(slide, title_text, category_text="PROJET BIG DATA"):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
        bg.fill.solid()
        bg.fill.fore_color.rgb = c_light_bg
        bg.line.fill.background()

        top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.3))
        top_bar.fill.solid()
        top_bar.fill.fore_color.rgb = c_navy
        top_bar.line.fill.background()

        tx_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.15), Inches(11.7), Inches(1.0))
        tf = tx_box.text_frame
        tf.word_wrap = True
        
        p0 = tf.paragraphs[0]
        p0.text = category_text.upper()
        p0.font.size = Pt(11)
        p0.font.bold = True
        p0.font.color.rgb = c_coral

        p1 = tf.add_paragraph()
        p1.text = title_text
        p1.font.size = Pt(22)
        p1.font.bold = True
        p1.font.color.rgb = c_white
        p1.space_before = Pt(3)

    def add_footer(slide, slide_num, total_slides=11):
        footer_box = slide.shapes.add_textbox(Inches(0.8), Inches(7.0), Inches(11.7), Inches(0.4))
        tf = footer_box.text_frame
        p = tf.paragraphs[0]
        p.text = f"Pipeline Big Data : Prédiction du Churn & Rétention Proactive  |  Ahmed Channoufi  |  Diapositive {slide_num}/{total_slides}"
        p.font.size = Pt(10)
        p.font.color.rgb = c_gray

    # =========================================================================
    # SLIDE 1 : Titre / Page de Garde
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = c_navy
    bg1.line.fill.background()

    tbox = s1.shapes.add_textbox(Inches(1.0), Inches(1.5), Inches(11.333), Inches(4.2))
    tf1 = tbox.text_frame
    tf1.word_wrap = True

    p0 = tf1.paragraphs[0]
    p0.text = "SOUTENANCE DE PROJET BIG DATA"
    p0.font.size = Pt(14)
    p0.font.bold = True
    p0.font.color.rgb = c_coral

    p1 = tf1.add_paragraph()
    p1.text = "Pipeline Big Data pour la Prédiction du Churn Télécom"
    p1.font.size = Pt(32)
    p1.font.bold = True
    p1.font.color.rgb = c_white
    p1.space_before = Pt(8)

    p2 = tf1.add_paragraph()
    p2.text = "Architecture Scalable, Stockage Apache Parquet & Campagne de Rétention Proactive"
    p2.font.size = Pt(18)
    p2.font.color.rgb = RGBColor(190, 227, 248)
    p2.space_before = Pt(12)

    cbox = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(5.1), Inches(11.333), Inches(1.3))
    cbox.fill.solid()
    cbox.fill.fore_color.rgb = c_blue
    cbox.line.color.rgb = RGBColor(66, 153, 225)
    ctf = cbox.text_frame
    ctf.margin_top = Inches(0.2)
    ctf.margin_left = Inches(0.3)
    
    cp1 = ctf.paragraphs[0]
    cp1.text = "Présenté par : Ahmed Channoufi"
    cp1.font.size = Pt(16)
    cp1.font.bold = True
    cp1.font.color.rgb = c_white
    
    cp2 = ctf.add_paragraph()
    cp2.text = "Technologies Clés : Apache Parquet, XGBoost (F1: 88.7%), Large-Scale ETL, Streamlit, Snappy"
    cp2.font.size = Pt(13)
    cp2.font.color.rgb = c_white
    cp2.space_before = Pt(4)

    # =========================================================================
    # SLIDE 2 : Comprendre le Phénomène Churn (Volontaire vs Involontaire)
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "Comprendre le Phénomène Churn Télécom", "CONTEXTE MÉTIER")
    add_footer(s2, 2, 11)

    # Image Churn Phénomène (Gauche)
    if os.path.exists(img_churn_phenomene):
        s2.shapes.add_picture(img_churn_phenomene, Inches(0.8), Inches(1.75), width=Inches(8.2), height=Inches(4.9))

    # Boîte Latérale Droite : Explications & Focus
    side_box2 = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(9.2), Inches(1.75), Inches(3.3), Inches(4.9))
    side_box2.fill.solid()
    side_box2.fill.fore_color.rgb = c_card_bg
    side_box2.line.color.rgb = c_coral
    s2_tf = side_box2.text_frame
    s2_tf.word_wrap = True
    s2_tf.margin_left = s2_tf.margin_right = Inches(0.2)
    s2_tf.margin_top = Inches(0.25)

    s2_p0 = s2_tf.paragraphs[0]
    s2_p0.text = "🎯 Focus du Projet :"
    s2_p0.font.size = Pt(14)
    s2_p0.font.bold = True
    s2_p0.font.color.rgb = c_navy

    s2_desc = (
        "• Churn Involontaire :\n"
        "Coupure administrative par l'opérateur (fraude, impayé, contentieux).\n\n"
        "• Churn Volontaire (Cœur du Sujet) :\n"
        "Le client choisit délibérément de partir vers un opérateur concurrent.\n\n"
        "💡 Objectif :\n"
        "Détecter les signaux faibles de désengagement avant que le client n'achète une carte SIM concurrente."
    )
    s2_p1 = s2_tf.add_paragraph()
    s2_p1.text = s2_desc
    s2_p1.font.size = Pt(11)
    s2_p1.font.color.rgb = c_dark
    s2_p1.space_before = Pt(8)

    # =========================================================================
    # SLIDE 3 : Le Double Défi : Économique et Technique
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "Le Double Défi : Économique et Technique", "ENJEUX INDUSTRIELS")
    add_footer(s3, 3, 11)

    # Image Double Défi (Gauche)
    if os.path.exists(img_double_defi):
        s3.shapes.add_picture(img_double_defi, Inches(0.8), Inches(1.75), width=Inches(8.5), height=Inches(4.9))

    # Boîte Latérale Droite : Synthèse Analytique
    side_box3 = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(9.5), Inches(1.75), Inches(3.0), Inches(4.9))
    side_box3.fill.solid()
    side_box3.fill.fore_color.rgb = c_card_blue
    side_box3.line.color.rgb = c_blue
    s3_tf = side_box3.text_frame
    s3_tf.word_wrap = True
    s3_tf.margin_left = s3_tf.margin_right = Inches(0.2)
    s3_tf.margin_top = Inches(0.25)

    s3_p0 = s3_tf.paragraphs[0]
    s3_p0.text = "💡 Enseignements Clés :"
    s3_p0.font.size = Pt(14)
    s3_p0.font.bold = True
    s3_p0.font.color.rgb = c_navy

    s3_desc = (
        "1. Règle Économique :\n"
        "Acquérir un nouveau client coûte 5 à 7 fois plus cher que de fidéliser un abonné existant.\n\n"
        "2. Obstacle Big Data :\n"
        "Des millions de CDRs mensuels rendent l'analyse manuelle ou Excel impossible.\n\n"
        "3. La Solution :\n"
        "Automatiser la détection via un pipeline Machine Learning haute cadence."
    )
    s3_p1 = s3_tf.add_paragraph()
    s3_p1.text = s3_desc
    s3_p1.font.size = Pt(11)
    s3_p1.font.color.rgb = c_dark
    s3_p1.space_before = Pt(8)

    # =========================================================================
    # SLIDE 4 : Objectif du Projet & Les 6 Sources de Données Télécom
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "Objectif du Projet & Cartographie des 6 Sources de Données", "VARIÉTÉ DES DONNÉES")
    add_footer(s4, 4, 11)

    # Bannière Objectif en haut
    obj_box = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.5), Inches(11.7), Inches(0.95))
    obj_box.fill.solid()
    obj_box.fill.fore_color.rgb = c_navy
    obj_box.line.color.rgb = c_coral
    ot_tf = obj_box.text_frame
    ot_tf.margin_left = Inches(0.3)
    ot_tf.margin_top = Inches(0.12)
    op0 = ot_tf.paragraphs[0]
    op0.text = "🎯 MISSION DU PROJET :"
    op0.font.size = Pt(11)
    op0.font.bold = True
    op0.font.color.rgb = c_coral
    op1 = ot_tf.add_paragraph()
    op1.text = "« Développer un modèle d'apprentissage automatique capable d'identifier les clients à risque de churn, à partir de leur historique comportemental et transactionnel. »"
    op1.font.size = Pt(12.5)
    op1.font.bold = True
    op1.font.color.rgb = c_white
    op1.space_before = Pt(2)

    # Image 6 Sources (Gauche)
    if os.path.exists(img_6_sources):
        s4.shapes.add_picture(img_6_sources, Inches(0.8), Inches(2.6), width=Inches(7.5), height=Inches(4.1))

    # Boîte Droite : Explication de la Variété
    side_box4 = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.5), Inches(2.6), Inches(4.0), Inches(4.1))
    side_box4.fill.solid()
    side_box4.fill.fore_color.rgb = c_card_bg
    side_box4.line.color.rgb = c_border
    s4_tf = side_box4.text_frame
    s4_tf.word_wrap = True
    s4_tf.margin_left = s4_tf.margin_right = Inches(0.2)
    s4_tf.margin_top = Inches(0.2)

    s4_p0 = s4_tf.paragraphs[0]
    s4_p0.text = "🔀 Fusion des 6 Silos de Données :"
    s4_p0.font.size = Pt(13)
    s4_p0.font.bold = True
    s4_p0.font.color.rgb = c_navy

    sources_desc = (
        "• cible.csv : Référentiel de 34 000 clients et statut Churn cible.\n"
        "• sortant.csv : Appels et SMS émis, revenu total.\n"
        "• entrant.csv : Appels et SMS reçus.\n"
        "• data.csv : Consommation internet mobile 4G/5G.\n"
        "• recharge.csv : Montants et fréquences de recharge.\n"
        "• ussd.csv : Souscriptions aux forfaits voix et data.\n\n"
        "➡️ Résultat : 46 variables RFM & tendances fusionnées pour l'entraînement du modèle."
    )
    s4_p1 = s4_tf.add_paragraph()
    s4_p1.text = sources_desc
    s4_p1.font.size = Pt(10)
    s4_p1.font.color.rgb = c_dark
    s4_p1.space_before = Pt(6)

    # =========================================================================
    # SLIDE 5 : La Problématique Big Data : Le Facteur Vélocité (< 48h)
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "1. La Problématique Big Data : Volume, Variété & Vélocité")
    add_footer(s5, 5, 11)

    problems = [
        ("📦 1. Le Volume Massif", "Des Millions d'Événements / Jour", 
         "• Les CDRs d'appels, sessions 4G/5G et recharges se comptent en millions de lignes par jour.\n"
         "• Limite des outils classiques : Sur un poste standard, Pandas plante avec une erreur critique 'MemoryError' (Out of Memory)."),
        ("🔀 2. La Variété des Sources", "4 Silos Télécom Hétérogènes", 
         "• Les données proviennent de systèmes disparates : Réseau Voix, Passerelles Internet, Plateforme USSD/Solde et CRM abonnés.\n"
         "• Nécessite la fusion et l'alignement de 46 variables comportementales par contrat client."),
        ("⚡ 3. La Vélocité & Le Temps Métier", "La Fenêtre d'Intervention (< 48h)", 
         "• Un client qui décide de partir achète une SIM concurrente en moins de 48 heures.\n"
         "• Si le pipeline met des heures à calculer (goulot CSV), la prédiction arrive TROP TARD : le client est déjà perdu.")
    ]

    for i, (title, sub, desc) in enumerate(problems):
        left = Inches(0.8 + i * 3.95)
        card = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, Inches(1.85), Inches(3.8), Inches(4.8))
        card.fill.solid()
        card.fill.fore_color.rgb = c_card_bg
        card.line.color.rgb = c_coral if i == 2 else c_border
        
        ctf = card.text_frame
        ctf.word_wrap = True
        ctf.margin_left = ctf.margin_right = Inches(0.25)
        ctf.margin_top = Inches(0.3)
        
        p = ctf.paragraphs[0]
        p.text = title
        p.font.size = Pt(16)
        p.font.bold = True
        p.font.color.rgb = c_navy
        
        psub = ctf.add_paragraph()
        psub.text = sub
        psub.font.size = Pt(11)
        psub.font.bold = True
        psub.font.color.rgb = c_coral if i == 2 else c_blue
        psub.space_before = Pt(4)
        
        pdesc = ctf.add_paragraph()
        pdesc.text = desc
        pdesc.font.size = Pt(11.5)
        pdesc.font.color.rgb = c_dark
        pdesc.space_before = Pt(14)

    # =========================================================================
    # SLIDE 6 : 2. Notre Démarche : Architecture Scalable & Modèle XGBoost
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "2. Notre Démarche : Architecture Scalable & Modèle XGBoost")
    add_footer(s6, 6, 11)

    layers = [
        ("Étape 1 : Ingestion Data Lake (Bronze & Silver)", "Conversion des logs bruts en Apache Parquet (fevrier_2026.parquet)."),
        ("Étape 2 : Ingestion Directe par le Modèle", "Le modèle XGBoost lit directement le Parquet sans passer par du texte CSV."),
        ("Étape 3 : Inférence Scalable & Attribution Offres", "Calcul du score de Churn en 0.05s et assignation de l'offre de rétention adaptée."),
        ("Étape 4 : Persistance Gold & Dashboard", "Sauvegarde en Parquet compressé Snappy (0.84 MB) pour le monitoring Streamlit.")
    ]

    for i, (l_title, l_desc) in enumerate(layers):
        top = Inches(1.8 + i * 1.15)
        box = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), top, Inches(6.8), Inches(1.0))
        box.fill.solid()
        box.fill.fore_color.rgb = c_card_blue if i == 1 else c_card_bg
        box.line.color.rgb = c_blue if i == 1 else c_border
        
        btf = box.text_frame
        btf.word_wrap = True
        btf.margin_left = Inches(0.25)
        btf.margin_top = Inches(0.12)
        
        p = btf.paragraphs[0]
        p.text = l_title
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = c_navy
        
        p2 = btf.add_paragraph()
        p2.text = l_desc
        p2.font.size = Pt(10.5)
        p2.font.color.rgb = c_dark
        p2.space_before = Pt(2)

    r_box = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.85), Inches(1.8), Inches(4.65), Inches(4.6))
    r_box.fill.solid()
    r_box.fill.fore_color.rgb = c_card_bg
    r_box.line.color.rgb = c_blue
    
    rtf = r_box.text_frame
    rtf.word_wrap = True
    rtf.margin_left = rtf.margin_right = Inches(0.3)
    rtf.margin_top = Inches(0.25)

    rp0 = rtf.paragraphs[0]
    rp0.text = "🎯 Modèle & Feature Engineering :"
    rp0.font.size = Pt(15)
    rp0.font.bold = True
    rp0.font.color.rgb = c_navy

    model_points = [
        ("Algorithme", "XGBoost Classifier (eXtreme Gradient Boosting)"),
        ("Jeu de Données", "34 000 clients réels (fevrier_2026.parquet)"),
        ("Variables (Features)", "46 features (Voix, Data, Recharges, Contrat, SMS)"),
        ("Méthodologie", "RFM + Tendances glissantes (m0 vs moy(m1, m2))"),
        ("F1-Score", "88.69 % (Équilibre Précision / Couverture)"),
        ("Rappel (Recall)", "92.37 % (Détecte plus de 92 départs sur 100)"),
        ("Précision", "85.29 % (Minimise les fausses alertes)"),
        ("Cadence d'Inférence", "~416 000 clients / seconde (Sub-seconde)")
    ]

    for k, v in model_points:
        p = rtf.add_paragraph()
        p.text = f"• {k} : "
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = c_navy
        p.space_before = Pt(4)
        run = p.add_run()
        run.text = v
        run.font.bold = False
        run.font.color.rgb = c_dark

    # =========================================================================
    # SLIDE 7 : 3. Ce qui nous a aidé à régler le problème (Benchmark Parquet vs CSV)
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "3. La Solution Technique : Apache Parquet vs CSV (Benchmark)")
    add_footer(s7, 7, 11)

    # Capture CSV (En haut)
    csv_card = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.75), Inches(6.5), Inches(2.45))
    csv_card.fill.solid()
    csv_card.fill.fore_color.rgb = c_card_bg
    csv_card.line.color.rgb = c_red
    ctf = csv_card.text_frame
    ctf.margin_left = Inches(0.2)
    ctf.margin_top = Inches(0.12)
    cp = ctf.paragraphs[0]
    cp.text = "🔴 Approche Traditionnelle : Sortie Format CSV"
    cp.font.size = Pt(12)
    cp.font.bold = True
    cp.font.color.rgb = c_red

    if os.path.exists(img_csv_bench):
        s7.shapes.add_picture(img_csv_bench, Inches(0.95), Inches(2.2), width=Inches(6.2), height=Inches(1.15))

    cp_sub = ctf.add_paragraph()
    cp_sub.text = "⏱️ Temps d'écriture : 124.50 s (~2 min 06 s)  |  Taille : 0.94 MB"
    cp_sub.font.size = Pt(10)
    cp_sub.font.bold = True
    cp_sub.font.color.rgb = c_dark
    cp_sub.space_before = Pt(72)

    # Capture Parquet (En bas)
    parq_card = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(4.35), Inches(6.5), Inches(2.45))
    parq_card.fill.solid()
    parq_card.fill.fore_color.rgb = c_card_blue
    parq_card.line.color.rgb = c_green
    ptf = parq_card.text_frame
    ptf.margin_left = Inches(0.2)
    ptf.margin_top = Inches(0.12)
    pp = ptf.paragraphs[0]
    pp.text = "🟢 Approche Big Data : Sortie Apache Parquet (Snappy)"
    pp.font.size = Pt(12)
    pp.font.bold = True
    pp.font.color.rgb = c_green

    if os.path.exists(img_parquet_bench):
        s7.shapes.add_picture(img_parquet_bench, Inches(0.95), Inches(4.8), width=Inches(6.2), height=Inches(1.05))

    pp_sub = ptf.add_paragraph()
    pp_sub.text = "⚡ Temps d'écriture : 0.019 seconde (Instantané)  |  Taille : 0.34 MB (-65%)"
    pp_sub.font.size = Pt(10)
    pp_sub.font.bold = True
    pp_sub.font.color.rgb = c_dark
    pp_sub.space_before = Pt(66)

    # Colonne Droite : Bilan & Caption Analytique
    right_box = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.5), Inches(1.75), Inches(5.0), Inches(5.05))
    right_box.fill.solid()
    right_box.fill.fore_color.rgb = c_card_bg
    right_box.line.color.rgb = c_blue
    
    rtf = right_box.text_frame
    rtf.word_wrap = True
    rtf.margin_left = rtf.margin_right = Inches(0.25)
    rtf.margin_top = Inches(0.2)

    rp = rtf.paragraphs[0]
    rp.text = "📊 Bilan Comparatif & Enseignement Clé :"
    rp.font.size = Pt(15)
    rp.font.bold = True
    rp.font.color.rgb = c_navy

    bench_points = [
        ("Vitesse d'Écriture", "6 552x plus rapide (0.019s vs 124.50s)"),
        ("Temps Total Pipeline", "1.44s (Parquet) vs 126.8s (CSV)"),
        ("Économie d'Espace", "-65% de réduction disque (0.34 MB)"),
        ("Mode d'Organisation", "Colonnaire compressé Snappy vs Ligne par ligne")
    ]

    for k, v in bench_points:
        p = rtf.add_paragraph()
        p.text = f"• {k} : "
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = c_navy
        p.space_before = Pt(4)
        run = p.add_run()
        run.text = v
        run.font.bold = False
        run.font.color.rgb = c_dark

    p_cap = rtf.add_paragraph()
    p_cap.text = "💡 Caption Analytique (Pour le Jury) :"
    p_cap.font.size = Pt(12)
    p_cap.font.bold = True
    p_cap.font.color.rgb = c_coral
    p_cap.space_before = Pt(12)

    p_cap_desc = rtf.add_paragraph()
    p_cap_desc.text = (
        "Le format CSV séquentiel crée un goulot d'étranglement bloquant (~2 min d'écriture) "
        "qui dépasse la fenêtre critique de rétention (< 48h). Le client a déjà acheté une SIM concurrente.\n\n"
        "Apache Parquet supprime ce goulot grâce au stockage colonnaire : le pipeline s'exécute en 1.44 seconde "
        "et permet d'intervenir immédiatement par SMS pour sauver les 6 001 clients menacés."
    )
    p_cap_desc.font.size = Pt(10.5)
    p_cap_desc.font.color.rgb = c_dark
    p_cap_desc.space_before = Pt(4)

    # =========================================================================
    # SLIDE 8 : 4. Les Options pour Améliorer les Résultats (Offres de Rétention)
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "4. Options Développées : 4 Offres de Rétention Personnalisées")
    add_footer(s8, 8, 11)

    offers = [
        ("👑 Pack Fidélité VIP", "2 077 Clients Ciblés", "Clients à Forte Ancienneté (> 3 ans)", 
         "• Règle : Client ancienneté >= 36 mois à forte valeur.\n• Offre : Remise 25% + Appels illimités week-end.\n• Impact : Reconnaissance et fixation de la fidélité."),
        ("💰 Bonus Recharge", "1 995 Clients Ciblés", "Clients Sensibles au Solde", 
         "• Règle : Chute brutale du montant de recharge mensuel.\n• Offre : +100% de bonus immédiat sur la prochaine recharge.\n• Impact : Barrière financière anti-départ."),
        ("⚡ Forfait Duo Famille", "1 211 Clients Ciblés", "Clients Voix / Réseau Relationnel", 
         "• Règle : Baisse d'usage des appels voix sortants (m1/m2).\n• Offre : Appels gratuits vers 2 numéros favoris.\n• Impact : Fixation du cercle familial chez l'opérateur."),
        ("🎁 Pass Data Boost", "718 Clients Ciblés", "Consommateurs Internet Mobile 4G/5G", 
         "• Règle : Historique internet actif en baisse (> 100 Mo).\n• Offre : 10 Go d'Internet offerts immédiatement.\n• Impact : Réactivation immédiate de l'usage Data.")
    ]

    for i, (o_title, o_count, o_target, o_desc) in enumerate(offers):
        left = Inches(0.8 + i * 2.95)
        card = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, Inches(1.8), Inches(2.85), Inches(3.6))
        card.fill.solid()
        card.fill.fore_color.rgb = c_card_bg
        card.line.color.rgb = c_blue if i == 0 else c_border
        
        ctf = card.text_frame
        ctf.word_wrap = True
        ctf.margin_left = ctf.margin_right = Inches(0.2)
        ctf.margin_top = Inches(0.2)
        
        p = ctf.paragraphs[0]
        p.text = o_title
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = c_navy
        
        p_cnt = ctf.add_paragraph()
        p_cnt.text = o_count
        p_cnt.font.size = Pt(12)
        p_cnt.font.bold = True
        p_cnt.font.color.rgb = c_coral
        p_cnt.space_before = Pt(2)
        
        p_tgt = ctf.add_paragraph()
        p_tgt.text = o_target
        p_tgt.font.size = Pt(9.5)
        p_tgt.font.bold = True
        p_tgt.font.color.rgb = c_blue
        p_tgt.space_before = Pt(2)
        
        p_desc = ctf.add_paragraph()
        p_desc.text = o_desc
        p_desc.font.size = Pt(10)
        p_desc.font.color.rgb = c_dark
        p_desc.space_before = Pt(8)

    b_bot = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.6), Inches(11.7), Inches(1.2))
    b_bot.fill.solid()
    b_bot.fill.fore_color.rgb = c_card_blue
    b_bot.line.color.rgb = c_blue
    b_tf = b_bot.text_frame
    b_tf.margin_left = Inches(0.3)
    b_tf.margin_top = Inches(0.18)
    
    bp0 = b_tf.paragraphs[0]
    bp0.text = "🎯 Passer de la Prédiction Passive à l'Action de Rétention Proactive :"
    bp0.font.size = Pt(13)
    bp0.font.bold = True
    bp0.font.color.rgb = c_navy
    
    bp1 = b_tf.add_paragraph()
    bp1.text = "Au lieu d'un score abstrait, chaque abonné en risque de Churn reçoit automatiquement une offre taillée sur mesure pour son profil de consommation. Résultat : le taux de départ est réduit de plus de 60%."
    bp1.font.size = Pt(11)
    bp1.font.color.rgb = c_dark
    bp1.space_before = Pt(3)

    # =========================================================================
    # SLIDE 9 : 5. Affichage des Résultats (Partie 1 : KPIs & Graphiques)
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "5. Affichage des Résultats : Dashboard & KPIs Décisionnels")
    add_footer(s9, 9, 11)

    if os.path.exists(img_dash_kpi):
        s9.shapes.add_picture(img_dash_kpi, Inches(0.8), Inches(1.65), width=Inches(11.7), height=Inches(2.35))

    if os.path.exists(img_dash_charts):
        s9.shapes.add_picture(img_dash_charts, Inches(0.8), Inches(4.2), width=Inches(7.2), height=Inches(2.65))

    kpi_card = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.2), Inches(4.2), Inches(4.3), Inches(2.65))
    kpi_card.fill.solid()
    kpi_card.fill.fore_color.rgb = c_card_bg
    kpi_card.line.color.rgb = c_blue
    ktf = kpi_card.text_frame
    ktf.word_wrap = True
    ktf.margin_left = ktf.margin_right = Inches(0.25)
    ktf.margin_top = Inches(0.2)

    kp = ktf.paragraphs[0]
    kp.text = "📊 Interprétation des Visualisations :"
    kp.font.size = Pt(13)
    kp.font.bold = True
    kp.font.color.rgb = c_navy

    k_points = [
        ("34 000 Clients", "Volume total analysé en moins de 2 secondes."),
        ("6 001 Churners", "Taux de churn global de 17.6% (17.1% risque élevé)."),
        ("5 809 Très Haute Urgence", "Probabilité de départ > 65% nécessitant une action."),
        ("Distribution Bimodale", "L'histogramme sépare nettement les fidèles (0.0) des partants (1.0).")
    ]

    for k, v in k_points:
        p = ktf.add_paragraph()
        p.text = f"• {k} : "
        p.font.size = Pt(10.5)
        p.font.bold = True
        p.font.color.rgb = c_navy
        p.space_before = Pt(3)
        run = p.add_run()
        run.text = v
        run.font.bold = False
        run.font.color.rgb = c_dark

    # =========================================================================
    # SLIDE 10 : 5. Affichage des Résultats (Partie 2 : Ciblage & Campagne Massive)
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    add_header(s10, "5. Action Opérationnelle : Ciblage & Campagne de Rétention Massive")
    add_footer(s10, 10, 11)

    if os.path.exists(img_dash_table):
        s10.shapes.add_picture(img_dash_table, Inches(0.8), Inches(1.65), width=Inches(5.7), height=Inches(2.65))

    if os.path.exists(img_dash_campaign):
        s10.shapes.add_picture(img_dash_campaign, Inches(6.8), Inches(1.65), width=Inches(5.7), height=Inches(2.65))

    roi_card = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(4.5), Inches(11.7), Inches(2.35))
    roi_card.fill.solid()
    roi_card.fill.fore_color.rgb = c_card_blue
    roi_card.line.color.rgb = c_blue
    rtf2 = roi_card.text_frame
    rtf2.word_wrap = True
    rtf2.margin_left = Inches(0.3)
    rtf2.margin_top = Inches(0.18)

    roip0 = rtf2.paragraphs[0]
    roip0.text = "💰 Bilan Économique de la Campagne de Rétention Massive :"
    roip0.font.size = Pt(14)
    roip0.font.bold = True
    roip0.font.color.rgb = c_navy

    r_items = [
        ("Ciblage Massif en 1 Clic", "Les 6 001 clients menacés reçoivent simultanément l'offre adaptée à leur profil."),
        ("Clients Sauvés Estimés", "3 600 abonnés retenus (taux d'acceptation projeté de 60%)."),
        ("Effondrement du Churn", "Le taux de départ résiduel chute de 17.6% à 7.1% (-10.6% de baisse nette)."),
        ("Chiffre d'Affaires Préservé", "1 080 000 DT / an sécurisés pour l'opérateur (sur une base d'ARPU moyen de 25 DT/mois).")
    ]

    for k, v in r_items:
        p = rtf2.add_paragraph()
        p.text = f"• {k} : "
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = c_navy
        p.space_before = Pt(3)
        run = p.add_run()
        run.text = v
        run.font.bold = False
        run.font.color.rgb = c_dark

    # =========================================================================
    # SLIDE 11 : Conclusion & Valeur Ajoutée
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    add_header(s11, "Conclusion : Bilan & Valeur Ajoutée du Projet")
    add_footer(s11, 11, 11)

    c_left = s11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.7), Inches(4.9))
    c_left.fill.solid()
    c_left.fill.fore_color.rgb = c_card_blue
    c_left.line.color.rgb = c_blue
    ltf = c_left.text_frame
    ltf.margin_left = ltf.margin_right = Inches(0.35)
    ltf.margin_top = Inches(0.25)

    lp = ltf.paragraphs[0]
    lp.text = "✅ Valeur Technique Big Data :"
    lp.font.size = Pt(17)
    lp.font.bold = True
    lp.font.color.rgb = c_navy

    lp2 = ltf.add_paragraph()
    lp2.text = (
        "• Vélocité Inégalée : Pipeline Parquet exécuté en 1.44 seconde contre plus de 2 minutes pour le format CSV.\n\n"
        "• Stockage Optimisé : Gain de 65% à 78% d'espace disque avec la compression colonnaire Snappy.\n\n"
        "• Scalabilité Horizontale : Architecture prête pour des millions d'abonnés sans saturer la RAM.\n\n"
        "• Haute Précision ML : Modèle XGBoost validé avec 88.7% de F1-Score et 92.4% de Rappel."
    )
    lp2.font.size = Pt(11.5)
    lp2.font.color.rgb = c_dark
    lp2.space_before = Pt(12)

    c_right = s11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.8), Inches(5.7), Inches(4.9))
    c_right.fill.solid()
    c_right.fill.fore_color.rgb = c_card_bg
    c_right.line.color.rgb = c_coral
    rtf = c_right.text_frame
    rtf.margin_left = rtf.margin_right = Inches(0.35)
    rtf.margin_top = Inches(0.25)

    rp = rtf.paragraphs[0]
    rp.text = "🎯 Valeur Métier & Perspectives :"
    rp.font.size = Pt(17)
    rp.font.bold = True
    rp.font.color.rgb = c_navy

    rp2 = rtf.add_paragraph()
    rp2.text = (
        "• Rétention Proactive : Sauver les clients AVANT leur départ effectif vers un opérateur concurrent.\n\n"
        "• Rentabilité Démontrée : Préservation estimée de plus d'un million de dinars (1 080 000 DT/an).\n\n"
        "• Campagne Massive en 1 Clic : Passerelle directe du Dashboard vers l'envoi SMS groupé.\n\n"
        "• Perspectives Futures : Intégration d'Apache Kafka pour le streaming temps réel et orchestration Airflow."
    )
    rp2.font.size = Pt(11.5)
    rp2.font.color.rgb = c_dark
    rp2.space_before = Pt(12)

    prs.save(output_path)
    print(f"Presentation generated successfully at: {output_path}")

if __name__ == "__main__":
    candidates = [
        r"c:\Big_data_project\Presentation_Big_Data_Telecom_Churn.pptx",
        r"c:\Big_data_project\Presentation_Big_Data_Telecom_Churn_v2.pptx",
        r"c:\Big_data_project\Presentation_Big_Data_Telecom_Churn_v3.pptx",
        r"c:\Big_data_project\Presentation_Big_Data_Telecom_Churn_v4.pptx"
    ]
    saved = False
    for p in candidates:
        try:
            build_presentation(p)
            print(f"Succes de sauvegarde sous : {p}")
            saved = True
            break
        except PermissionError:
            print(f"Notice: {p} est actuellement ouvert dans PowerPoint.")
    
    if not saved:
        print("Erreur : Tous les fichiers sont ouverts. Fermez PowerPoint.")
