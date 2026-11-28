import os
import sys
import shutil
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

    # =========================================================================
    # PALETTE GRAPHIQUE OFFICIELLE (Dark Navy & Vibrant Accents)
    # Identique aux slides sources du projet
    # =========================================================================
    c_bg         = RGBColor(10, 22, 40)       # #0A1628 - Fond sombre principal
    c_card       = RGBColor(16, 33, 58)       # #10213A - Fond cartes sombres
    c_card_light = RGBColor(22, 44, 76)       # #162C4C - Fond carte surbrillance
    c_cyan       = RGBColor(0, 197, 174)      # #00C5AE - Cyan signature du projet
    c_blue       = RGBColor(66, 153, 225)     # #4299E1 - Bleu télécom
    c_coral      = RGBColor(255, 122, 89)     # #FF7A59 - Corail alerte / focus
    c_green      = RGBColor(16, 185, 129)     # #10B981 - Vert succès / ROI
    c_red        = RGBColor(239, 68, 68)      # #EF4444 - Rouge churn
    c_border     = RGBColor(30, 58, 95)       # #1E3A5F - Bordure subtile
    c_border_cyan= RGBColor(0, 160, 140)      # Bordure cyan
    c_white      = RGBColor(255, 255, 255)    # Titres principaux
    c_text_sub   = RGBColor(203, 213, 224)    # #CBD5E0 - Texte secondaire
    c_gray       = RGBColor(148, 163, 184)    # #94A3B8 - Texte neutre

    # Répertoire des images du projet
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

    def add_header(slide, title_text, category_text="SOLUTION BIG DATA"):
        # Fond sombre uniforme
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
        bg.fill.solid()
        bg.fill.fore_color.rgb = c_bg
        bg.line.fill.background()

        # En-tête : Catégorie + Titre
        tx_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.25), Inches(11.733), Inches(0.95))
        tf = tx_box.text_frame
        tf.word_wrap = True
        
        p0 = tf.paragraphs[0]
        p0.text = category_text.upper()
        p0.font.size = Pt(11)
        p0.font.bold = True
        p0.font.color.rgb = c_cyan

        p1 = tf.add_paragraph()
        p1.text = title_text
        p1.font.size = Pt(21)
        p1.font.bold = True
        p1.font.color.rgb = c_white
        p1.space_before = Pt(2)

        # Ligne de séparation cyan signature
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.28), Inches(11.733), Inches(0.03))
        line.fill.solid()
        line.fill.fore_color.rgb = c_cyan
        line.line.fill.background()

    def add_footer(slide, slide_num, total_slides=12):
        footer_box = slide.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(11.733), Inches(0.35))
        tf = footer_box.text_frame
        p = tf.paragraphs[0]
        p.text = f"Solution Big Data : Prédiction du Churn Télécom & Rétention Proactive  |  Ahmed Channoufi  |  Slide {slide_num}/{total_slides}"
        p.font.size = Pt(9.5)
        p.font.color.rgb = c_gray

    # =========================================================================
    # SLIDE 1 : Page de Garde (Titre du Projet)
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = c_bg
    bg1.line.fill.background()

    # Décoration d'arrière-plan
    accent_bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.2), Inches(0.12), Inches(3.6))
    accent_bar.fill.solid()
    accent_bar.fill.fore_color.rgb = c_cyan
    accent_bar.line.fill.background()

    tbox = s1.shapes.add_textbox(Inches(1.2), Inches(1.15), Inches(11.3), Inches(3.8))
    tf1 = tbox.text_frame
    tf1.word_wrap = True

    p0 = tf1.paragraphs[0]
    p0.text = "PROJET BIG DATA & MACHINE LEARNING APPLIQUÉ"
    p0.font.size = Pt(13)
    p0.font.bold = True
    p0.font.color.rgb = c_cyan

    p1 = tf1.add_paragraph()
    p1.text = "Solution Big Data pour la Prédiction\net la Rétention du Churn Télécom"
    p1.font.size = Pt(30)
    p1.font.bold = True
    p1.font.color.rgb = c_white
    p1.space_before = Pt(8)

    p2 = tf1.add_paragraph()
    p2.text = "Pipeline Haute Vélocité, Stockage Apache Parquet & Campagnes de Rétention Proactives"
    p2.font.size = Pt(16)
    p2.font.color.rgb = c_blue
    p2.space_before = Pt(10)

    # Carte Présentation
    cbox = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.2), Inches(4.8), Inches(10.9), Inches(1.6))
    cbox.fill.solid()
    cbox.fill.fore_color.rgb = c_card
    cbox.line.color.rgb = c_border_cyan
    ctf = cbox.text_frame
    ctf.margin_top = Inches(0.2)
    ctf.margin_left = Inches(0.3)
    
    cp1 = ctf.paragraphs[0]
    cp1.text = "Réalisé par : Ahmed Channoufi"
    cp1.font.size = Pt(15)
    cp1.font.bold = True
    cp1.font.color.rgb = c_white
    
    cp2 = ctf.add_paragraph()
    cp2.text = "Objectif Concret : Résoudre le goulot d'étranglement des données massives pour intercepter le départ des abonnés avant 48h."
    cp2.font.size = Pt(11.5)
    cp2.font.color.rgb = c_text_sub
    cp2.space_before = Pt(4)

    cp3 = ctf.add_paragraph()
    cp3.text = "Technologies Clés : Apache Parquet (Snappy), XGBoost (F1: 88.7%), PySpark / Data Lake Partitionné, Streamlit."
    cp3.font.size = Pt(11)
    cp3.font.bold = True
    cp3.font.color.rgb = c_cyan
    cp3.space_before = Pt(4)

    # =========================================================================
    # SLIDE 2 : Comprendre le Phénomène Churn (Volontaire vs Involontaire)
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "Comprendre le Phénomène Churn Télécom", "PROBLÉMATIQUE MÉTIER")
    add_footer(s2, 2, 12)

    # Photo (Gauche)
    if os.path.exists(img_churn_phenomene):
        s2.shapes.add_picture(img_churn_phenomene, Inches(0.8), Inches(1.6), width=Inches(6.6), height=Inches(5.0))

    # Description du Projet (Droite)
    box2 = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.7), Inches(1.6), Inches(4.8), Inches(5.0))
    box2.fill.solid()
    box2.fill.fore_color.rgb = c_card
    box2.line.color.rgb = c_border_cyan
    b2_tf = box2.text_frame
    b2_tf.word_wrap = True
    b2_tf.margin_left = b2_tf.margin_right = Inches(0.28)
    b2_tf.margin_top = Inches(0.25)

    bp0 = b2_tf.paragraphs[0]
    bp0.text = "🎯 Cœur de la Solution : Le Churn Volontaire"
    bp0.font.size = Pt(14)
    bp0.font.bold = True
    bp0.font.color.rgb = c_cyan

    b2_items = [
        ("• Churn Involontaire :", "Coupure administrative décidée par l'opérateur (fraude, contentieux, impayé). Ce n'est pas une opportunité marketing."),
        ("• Churn Volontaire (Focus) :", "L'abonné choisit délibérément de résilier ou d'abandonner sa carte pour acheter une SIM concurrente."),
        ("• Le Problème Réel :", "L'attrition silencieuse. Le client ne prévient pas : son usage baisse progressivement avant la rupture définitive."),
        ("• La Solution du Projet :", "Détecter les signaux faibles comportementaux dans les données de consommation pour déclencher une action de rétention AVANT le départ effectif.")
    ]

    for title, desc in b2_items:
        p = b2_tf.add_paragraph()
        p.text = title
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = c_coral if "Focus" in title else c_white
        p.space_before = Pt(8)

        p2 = b2_tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(10)
        p2.font.color.rgb = c_text_sub
        p2.space_before = Pt(2)

    # =========================================================================
    # SLIDE 3 : Le Double Défi : Économique & Technique
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "Le Double Défi Télécom : Économique et Big Data", "ENJEUX INDUSTRIELS")
    add_footer(s3, 3, 12)

    # Photo (Gauche)
    if os.path.exists(img_double_defi):
        s3.shapes.add_picture(img_double_defi, Inches(0.8), Inches(1.6), width=Inches(6.6), height=Inches(5.0))

    # Description du Projet (Droite)
    box3 = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.7), Inches(1.6), Inches(4.8), Inches(5.0))
    box3.fill.solid()
    box3.fill.fore_color.rgb = c_card
    box3.line.color.rgb = c_border
    b3_tf = box3.text_frame
    b3_tf.word_wrap = True
    b3_tf.margin_left = b3_tf.margin_right = Inches(0.28)
    b3_tf.margin_top = Inches(0.25)

    bp0 = b3_tf.paragraphs[0]
    bp0.text = "💡 Pourquoi les Solutions Classiques Échouent :"
    bp0.font.size = Pt(14)
    bp0.font.bold = True
    bp0.font.color.rgb = c_cyan

    b3_items = [
        ("1. Règle Économique des Télécoms :", "Conserver un abonné existant coûte 5 à 7 fois moins cher que d'en recruter un nouveau. Chaque départ est une perte sèche de chiffre d'affaires récurrent."),
        ("2. Obstacle Big Data :", "Un opérateur traite des dizaines de millions de transactions mensuelles (appels, internet, recharges). L'analyse manuelle ou sur Excel est strictement impossible (saturation mémoire MemoryError)."),
        ("3. La Réponse de notre Projet :", "Remplacer les processus manuels par un pipeline automatisé de Big Data capable d'analyser l'intégralité du parc d'abonnés en quelques secondes.")
    ]

    for title, desc in b3_items:
        p = b3_tf.add_paragraph()
        p.text = title
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = c_blue if "1" in title else (c_coral if "2" in title else c_green)
        p.space_before = Pt(8)

        p2 = b3_tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(10)
        p2.font.color.rgb = c_text_sub
        p2.space_before = Pt(2)

    # =========================================================================
    # SLIDE 4 : Cartographie des 6 Sources de Données Télécom
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "Les Données du Projet : Cartographie des 6 Sources", "VARIÉTÉ DES DONNÉES")
    add_footer(s4, 4, 12)

    # Photo (Gauche)
    if os.path.exists(img_6_sources):
        s4.shapes.add_picture(img_6_sources, Inches(0.8), Inches(1.6), width=Inches(6.6), height=Inches(5.0))

    # Description du Projet (Droite)
    box4 = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.7), Inches(1.6), Inches(4.8), Inches(5.0))
    box4.fill.solid()
    box4.fill.fore_color.rgb = c_card
    box4.line.color.rgb = c_border_cyan
    b4_tf = box4.text_frame
    b4_tf.word_wrap = True
    b4_tf.margin_left = b4_tf.margin_right = Inches(0.28)
    b4_tf.margin_top = Inches(0.25)

    bp0 = b4_tf.paragraphs[0]
    bp0.text = "🔀 Fusion des Silos en Table Analytique :"
    bp0.font.size = Pt(14)
    bp0.font.bold = True
    bp0.font.color.rgb = c_cyan

    sources_points = [
        ("• cible.csv :", "Référentiel des 34 000 contrats clients et étiquette historique de Churn."),
        ("• sortant.csv & entrant.csv :", "Volumes, durées et fréquences des appels voix et SMS émis/reçus."),
        ("• data.csv :", "Consommation internet mobile 4G/5G par session."),
        ("• recharge.csv & ussd.csv :", "Montants rechargés et souscriptions forfaits par code USSD."),
        ("• La Valeur Ajoutée (46 Features) :", "Calcul d'indicateurs RFM (Récence, Fréquence, Montant) et de tendances glissantes (ratio m0 vs moyenne m1/m2) révélant la désaffection client.")
    ]

    for title, desc in sources_points:
        p = b4_tf.add_paragraph()
        p.text = title
        p.font.size = Pt(10.5)
        p.font.bold = True
        p.font.color.rgb = c_coral if "Valeur" in title else c_white
        p.space_before = Pt(6)

        p2 = b4_tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(9.5)
        p2.font.color.rgb = c_text_sub
        p2.space_before = Pt(1)

    # =========================================================================
    # SLIDE 5 : La Problématique Big Data : Le Goulot d'Étranglement & Vélocité
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "La Problématique Big Data : Le Facteur Vélocité (< 48h)", "CONTRAINTES TECHNIQUES")
    add_footer(s5, 5, 12)

    # Colonne Gauche : 3 Cartes graphiques illustrant les 3V
    v_cards = [
        ("📦 1. Volume Massif", "Des Millions de Transactions / Jour", "Saturation mémoire immédiate des outils classiques (MemoryError sur PC standard).", c_blue),
        ("🔀 2. Variété Hétérogène", "6 Silos de Données Disparates", "Formats, fréquences et schémas différents à aligner pour 34 000 contrats.", c_cyan),
        ("⚡ 3. Vélocité & Fenêtre < 48h", "La Fenêtre d'Intervention Critique", "Le client qui décide de partir achète une SIM concurrente en moins de 48 heures.", c_coral)
    ]

    for i, (v_title, v_sub, v_desc, v_color) in enumerate(v_cards):
        top_pos = Inches(1.6 + i * 1.65)
        c_box = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), top_pos, Inches(6.5), Inches(1.5))
        c_box.fill.solid()
        c_box.fill.fore_color.rgb = c_card
        c_box.line.color.rgb = v_color
        
        c_tf = c_box.text_frame
        c_tf.word_wrap = True
        c_tf.margin_left = c_tf.margin_right = Inches(0.22)
        c_tf.margin_top = Inches(0.12)
        
        p = c_tf.paragraphs[0]
        p.text = v_title
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = v_color
        
        p2 = c_tf.add_paragraph()
        p2.text = v_sub
        p2.font.size = Pt(10)
        p2.font.bold = True
        p2.font.color.rgb = c_white
        p2.space_before = Pt(1)
        
        p3 = c_tf.add_paragraph()
        p3.text = v_desc
        p3.font.size = Pt(9.5)
        p3.font.color.rgb = c_text_sub
        p3.space_before = Pt(2)

    # Colonne Droite : Description Projet
    box5 = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.6), Inches(1.6), Inches(4.9), Inches(5.0))
    box5.fill.solid()
    box5.fill.fore_color.rgb = c_card
    box5.line.color.rgb = c_coral
    b5_tf = box5.text_frame
    b5_tf.word_wrap = True
    b5_tf.margin_left = b5_tf.margin_right = Inches(0.28)
    b5_tf.margin_top = Inches(0.25)

    bp0 = b5_tf.paragraphs[0]
    bp0.text = "⚠️ Pourquoi la Vélocité Décide du Succès :"
    bp0.font.size = Pt(14)
    bp0.font.bold = True
    bp0.font.color.rgb = c_coral

    b5_points = [
        ("• La Réalité du Marché Télécom :", "Le marché est saturé. Un client insatisfait ne réclame pas : il bascule vers une offre concurrente en moins de 48 heures."),
        ("• Le Goulot d'Étranglement CSV :", "Les formats texte séquentiels comme le CSV prennent plus de 2 minutes pour écrire quelques mégaoctets. À l'échelle de millions d'abonnés, cela prendrait des heures."),
        ("• Conséquence Catastrophique :", "La prédiction arrive trop tard : le client a déjà jeté sa SIM et le chiffre d'affaires est irrémédiablement perdu."),
        ("• Notre Solution :", "Éliminer le CSV et bâtir un pipeline sub-seconde pour contacter l'abonné dans sa fenêtre critique de décision.")
    ]

    for title, desc in b5_points:
        p = b5_tf.add_paragraph()
        p.text = title
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = c_white
        p.space_before = Pt(8)

        p2 = b5_tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(10)
        p2.font.color.rgb = c_text_sub
        p2.space_before = Pt(2)

    # =========================================================================
    # SLIDE 6 : Architecture de la Solution : Pipeline End-to-End & XGBoost
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "Architecture de la Solution : Pipeline End-to-End & XGBoost", "ARCHITECTURE TECHNIQUE")
    add_footer(s6, 6, 12)

    # 4 Étapes Visuelles (Gauche)
    stages = [
        ("Étape 1 : Ingestion Data Lake (Bronze & Silver)", "Stockage optimisé en Apache Parquet binaire. Élimination totale des goulots CSV.", c_blue),
        ("Étape 2 : Ingestion Directe Modèle (Zero CSV)", "Le modèle XGBoost lit directement les colonnes Parquet nécessaires en RAM.", c_cyan),
        ("Étape 3 : Inférence Sub-Seconde & Score Churn", "Calcul des probabilités de départ en 0.05 seconde (~416 000 abonnés / seconde).", c_coral),
        ("Étape 4 : Déclenchement Rétention & Export Gold", "Attribution de l'offre personnalisée et sauvegarde Parquet pour le Dashboard.", c_green)
    ]

    for i, (st_title, st_desc, st_color) in enumerate(stages):
        top_pos = Inches(1.6 + i * 1.25)
        st_box = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), top_pos, Inches(6.5), Inches(1.15))
        st_box.fill.solid()
        st_box.fill.fore_color.rgb = c_card
        st_box.line.color.rgb = st_color
        
        st_tf = st_box.text_frame
        st_tf.word_wrap = True
        st_tf.margin_left = Inches(0.2)
        st_tf.margin_top = Inches(0.1)
        
        p = st_tf.paragraphs[0]
        p.text = st_title
        p.font.size = Pt(11.5)
        p.font.bold = True
        p.font.color.rgb = st_color
        
        p2 = st_tf.add_paragraph()
        p2.text = st_desc
        p2.font.size = Pt(9.5)
        p2.font.color.rgb = c_text_sub
        p2.space_before = Pt(2)

    # Spécifications ML & Solution (Droite)
    box6 = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.6), Inches(1.6), Inches(4.9), Inches(5.0))
    box6.fill.solid()
    box6.fill.fore_color.rgb = c_card
    box6.line.color.rgb = c_cyan
    b6_tf = box6.text_frame
    b6_tf.word_wrap = True
    b6_tf.margin_left = b6_tf.margin_right = Inches(0.28)
    b6_tf.margin_top = Inches(0.22)

    bp0 = b6_tf.paragraphs[0]
    bp0.text = "🎯 Spécifications du Moteur Prédictif :"
    bp0.font.size = Pt(14)
    bp0.font.bold = True
    bp0.font.color.rgb = c_cyan

    ml_specs = [
        ("Algorithme Retenu :", "XGBoost (eXtreme Gradient Boosting) optimisé pour données tabulaires hétérogènes."),
        ("46 Variables Comportementales :", "Métriques consolidées d'appels, data, recharges et ratios de baisse glissante."),
        ("F1-Score Exceptionnel :", "88.69 % (Équilibre maximal entre détection et budget)."),
        ("Rappel (Recall) Élevé :", "92.37 % (Intercepte plus de 92 départs réels sur 100)."),
        ("Précision Métier :", "85.29 % (Évite les dépenses d'offres inutiles)."),
        ("Cadence d'Inférence :", "0.05 seconde pour 34 000 clients (~416 000 clt/s).")
    ]

    for title, desc in ml_specs:
        p = b6_tf.add_paragraph()
        p.text = title
        p.font.size = Pt(10.5)
        p.font.bold = True
        p.font.color.rgb = c_white
        p.space_before = Pt(5)

        p2 = b6_tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(9.5)
        p2.font.color.rgb = c_text_sub
        p2.space_before = Pt(1)

    # =========================================================================
    # SLIDE 7 : Validation du Modèle : Test Split 20% vs Données Réelles Inédites
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "Validation du Modèle : Test Split (20%) vs Données Inédites", "PERFORMANCE COMPARÉE")
    add_footer(s7, 7, 12)

    # Carte Gauche : 20% Test Split
    c_split = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.6), Inches(5.7), Inches(4.2))
    c_split.fill.solid()
    c_split.fill.fore_color.rgb = c_card
    c_split.line.color.rgb = c_blue
    sp_tf = c_split.text_frame
    sp_tf.word_wrap = True
    sp_tf.margin_left = sp_tf.margin_right = Inches(0.25)
    sp_tf.margin_top = Inches(0.18)

    p0 = sp_tf.paragraphs[0]
    p0.text = "🧪 1. Évaluation Supervisée (Split 20% Test)"
    p0.font.size = Pt(13.5)
    p0.font.bold = True
    p0.font.color.rgb = c_blue

    sub_p = sp_tf.add_paragraph()
    sub_p.text = "Validation sur 6 800 clients étiquetés (vérité terrain connue) :"
    sub_p.font.size = Pt(10)
    sub_p.font.color.rgb = c_gray
    sub_p.space_before = Pt(2)

    sp_metrics = [
        ("F1-Score Global :", "88.69 %", "Métrique reine équilibrant détection et coût."),
        ("Rappel (Recall) :", "92.37 %", "Détecte plus de 92 vrais départs sur 100."),
        ("Précision :", "85.29 %", "85% des alertes sont de vrais départs (peu de faux positifs)."),
        ("Seuil Optimal :", "0.50", "Calibré pour maximiser le F1 sur le jeu de test.")
    ]

    for title, val, desc in sp_metrics:
        p = sp_tf.add_paragraph()
        p.text = f"{title} "
        p.font.size = Pt(10.5)
        p.font.bold = True
        p.font.color.rgb = c_white
        p.space_before = Pt(5)
        
        r = p.add_run()
        r.text = val
        r.font.bold = True
        r.font.color.rgb = c_cyan

        p2 = sp_tf.add_paragraph()
        p2.text = f"  └ {desc}"
        p2.font.size = Pt(9)
        p2.font.color.rgb = c_text_sub

    # Carte Droite : Unseen Data Production
    c_prod = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.6), Inches(5.7), Inches(4.2))
    c_prod.fill.solid()
    c_prod.fill.fore_color.rgb = c_card
    c_prod.line.color.rgb = c_coral
    pr_tf = c_prod.text_frame
    pr_tf.word_wrap = True
    pr_tf.margin_left = pr_tf.margin_right = Inches(0.25)
    pr_tf.margin_top = Inches(0.18)

    p0 = pr_tf.paragraphs[0]
    p0.text = "🚀 2. Déploiement en Production (Données Inédites)"
    p0.font.size = Pt(13.5)
    p0.font.bold = True
    p0.font.color.rgb = c_coral

    sub_p = pr_tf.add_paragraph()
    sub_p.text = "Validation en aveugle sur le lot de Février 2026 sans labels :"
    sub_p.font.size = Pt(10)
    sub_p.font.color.rgb = c_gray
    sub_p.space_before = Pt(2)

    pr_metrics = [
        ("Volume Analysé :", "34 000 Clients", "Ensemble du parc actif du mois."),
        ("Temps d'Inférence :", "0.05 seconde", "Cadence de ~416 000 prédictions / sec."),
        ("Clients Churn Détectés :", "6 001 abonnés", "17.65 % du parc (taux cohérent avec l'historique ~18%)."),
        ("Haute Urgence (>65%) :", "5 809 abonnés", "Cible prioritaire pour les offres de rétention immédiates.")
    ]

    for title, val, desc in pr_metrics:
        p = pr_tf.add_paragraph()
        p.text = f"{title} "
        p.font.size = Pt(10.5)
        p.font.bold = True
        p.font.color.rgb = c_white
        p.space_before = Pt(5)
        
        r = p.add_run()
        r.text = val
        r.font.bold = True
        r.font.color.rgb = c_coral

        p2 = pr_tf.add_paragraph()
        p2.text = f"  └ {desc}"
        p2.font.size = Pt(9)
        p2.font.color.rgb = c_text_sub

    # Bandeau Inférieur : Preuve de Robustesse
    b_bot7 = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.95), Inches(11.7), Inches(0.95))
    b_bot7.fill.solid()
    b_bot7.fill.fore_color.rgb = c_card
    b_bot7.line.color.rgb = c_green
    b7_tf = b_bot7.text_frame
    b7_tf.margin_left = Inches(0.25)
    b7_tf.margin_top = Inches(0.12)

    bp0 = b7_tf.paragraphs[0]
    bp0.text = "🎯 Preuve pour le Jury : Stabilité Parfaite & Zéro Overfitting"
    bp0.font.size = Pt(11.5)
    bp0.font.bold = True
    bp0.font.color.rgb = c_green

    bp1 = b7_tf.add_paragraph()
    bp1.text = "Le taux de churn prédit sur les données inédites (17.65%) est parfaitement conforme à la prévalence historique du jeu d'entraînement (~18%). Cette stabilité statistique prouve que le modèle généralise de manière robuste sans aucun surapprentissage."
    bp1.font.size = Pt(10)
    bp1.font.color.rgb = c_text_sub
    bp1.space_before = Pt(2)

    # =========================================================================
    # SLIDE 8 : La Solution Technique : Benchmark Apache Parquet vs CSV
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "La Solution au Goulot : Benchmark Apache Parquet vs CSV", "OPTIMISATION BIG DATA")
    add_footer(s8, 8, 12)

    # Photos réelles des terminaux (Gauche)
    if os.path.exists(img_csv_bench):
        # CSV Card
        csv_b = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.6), Inches(6.5), Inches(2.35))
        csv_b.fill.solid()
        csv_b.fill.fore_color.rgb = c_card
        csv_b.line.color.rgb = c_red
        c_tf = csv_b.text_frame
        c_tf.margin_left = Inches(0.2)
        c_tf.margin_top = Inches(0.08)
        cp = c_tf.paragraphs[0]
        cp.text = "🔴 Approche Traditionnelle : Écriture CSV (124.50 s)"
        cp.font.size = Pt(11)
        cp.font.bold = True
        cp.font.color.rgb = c_red

        s8.shapes.add_picture(img_csv_bench, Inches(0.95), Inches(2.05), width=Inches(6.2), height=Inches(1.2))

        cp_sub = c_tf.add_paragraph()
        cp_sub.text = "⏱️ Temps d'écriture : 124.50 s (~2 min 06 s)  |  Taille : 0.94 MB"
        cp_sub.font.size = Pt(9.5)
        cp_sub.font.color.rgb = c_text_sub
        cp_sub.space_before = Pt(76)

    if os.path.exists(img_parquet_bench):
        # Parquet Card
        parq_b = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(4.25), Inches(6.5), Inches(2.35))
        parq_b.fill.solid()
        parq_b.fill.fore_color.rgb = c_card
        parq_b.line.color.rgb = c_green
        p_tf = parq_b.text_frame
        p_tf.margin_left = Inches(0.2)
        p_tf.margin_top = Inches(0.08)
        pp = p_tf.paragraphs[0]
        pp.text = "🟢 Approche Big Data : Stockage Apache Parquet (0.019 s)"
        pp.font.size = Pt(11)
        pp.font.bold = True
        pp.font.color.rgb = c_green

        s8.shapes.add_picture(img_parquet_bench, Inches(0.95), Inches(4.7), width=Inches(6.2), height=Inches(1.2))

        pp_sub = p_tf.add_paragraph()
        pp_sub.text = "⚡ Temps d'écriture : 0.019 s (Instantané)  |  Taille : 0.34 MB (-65%)"
        pp_sub.font.size = Pt(9.5)
        pp_sub.font.color.rgb = c_text_sub
        pp_sub.space_before = Pt(76)

    # Description du Projet & Gains Chiffrés (Droite)
    box8 = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.6), Inches(1.6), Inches(4.9), Inches(5.0))
    box8.fill.solid()
    box8.fill.fore_color.rgb = c_card
    box8.line.color.rgb = c_cyan
    b8_tf = box8.text_frame
    b8_tf.word_wrap = True
    b8_tf.margin_left = b8_tf.margin_right = Inches(0.28)
    b8_tf.margin_top = Inches(0.2)

    bp0 = b8_tf.paragraphs[0]
    bp0.text = "⚡ Gains Réels Mesurés du Projet :"
    bp0.font.size = Pt(14)
    bp0.font.bold = True
    bp0.font.color.rgb = c_cyan

    b8_metrics = [
        ("Données Entrée (fevrier_2026) :", "16.41 MB ➔ 4.52 MB (-72.5%)"),
        ("Données Sortie (predictions) :", "0.94 MB ➔ 0.34 MB (-65.0%)"),
        ("Vitesse d'Écriture Disque :", "124.50s ➔ 0.019s (6 552x plus rapide !)"),
        ("Temps Total Pipeline :", "126.8s ➔ 1.44s (88x plus rapide)")
    ]

    for title, val in b8_metrics:
        p = b8_tf.add_paragraph()
        p.text = f"• {title} "
        p.font.size = Pt(10)
        p.font.bold = True
        p.font.color.rgb = c_white
        p.space_before = Pt(4)
        r = p.add_run()
        r.text = val
        r.font.bold = True
        r.font.color.rgb = c_cyan

    p_cap = b8_tf.add_paragraph()
    p_cap.text = "💡 Pourquoi cette Solution est Vitale :"
    p_cap.font.size = Pt(11.5)
    p_cap.font.bold = True
    p_cap.font.color.rgb = c_coral
    p_cap.space_before = Pt(10)

    p_cap_desc = b8_tf.add_paragraph()
    p_cap_desc.text = (
        "Le format CSV séquentiel créait un blocage critique (~2 minutes) "
        "qui dépassait la fenêtre de réaction commerciale (< 48h).\n\n"
        "Grâce au stockage colonnaire Apache Parquet compressé Snappy, notre pipeline traite 34 000 clients "
        "en 1.44 seconde, permettant de déclencher les SMS de rétention immédiatement pour sauver les abonnés menacés."
    )
    p_cap_desc.font.size = Pt(9.5)
    p_cap_desc.font.color.rgb = c_text_sub
    p_cap_desc.space_before = Pt(3)

    # =========================================================================
    # SLIDE 9 : La Solution Marketing : 4 Offres de Rétention Ciblées
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "La Solution Métier : 4 Offres de Rétention Personnalisées", "STRATÉGIE MARKETING PROACTIVE")
    add_footer(s9, 9, 12)

    offers = [
        ("👑 Pack Fidélité VIP", "2 077 Clients Ciblés", "Clients à Forte Ancienneté (> 3 ans)", 
         "• Règle : Client ancienneté >= 36 mois à forte valeur.\n• Offre : Remise 25% + Appels illimités week-end.\n• Impact : Reconnaissance et fixation de la fidélité.", c_blue),
        ("💰 Bonus Recharge", "1 995 Clients Ciblés", "Clients Sensibles au Solde", 
         "• Règle : Chute brutale du montant de recharge mensuel.\n• Offre : +100% de bonus immédiat sur la prochaine recharge.\n• Impact : Barrière financière anti-départ.", c_coral),
        ("⚡ Forfait Duo Famille", "1 211 Clients Ciblés", "Clients Voix / Cercle Relationnel", 
         "• Règle : Baisse d'usage des appels voix sortants (m1/m2).\n• Offre : Appels gratuits vers 2 numéros favoris.\n• Impact : Fixation du cercle relationnel chez l'opérateur.", c_cyan),
        ("🎁 Pass Data Boost", "718 Clients Ciblés", "Consommateurs Internet Mobile 4G/5G", 
         "• Règle : Historique internet actif en baisse (> 100 Mo).\n• Offre : 10 Go d'Internet offerts immédiatement.\n• Impact : Réactivation immédiate de l'usage Data.", c_green)
    ]

    for i, (o_title, o_count, o_target, o_desc, o_color) in enumerate(offers):
        left_pos = Inches(0.8 + i * 2.95)
        card = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left_pos, Inches(1.6), Inches(2.85), Inches(3.7))
        card.fill.solid()
        card.fill.fore_color.rgb = c_card
        card.line.color.rgb = o_color
        
        ctf = card.text_frame
        ctf.word_wrap = True
        ctf.margin_left = ctf.margin_right = Inches(0.18)
        ctf.margin_top = Inches(0.18)
        
        p = ctf.paragraphs[0]
        p.text = o_title
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = o_color
        
        p_cnt = ctf.add_paragraph()
        p_cnt.text = o_count
        p_cnt.font.size = Pt(11.5)
        p_cnt.font.bold = True
        p_cnt.font.color.rgb = c_white
        p_cnt.space_before = Pt(2)
        
        p_tgt = ctf.add_paragraph()
        p_tgt.text = o_target
        p_tgt.font.size = Pt(9)
        p_tgt.font.bold = True
        p_tgt.font.color.rgb = c_gray
        p_tgt.space_before = Pt(2)
        
        p_desc = ctf.add_paragraph()
        p_desc.text = o_desc
        p_desc.font.size = Pt(9.5)
        p_desc.font.color.rgb = c_text_sub
        p_desc.space_before = Pt(8)

    # Bandeau Rétention Active
    b_bot9 = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.5), Inches(11.7), Inches(1.3))
    b_bot9.fill.solid()
    b_bot9.fill.fore_color.rgb = c_card
    b_bot9.line.color.rgb = c_cyan
    b9_tf = b_bot9.text_frame
    b9_tf.margin_left = Inches(0.3)
    b9_tf.margin_top = Inches(0.18)
    
    bp0 = b9_tf.paragraphs[0]
    bp0.text = "🎯 Passer de la Prédiction Passive à l'Action de Rétention Concrète :"
    bp0.font.size = Pt(13)
    bp0.font.bold = True
    bp0.font.color.rgb = c_cyan
    
    bp1 = b9_tf.add_paragraph()
    bp1.text = "Détecter le churn ne sert à rien si l'on ne résout pas la cause d'insatisfaction. Notre pipeline associe à chaque profil d'abonné en risque l'offre commerciale exacte qui neutralise son motif de départ, maximisant le taux d'acceptation de fidélisation."
    bp1.font.size = Pt(10.5)
    bp1.font.color.rgb = c_text_sub
    bp1.space_before = Pt(3)

    # =========================================================================
    # SLIDE 10 : Restitution des Résultats : Dashboard Streamlit & Visualisations
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    add_header(s10, "Restitution des Résultats : Dashboard Décisionnel", "SUPERVISION DU PARC")
    add_footer(s10, 10, 12)

    # Photos Dashboard (Gauche)
    if os.path.exists(img_dash_kpi):
        s10.shapes.add_picture(img_dash_kpi, Inches(0.8), Inches(1.6), width=Inches(6.6), height=Inches(2.2))

    if os.path.exists(img_dash_charts):
        s10.shapes.add_picture(img_dash_charts, Inches(0.8), Inches(3.95), width=Inches(6.6), height=Inches(2.85))

    # Description du Projet (Droite)
    box10 = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.6), Inches(1.6), Inches(4.9), Inches(5.2))
    box10.fill.solid()
    box10.fill.fore_color.rgb = c_card
    box10.line.color.rgb = c_cyan
    b10_tf = box10.text_frame
    b10_tf.word_wrap = True
    b10_tf.margin_left = b10_tf.margin_right = Inches(0.28)
    b10_tf.margin_top = Inches(0.2)

    bp0 = b10_tf.paragraphs[0]
    bp0.text = "📊 Interprétation des Visualisations :"
    bp0.font.size = Pt(14)
    bp0.font.bold = True
    bp0.font.color.rgb = c_cyan

    dash_points = [
        ("34 000 Clients Analysés :", "Traitement complet du parc mensuel en 1.44 seconde sans surchauffe de la mémoire."),
        ("6 001 Churners Détectés :", "Taux de churn global de 17.65 % (17.1 % classés en risque critique élevé)."),
        ("5 809 Abonnés en Haute Urgence :", "Probabilité de rupture > 65 % nécessitant un déclenchement prioritaire des offres."),
        ("Distribution Bimodale Nette :", "L'histogramme de probabilités sépare nettement les fidèles (proches de 0.0) des partants (proches de 1.0), confirmant la netteté des décisions de l'algorithme XGBoost.")
    ]

    for title, desc in dash_points:
        p = b10_tf.add_paragraph()
        p.text = title
        p.font.size = Pt(10.5)
        p.font.bold = True
        p.font.color.rgb = c_white
        p.space_before = Pt(6)

        p2 = b10_tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(9.5)
        p2.font.color.rgb = c_text_sub
        p2.space_before = Pt(1)

    # =========================================================================
    # SLIDE 11 : Action Opérationnelle : Campagne Massive SMS & Bilan Économique
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    add_header(s11, "Action Opérationnelle : Campagne Massive SMS & Rentabilité", "IMPACT BUSINESS")
    add_footer(s11, 11, 12)

    # Photos Action (Gauche)
    if os.path.exists(img_dash_table):
        s11.shapes.add_picture(img_dash_table, Inches(0.8), Inches(1.6), width=Inches(6.6), height=Inches(2.45))

    if os.path.exists(img_dash_campaign):
        s11.shapes.add_picture(img_dash_campaign, Inches(0.8), Inches(4.2), width=Inches(6.6), height=Inches(2.6))

    # Description du Projet (Droite)
    box11 = s11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.6), Inches(1.6), Inches(4.9), Inches(5.2))
    box11.fill.solid()
    box11.fill.fore_color.rgb = c_card
    box11.line.color.rgb = c_green
    b11_tf = box11.text_frame
    b11_tf.word_wrap = True
    b11_tf.margin_left = b11_tf.margin_right = Inches(0.28)
    b11_tf.margin_top = Inches(0.2)

    bp0 = b11_tf.paragraphs[0]
    bp0.text = "💰 Bilan Économique & ROI du Projet :"
    bp0.font.size = Pt(14)
    bp0.font.bold = True
    bp0.font.color.rgb = c_green

    roi_items = [
        ("Ciblage Massif en 1 Clic :", "Les 6 001 clients ciblés reçoivent simultanément l'offre personnalisée par notification SMS sans manipulation manuelle."),
        ("3 600 Abonnés Sauvés :", "Taux de rétention projeté à 60% grâce à la pertinence des 4 offres adaptées."),
        ("Effondrement du Churn Résiduel :", "Le taux de départ chute de 17.65 % à 7.1 % (soit une baisse nette spectaculaire de -10.55 %)."),
        ("1 080 000 DT / an Préservés :", "Calculé sur un revenu moyen par abonné (ARPU) de 25 DT / mois préservé sur 12 mois.")
    ]

    for title, desc in roi_items:
        p = b11_tf.add_paragraph()
        p.text = title
        p.font.size = Pt(10.5)
        p.font.bold = True
        p.font.color.rgb = c_white
        p.space_before = Pt(6)

        p2 = b11_tf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(9.5)
        p2.font.color.rgb = c_text_sub
        p2.space_before = Pt(1)

    # =========================================================================
    # SLIDE 12 : Conclusion & Valeur Ajoutée du Projet
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    add_header(s12, "Conclusion : Bilan & Valeur Ajoutée de la Solution", "BILAN DU PROJET")
    add_footer(s12, 12, 12)

    # Carte Gauche : Valeur Technique Big Data
    c_left = s12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.6), Inches(5.7), Inches(5.2))
    c_left.fill.solid()
    c_left.fill.fore_color.rgb = c_card
    c_left.line.color.rgb = c_blue
    ltf = c_left.text_frame
    ltf.word_wrap = True
    ltf.margin_left = ltf.margin_right = Inches(0.3)
    ltf.margin_top = Inches(0.25)

    lp = ltf.paragraphs[0]
    lp.text = "✅ Valeur Technique Big Data :"
    lp.font.size = Pt(15)
    lp.font.bold = True
    lp.font.color.rgb = c_blue

    tech_points = (
        "• Vélocité Inégalée : Pipeline Parquet exécuté en 1.44 seconde contre plus de 2 minutes en CSV (gain 88x).\n\n"
        "• Écriture Disque Foudroyante : 0.019 seconde contre 124.50 secondes (gain 6 552x).\n\n"
        "• Compression de Données : Gain de 65% à 72.5% d'espace disque avec l'encodage colonnaire Snappy.\n\n"
        "• Scalabilité Horizontale : Architecture Data Lake partitionné PySpark prête pour des dizaines de millions d'abonnés.\n\n"
        "• Haute Précision ML : Modèle XGBoost à 88.69% de F1-Score et 92.37% de Rappel sans surapprentissage."
    )
    lp2 = ltf.add_paragraph()
    lp2.text = tech_points
    lp2.font.size = Pt(10.5)
    lp2.font.color.rgb = c_text_sub
    lp2.space_before = Pt(10)

    # Carte Droite : Valeur Métier & Perspectives
    c_right = s12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.6), Inches(5.7), Inches(5.2))
    c_right.fill.solid()
    c_right.fill.fore_color.rgb = c_card
    c_right.line.color.rgb = c_coral
    rtf = c_right.text_frame
    rtf.word_wrap = True
    rtf.margin_left = rtf.margin_right = Inches(0.3)
    rtf.margin_top = Inches(0.25)

    rp = rtf.paragraphs[0]
    rp.text = "🎯 Valeur Métier & Perspectives :"
    rp.font.size = Pt(15)
    rp.font.bold = True
    rp.font.color.rgb = c_coral

    biz_points = (
        "• Rétention Proactive : Sauver les clients AVANT leur départ effectif vers un opérateur concurrent (< 48h).\n\n"
        "• Rentabilité Démontrée : Préservation estimée de plus d'un million de dinars (1 080 000 DT / an).\n\n"
        "• Automatisation Totale : De l'ingestion brute jusqu'au déclenchement SMS groupé en 1 clic.\n\n"
        "• Perspectives d'Évolution :\n"
        "   - Streaming temps réel avec Apache Kafka.\n"
        "   - Orchestration automatique des flux quotidiens avec Apache Airflow.\n"
        "   - Modèles de Deep Learning pour l'analyse des réclamations textuelles."
    )
    rp2 = rtf.add_paragraph()
    rp2.text = biz_points
    rp2.font.size = Pt(10.5)
    rp2.font.color.rgb = c_text_sub
    rp2.space_before = Pt(10)

    # Sauvegarde
    prs.save(output_path)
    print(f"Presentation generated successfully at: {output_path}")

if __name__ == "__main__":
    main_file = r"c:\Big_data_project\Presentation_Big_Data_Telecom_Churn.pptx"
    v2_file   = r"c:\Big_data_project\Presentation_Big_Data_Telecom_Churn_v2.pptx"
    v3_file   = r"c:\Big_data_project\Presentation_Big_Data_Telecom_Churn_v3.pptx"

    try:
        build_presentation(main_file)
        print(f"Succès de génération : {main_file}")
        shutil.copyfile(main_file, v2_file)
        shutil.copyfile(main_file, v3_file)
        print("Copies synchronisées vers v2 et v3.")
    except PermissionError:
        print("Erreur d'accès : le fichier est ouvert dans PowerPoint. Enregistrement vers v2 direct...")
        try:
            build_presentation(v2_file)
            print(f"Généré sous {v2_file}")
        except Exception as e:
            print(f"Erreur v2: {e}")
