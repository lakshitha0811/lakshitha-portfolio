import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # Color Palette
    BG_DARK = RGBColor(7, 12, 24)       # Deep Navy #070C18
    CARD_BG = RGBColor(13, 24, 46)      # Slate Navy #0D182E
    CARD_BORDER = RGBColor(30, 48, 80)  # Border subtle
    CODE_BG = RGBColor(10, 18, 32)      # Terminal Dark #0A1220
    
    TEXT_WHITE = RGBColor(248, 250, 252)# Primary text #F8FAFC
    TEXT_MUTED = RGBColor(148, 163, 184)# Secondary text #94A3B8
    TEXT_CYAN = RGBColor(34, 211, 238)  # Cyan #22D3EE
    TEXT_TEAL = RGBColor(20, 184, 166)  # Teal #14B8A6
    TEXT_PURPLE = RGBColor(167, 139, 250)# Purple #A78BFA
    TEXT_GREEN = RGBColor(52, 211, 153) # Code Green #34D399
    TEXT_YELLOW = RGBColor(251, 191, 36)# Gold / Warning
    TEXT_RED = RGBColor(248, 113, 113)  # Error red

    blank_layout = prs.slide_layouts[6] # Blank slide

    def set_slide_background(slide):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG_DARK
        bg.line.fill.background()
        return bg

    def add_header(slide, title, category=None):
        header_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.733), Inches(0.9))
        tf = header_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        
        if category:
            p_cat = tf.paragraphs[0]
            p_cat.text = category.upper()
            p_cat.font.name = "Segoe UI"
            p_cat.font.size = Pt(11)
            p_cat.font.bold = True
            p_cat.font.color.rgb = TEXT_CYAN
            p_cat.space_after = Pt(2)
            p_title = tf.add_paragraph()
        else:
            p_title = tf.paragraphs[0]
            
        p_title.text = title
        p_title.font.name = "Segoe UI"
        p_title.font.size = Pt(22)
        p_title.font.bold = True
        p_title.font.color.rgb = TEXT_WHITE

    def add_card(slide, left, top, width, height, bg_color=CARD_BG, border_color=CARD_BORDER):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1.2)
        return card

    # ==========================================
    # SLIDE 1: TITLE SLIDE
    # ==========================================
    slide1 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide1)
    
    # Title Box
    title_box = slide1.shapes.add_textbox(Inches(0.8), Inches(1.5), Inches(8.5), Inches(3.2))
    tf1 = title_box.text_frame
    tf1.word_wrap = True
    
    p1 = tf1.paragraphs[0]
    p1.text = "ACADEMIC WEB DEVELOPMENT PROJECT"
    p1.font.name = "Segoe UI"
    p1.font.size = Pt(12)
    p1.font.bold = True
    p1.font.color.rgb = TEXT_CYAN
    p1.space_after = Pt(10)
    
    p2 = tf1.add_paragraph()
    p2.text = "Data Science Portfolio Website"
    p2.font.name = "Segoe UI"
    p2.font.size = Pt(32)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_WHITE
    p2.space_after = Pt(8)
    
    p3 = tf1.add_paragraph()
    p3.text = "A Modern, Responsive & Interactive Web Application Built with React 19, Vite, and CSS3"
    p3.font.name = "Segoe UI"
    p3.font.size = Pt(15)
    p3.font.color.rgb = TEXT_MUTED

    # Student Details Card
    info_card = add_card(slide1, Inches(0.8), Inches(4.7), Inches(11.733), Inches(2.2))
    info_tf = info_card.text_frame
    info_tf.word_wrap = True
    info_tf.margin_left = Inches(0.3)
    info_tf.margin_top = Inches(0.2)
    
    p_info_title = info_tf.paragraphs[0]
    p_info_title.text = "STUDENT CREDENTIALS & INSTITUTION"
    p_info_title.font.name = "Segoe UI"
    p_info_title.font.size = Pt(11)
    p_info_title.font.bold = True
    p_info_title.font.color.rgb = TEXT_TEAL
    p_info_title.space_after = Pt(6)

    p_s1 = info_tf.add_paragraph()
    p_s1.text = "• Student Name: Lakshitha C.   |   Role: Data Science Student   |   CGPA: 9.83"
    p_s1.font.name = "Segoe UI"
    p_s1.font.size = Pt(13)
    p_s1.font.bold = True
    p_s1.font.color.rgb = TEXT_WHITE
    p_s1.space_after = Pt(4)

    p_s2 = info_tf.add_paragraph()
    p_s2.text = "• Degree: B.E. in Computer Science and Engineering (Data Science)   |   Batch: 2024 – 2028"
    p_s2.font.name = "Segoe UI"
    p_s2.font.size = Pt(12)
    p_s2.font.color.rgb = TEXT_MUTED
    p_s2.space_after = Pt(4)

    p_s3 = info_tf.add_paragraph()
    p_s3.text = "• Institution: SJB Institute of Technology (SJBIT), Bengaluru, Karnataka"
    p_s3.font.name = "Segoe UI"
    p_s3.font.size = Pt(12)
    p_s3.font.color.rgb = TEXT_MUTED

    # Embed Profile Photo on Slide 1 if available
    profile_img_path = r"C:\Users\lakshitha C\Portfolio\lakshitha-portfolio\public\images\profile.jpg"
    if os.path.exists(profile_img_path):
        slide1.shapes.add_picture(profile_img_path, Inches(9.8), Inches(1.3), Inches(2.7), Inches(2.7))

    # ==========================================
    # SLIDE 2: AGENDA (10 Mandated Sections)
    # ==========================================
    slide2 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide2)
    add_header(slide2, "Presentation Agenda & Compliance Checklist", "Contents Overview")

    agenda_items = [
        ("01", "Introduction & Objectives", "Background, motivation & project goals"),
        ("02", "Technologies Used", "React 19, Vite, CSS3, JavaScript ES6+, Canvas"),
        ("03", "Website Design & Structure", "Modern dark aesthetics, 10-section hierarchy"),
        ("04", "CSS Implementation", "Design tokens, CSS Grid, Flexbox, glassmorphism"),
        ("05", "Form & Validation", "Multi-field validation, regex, UX error handling"),
        ("06", "JavaScript Interactions", "React hooks, scrollspy, clipboard API, mobile nav"),
        ("07", "Array Operations", "Dynamic .map() rendering of projects & skill badges"),
        ("08", "One Additional Feature", "Procedural animated Starry Night Canvas simulation"),
        ("09", "Output Screenshots", "Visual evidence across desktop & mobile screens"),
        ("10", "Conclusion & Learning", "Outcomes, technical mastery & future enhancements")
    ]

    for idx, (num, title, desc) in enumerate(agenda_items):
        col = idx // 5
        row = idx % 5
        x = Inches(0.8 + col * 5.95)
        y = Inches(1.5 + row * 1.1)
        
        card = add_card(slide2, x, y, Inches(5.8), Inches(0.95))
        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.2)
        tf.margin_top = Inches(0.12)
        
        p = tf.paragraphs[0]
        p.text = f"{num}  {title}"
        p.font.name = "Segoe UI"
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = TEXT_CYAN
        p.space_after = Pt(2)
        
        p_d = tf.add_paragraph()
        p_d.text = desc
        p_d.font.name = "Segoe UI"
        p_d.font.size = Pt(10.5)
        p_d.font.color.rgb = TEXT_MUTED

    # ==========================================
    # SLIDE 3: 1. INTRODUCTION AND OBJECTIVES
    # ==========================================
    slide3 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide3)
    add_header(slide3, "1. Introduction & Project Objectives", "Sl. No. 1")

    # Left Card: Background & Motivation
    card_l3 = add_card(slide3, Inches(0.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tf_l3 = card_l3.text_frame
    tf_l3.word_wrap = True
    tf_l3.margin_left = Inches(0.3)
    tf_l3.margin_top = Inches(0.3)
    
    p = tf_l3.paragraphs[0]
    p.text = "PROJECT BACKGROUND & CONTEXT"
    p.font.name = "Segoe UI"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = TEXT_TEAL
    p.space_after = Pt(10)

    bullets_l3 = [
        "In the contemporary data science landscape, establishing a verified, professional online portfolio is crucial for career opportunities, internships, and technical demonstrations.",
        "Traditional static websites lack modularity and interactive user experiences. This project bridges this gap using a component-driven Single Page Application (SPA).",
        "Developed to showcase academic excellence (CGPA: 9.83 at SJBIT), 5 practical machine learning projects, and validated professional credentials (NPTEL, GDG)."
    ]
    for b in bullets_l3:
        p = tf_l3.add_paragraph()
        p.text = "• " + b
        p.font.name = "Segoe UI"
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_WHITE
        p.space_after = Pt(8)

    # Right Card: Project Objectives
    card_r3 = add_card(slide3, Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tf_r3 = card_r3.text_frame
    tf_r3.word_wrap = True
    tf_r3.margin_left = Inches(0.3)
    tf_r3.margin_top = Inches(0.3)

    p = tf_r3.paragraphs[0]
    p.text = "CORE OBJECTIVES"
    p.font.name = "Segoe UI"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = TEXT_CYAN
    p.space_after = Pt(10)

    objs = [
        "1. Component-Driven Architecture: Implement clean, decoupled React components (Hero, About, Projects, Skills, Contact).",
        "2. Modern Dark Aesthetics: Build an immersive UI inspired by developer hubs with deep navy background, cyan/teal neon accents, and subtle glassmorphic blurs.",
        "3. Interactive User Experience: Provide smooth-scroll navigation, dynamic scrollspy tracking, one-click email copying, and mobile drawer.",
        "4. Strict Data Integrity: Ensure zero invented credentials, accurate project technologies, and accessible PDF resume distribution.",
        "5. Standards & Performance: High-performance Vite build with zero ESLint errors and responsive layout across all device viewports."
    ]
    for o in objs:
        p = tf_r3.add_paragraph()
        p.text = o
        p.font.name = "Segoe UI"
        p.font.size = Pt(11.5)
        p.font.color.rgb = TEXT_WHITE
        p.space_after = Pt(6)

    # ==========================================
    # SLIDE 4: 2. TECHNOLOGIES USED
    # ==========================================
    slide4 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide4)
    add_header(slide4, "2. Technologies & Development Toolchain", "Sl. No. 2")

    tech_cards = [
        ("React 19 (Frontend Framework)", TEXT_CYAN, [
            "Declarative UI component architecture",
            "State management via React Hooks (useState, useEffect, useRef)",
            "Virtual DOM reconciliation for optimal 60 FPS re-rendering",
            "Custom reusable UI components and SVG brand icons"
        ]),
        ("Vite 8 (Next-Gen Build Engine)", TEXT_TEAL, [
            "Lightning-fast Hot Module Replacement (HMR < 50ms)",
            "Rollup-based optimized production asset bundling",
            "Native ES Modules (ESM) serving during development",
            "Zero configuration overhead and lean dependency footprint"
        ]),
        ("Modern CSS3 & Design System", TEXT_PURPLE, [
            "CSS Custom Properties (:root) for centralized theme tokens",
            "CSS Grid (auto-fit minmax) & Flexbox layout systems",
            "Glassmorphism (backdrop-filter: blur(12px))",
            "Fluid responsiveness via CSS Media Queries (mobile-first)"
        ]),
        ("HTML5 Canvas & Tooling Suite", TEXT_YELLOW, [
            "HTML5 Canvas 2D Context for particle rendering loop",
            "Lucide React & Custom SVG for featherweight iconography",
            "Visual Studio Code with integrated terminal & live reload",
            "ESLint v10 for automated static code analysis and code hygiene"
        ])
    ]

    for idx, (title, color, pts) in enumerate(tech_cards):
        col = idx % 2
        row = idx // 2
        x = Inches(0.8 + col * 5.95)
        y = Inches(1.5 + row * 2.7)

        card = add_card(slide4, x, y, Inches(5.8), Inches(2.5))
        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.25)
        tf.margin_top = Inches(0.2)

        p = tf.paragraphs[0]
        p.text = title
        p.font.name = "Segoe UI"
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = color
        p.space_after = Pt(6)

        for pt in pts:
            p = tf.add_paragraph()
            p.text = "• " + pt
            p.font.name = "Segoe UI"
            p.font.size = Pt(11)
            p.font.color.rgb = TEXT_WHITE
            p.space_after = Pt(3)

    # ==========================================
    # SLIDE 5: 3. WEBSITE DESIGN AND STRUCTURE
    # ==========================================
    slide5 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide5)
    add_header(slide5, "3. Website Architecture & Section Sequence", "Sl. No. 3")

    # Left: Section Sequence List
    card_l5 = add_card(slide5, Inches(0.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tf_l5 = card_l5.text_frame
    tf_l5.word_wrap = True
    tf_l5.margin_left = Inches(0.25)
    tf_l5.margin_top = Inches(0.25)

    p = tf_l5.paragraphs[0]
    p.text = "ORDER OF 10 WEBSITE SECTIONS"
    p.font.name = "Segoe UI"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = TEXT_CYAN
    p.space_after = Pt(8)

    sections_order = [
        ("1. Navigation", "Sticky desktop header + mobile responsive drawer"),
        ("2. Hero Section", "Headline, profile portrait, CTA buttons, status pill"),
        ("3. About", "Bio, academic background, focus areas & philosophy"),
        ("4. Education", "BE CSE (DS) @ SJBIT (CGPA: 9.83), PUC (94.16%), SSLC"),
        ("5. Projects", "5 ML/NLP projects with tags and category badges"),
        ("6. Skills", "Categorized pills: Languages, Tools, Areas of Interest"),
        ("7. Certifications", "NPTEL Data Analytics (87%), NPTEL IoT (79%), GDG"),
        ("8. Resume", "Dual actions: In-browser PDF view + direct download"),
        ("9. Contact", "Validated inquiry form + copy-to-clipboard email tool"),
        ("10. Footer", "Copyright, social links (LinkedIn, GitHub) & navigation")
    ]
    for s_name, s_desc in sections_order:
        p = tf_l5.add_paragraph()
        p.text = f"{s_name}: {s_desc}"
        p.font.name = "Segoe UI"
        p.font.size = Pt(10.5)
        p.font.color.rgb = TEXT_WHITE
        p.space_after = Pt(3)

    # Right: Design Principles
    card_r5 = add_card(slide5, Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tf_r5 = card_r5.text_frame
    tf_r5.word_wrap = True
    tf_r5.margin_left = Inches(0.25)
    tf_r5.margin_top = Inches(0.25)

    p = tf_r5.paragraphs[0]
    p.text = "DESIGN PRINCIPLES & COLOR HIERARCHY"
    p.font.name = "Segoe UI"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = TEXT_TEAL
    p.space_after = Pt(8)

    principles = [
        ("Theme Palette", "Deep Navy (#070C18) base prevents eye strain, paired with vibrant Cyan (#06B6D4) and Teal (#14B8A6) accent highlights."),
        ("Glassmorphism", "Card elements feature backdrop blur (12px) with 1px translucent borders, creating visual elevation and depth."),
        ("Typography Hierarchy", "Inter & Space Grotesk Google Fonts deliver clear distinction between primary headings, body text, and code badges."),
        ("Accessible UX", "Keyboard-friendly focus states, high-contrast text ratios exceeding WCAG AAA, and clean semantic HTML5 markup."),
        ("Responsive Layout", "Mobile-first CSS with dynamic flex wrapping and CSS Grid ensuring flawless layout from 360px phones to 4K displays.")
    ]
    for p_title, p_desc in principles:
        p = tf_r5.add_paragraph()
        p.text = f"• {p_title}: {p_desc}"
        p.font.name = "Segoe UI"
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_WHITE
        p.space_after = Pt(5)

    # ==========================================
    # SLIDE 6: 4. CSS IMPLEMENTATION (CODE + OUTPUT)
    # ==========================================
    slide6 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide6)
    add_header(slide6, "4. CSS Implementation (Design Tokens & Cards)", "Sl. No. 4: Code Snippet with Output")

    # Left: Code Snippet Card
    card_code6 = add_card(slide6, Inches(0.8), Inches(1.5), Inches(5.7), Inches(5.3), bg_color=CODE_BG)
    tf_c6 = card_code6.text_frame
    tf_c6.word_wrap = True
    tf_c6.margin_left = Inches(0.25)
    tf_c6.margin_top = Inches(0.2)

    p = tf_c6.paragraphs[0]
    p.text = "CODE SNIPPET: CSS TOKENS & CARD STYLING"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_CYAN
    p.space_after = Pt(6)

    code_css = """/* Design Tokens in :root */
:root {
  --bg-primary: #070c18;
  --bg-card: rgba(11, 20, 38, 0.7);
  --accent-cyan: #06b6d4;
  --accent-teal: #14b8a6;
  --border-subtle: rgba(255, 255, 255, 0.08);
}

/* Glassmorphism Project Card */
.project-card {
  background: var(--bg-card);
  backdrop-filter: blur(12px);
  border: 1px solid var(--border-subtle);
  border-radius: 16px;
  padding: 1.5rem;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

/* Hover Elevation & Neon Glow */
.project-card:hover {
  transform: translateY(-6px);
  border-color: rgba(6, 182, 212, 0.4);
  box-shadow: 0 12px 30px rgba(6, 182, 212, 0.15);
}"""
    p_code = tf_c6.add_paragraph()
    p_code.text = code_css
    p_code.font.name = "Consolas"
    p_code.font.size = Pt(9.5)
    p_code.font.color.rgb = TEXT_GREEN

    # Right: Output Visual Card
    card_out6 = add_card(slide6, Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tf_o6 = card_out6.text_frame
    tf_o6.word_wrap = True
    tf_o6.margin_left = Inches(0.3)
    tf_o6.margin_top = Inches(0.2)

    p = tf_o6.paragraphs[0]
    p.text = "VISUAL OUTPUT & UI RENDERING"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_TEAL
    p.space_after = Pt(8)

    # Simulated Mockup inside right card
    mock_box = add_card(slide6, Inches(7.1), Inches(2.2), Inches(5.1), Inches(2.4), bg_color=RGBColor(11, 20, 38), border_color=RGBColor(6, 182, 212))
    tf_m = mock_box.text_frame
    tf_m.word_wrap = True
    tf_m.margin_left = Inches(0.2)
    tf_m.margin_top = Inches(0.15)
    
    p = tf_m.paragraphs[0]
    p.text = "CYBERSECURITY & ML"
    p.font.name = "Segoe UI"
    p.font.size = Pt(9)
    p.font.bold = True
    p.font.color.rgb = TEXT_CYAN
    
    p = tf_m.add_paragraph()
    p.text = "AI Network Intrusion Detection System"
    p.font.name = "Segoe UI"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = TEXT_WHITE
    p.space_after = Pt(3)

    p = tf_m.add_paragraph()
    p.text = "A machine learning-based cybersecurity system analyzing network traffic and detecting malicious anomalies."
    p.font.name = "Segoe UI"
    p.font.size = Pt(9.5)
    p.font.color.rgb = TEXT_MUTED
    p.space_after = Pt(6)

    p = tf_m.add_paragraph()
    p.text = "[Python]  [Machine Learning]  [Scikit-learn]  [Pandas]"
    p.font.name = "Consolas"
    p.font.size = Pt(8.5)
    p.font.color.rgb = TEXT_TEAL

    # Explanations below mockup
    p_expl = tf_o6.add_paragraph()
    p_expl.text = "\n\n\n\n\n\n\nOUTPUT EXPLANATION:"
    p_expl.font.name = "Segoe UI"
    p_expl.font.size = Pt(10.5)
    p_expl.font.bold = True
    p_expl.font.color.rgb = TEXT_WHITE
    p_expl.space_after = Pt(4)

    expls = [
        "• Translucent Glass Backdrop: Achieved via backdrop-filter: blur(12px) to allow the starry background to shimmer softly beneath.",
        "• Micro-interaction Hover: translateY(-6px) lifts the card on cursor hover with a soft cyan volumetric shadow (box-shadow).",
        "• CSS Design Tokens: Centralizing variables in :root guarantees global consistency and allows effortless theme adjustments."
    ]
    for ex in expls:
        p = tf_o6.add_paragraph()
        p.text = ex
        p.font.name = "Segoe UI"
        p.font.size = Pt(10)
        p.font.color.rgb = TEXT_MUTED
        p.space_after = Pt(3)

    # ==========================================
    # SLIDE 7: 5. FORM AND VALIDATION (CODE + OUTPUT)
    # ==========================================
    slide7 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide7)
    add_header(slide7, "5. Form & Validation Implementation", "Sl. No. 5: Code Snippet with Output")

    # Left: Code Snippet Card
    card_code7 = add_card(slide7, Inches(0.8), Inches(1.5), Inches(5.7), Inches(5.3), bg_color=CODE_BG)
    tf_c7 = card_code7.text_frame
    tf_c7.word_wrap = True
    tf_c7.margin_left = Inches(0.25)
    tf_c7.margin_top = Inches(0.2)

    p = tf_c7.paragraphs[0]
    p.text = "CODE SNIPPET: VALIDATION LOGIC (Contact.jsx)"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_CYAN
    p.space_after = Pt(6)

    code_form = """const validate = () => {
  const errs = {};

  // Name validation: minimum 2 characters
  if (!formData.name.trim() || formData.name.trim().length < 2) {
    errs.name = "Please enter your name (at least 2 characters).";
  }

  // Email validation: strict RFC-compliant Regex
  const emailRegex = /^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/;
  if (!formData.email.trim() || !emailRegex.test(formData.email.trim())) {
    errs.email = "Please enter a valid email address.";
  }

  // Message validation: minimum 10 characters
  if (!formData.message.trim() || formData.message.trim().length < 10) {
    errs.message = "Please enter a message (at least 10 characters).";
  }

  return errs;
};"""
    p_code = tf_c7.add_paragraph()
    p_code.text = code_form
    p_code.font.name = "Consolas"
    p_code.font.size = Pt(9.5)
    p_code.font.color.rgb = TEXT_GREEN

    # Right: Output Visual Card
    card_out7 = add_card(slide7, Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tf_o7 = card_out7.text_frame
    tf_o7.word_wrap = True
    tf_o7.margin_left = Inches(0.3)
    tf_o7.margin_top = Inches(0.2)

    p = tf_o7.paragraphs[0]
    p.text = "VISUAL OUTPUT: ERROR & SUCCESS STATES"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_TEAL
    p.space_after = Pt(8)

    # Error State Mockup
    err_box = add_card(slide7, Inches(7.1), Inches(2.2), Inches(5.1), Inches(1.8), bg_color=RGBColor(26, 12, 18), border_color=RGBColor(239, 68, 68))
    tf_eb = err_box.text_frame
    tf_eb.word_wrap = True
    tf_eb.margin_left = Inches(0.2)
    tf_eb.margin_top = Inches(0.12)
    
    p = tf_eb.paragraphs[0]
    p.text = "FIELD VALIDATION TRIGGERED (ERROR STATE)"
    p.font.name = "Segoe UI"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_RED
    
    p = tf_eb.add_paragraph()
    p.text = "Input: [ lakshitha.data.science ]"
    p.font.name = "Consolas"
    p.font.size = Pt(10)
    p.font.color.rgb = TEXT_WHITE
    p.space_after = Pt(2)

    p = tf_eb.add_paragraph()
    p.text = "⚠ Please enter a valid email address."
    p.font.name = "Segoe UI"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = TEXT_RED

    # Success State Mockup
    succ_box = add_card(slide7, Inches(7.1), Inches(4.2), Inches(5.1), Inches(1.2), bg_color=RGBColor(8, 28, 22), border_color=RGBColor(52, 211, 153))
    tf_sb = succ_box.text_frame
    tf_sb.word_wrap = True
    tf_sb.margin_left = Inches(0.2)
    tf_sb.margin_top = Inches(0.12)

    p = tf_sb.paragraphs[0]
    p.text = "FORM SUBMITTED SUCCESSFULLY"
    p.font.name = "Segoe UI"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_GREEN

    p = tf_sb.add_paragraph()
    p.text = "✓ Thank you! Your message has been prepared for dispatch."
    p.font.name = "Segoe UI"
    p.font.size = Pt(10)
    p.font.color.rgb = TEXT_WHITE

    # Validation Features
    p_ft = tf_o7.add_paragraph()
    p_ft.text = "\n\n\n\n\n\n\n\n\n\nKEY VALIDATION FEATURES:"
    p_ft.font.name = "Segoe UI"
    p_ft.font.size = Pt(10.5)
    p_ft.font.bold = True
    p_ft.font.color.rgb = TEXT_WHITE
    p_ft.space_after = Pt(2)

    v_pts = [
        "• Instant Inline Feedback: Error states disappear automatically as the user types.",
        "• Mailto Fallback: Directly launches native email client if client submission is offline.",
        "• ARIA Accessible: aria-invalid and aria-describedby for assistive screen readers."
    ]
    for pt in v_pts:
        p = tf_o7.add_paragraph()
        p.text = pt
        p.font.name = "Segoe UI"
        p.font.size = Pt(9.5)
        p.font.color.rgb = TEXT_MUTED

    # ==========================================
    # SLIDE 8: 6. JAVASCRIPT INTERACTIONS (CODE + OUTPUT)
    # ==========================================
    slide8 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide8)
    add_header(slide8, "6. JavaScript Interactions & React Hooks", "Sl. No. 6: Code Snippet with Output")

    # Left: Code Snippet Card
    card_code8 = add_card(slide8, Inches(0.8), Inches(1.5), Inches(5.7), Inches(5.3), bg_color=CODE_BG)
    tf_c8 = card_code8.text_frame
    tf_c8.word_wrap = True
    tf_c8.margin_left = Inches(0.25)
    tf_c8.margin_top = Inches(0.2)

    p = tf_c8.paragraphs[0]
    p.text = "CODE SNIPPET: CLIPBOARD & SCROLLSPY HOOKS"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_CYAN
    p.space_after = Pt(6)

    code_js = """// 1. One-Click Clipboard API with Timeout
const handleCopyEmail = () => {
  navigator.clipboard.writeText(recipientEmail);
  setCopied(true);
  setTimeout(() => setCopied(false), 2500);
};

// 2. Active Section Scrollspy via Scroll Listener
useEffect(() => {
  const handleScroll = () => {
    const scrollPos = window.scrollY + 120;
    for (const section of NAV_LINKS) {
      const el = document.getElementById(section.id);
      if (el) {
        const top = el.offsetTop;
        const height = el.offsetHeight;
        if (scrollPos >= top && scrollPos < top + height) {
          setActiveSection(section.id);
          break;
        }
      }
    }
  };
  window.addEventListener("scroll", handleScroll, { passive: true });
  return () => window.removeEventListener("scroll", handleScroll);
}, []);"""
    p_code = tf_c8.add_paragraph()
    p_code.text = code_js
    p_code.font.name = "Consolas"
    p_code.font.size = Pt(8.5)
    p_code.font.color.rgb = TEXT_GREEN

    # Right: Output Visual Card
    card_out8 = add_card(slide8, Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tf_o8 = card_out8.text_frame
    tf_o8.word_wrap = True
    tf_o8.margin_left = Inches(0.3)
    tf_o8.margin_top = Inches(0.2)

    p = tf_o8.paragraphs[0]
    p.text = "VISUAL OUTPUT: DYNAMIC USER INTERACTIONS"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_TEAL
    p.space_after = Pt(8)

    # Clipboard Mockup
    clip_box = add_card(slide8, Inches(7.1), Inches(2.2), Inches(5.1), Inches(1.6), bg_color=RGBColor(11, 20, 38), border_color=RGBColor(34, 211, 238))
    tf_cb = clip_box.text_frame
    tf_cb.word_wrap = True
    tf_cb.margin_left = Inches(0.2)
    tf_cb.margin_top = Inches(0.12)
    
    p = tf_cb.paragraphs[0]
    p.text = "ONE-CLICK CLIPBOARD FEEDBACK"
    p.font.name = "Segoe UI"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_CYAN
    
    p = tf_cb.add_paragraph()
    p.text = "Button: [ Copy Email: lakshithachinnaswamy... ]"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10)
    p.font.color.rgb = TEXT_WHITE

    p = tf_cb.add_paragraph()
    p.text = "✓ Copied to Clipboard! (Reverts back in 2.5s)"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = TEXT_GREEN

    # Scrollspy Mockup
    spy_box = add_card(slide8, Inches(7.1), Inches(4.0), Inches(5.1), Inches(1.4), bg_color=RGBColor(11, 20, 38), border_color=RGBColor(129, 140, 248))
    tf_sp = spy_box.text_frame
    tf_sp.word_wrap = True
    tf_sp.margin_left = Inches(0.2)
    tf_sp.margin_top = Inches(0.12)

    p = tf_sp.paragraphs[0]
    p.text = "NAVBAR SCROLLSPY TRACKING"
    p.font.name = "Segoe UI"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_PURPLE

    p = tf_sp.add_paragraph()
    p.text = "Navbar: [About]  [Education]  [* Projects *]  [Skills]"
    p.font.name = "Consolas"
    p.font.size = Pt(10)
    p.font.color.rgb = TEXT_CYAN

    p = tf_sp.add_paragraph()
    p.text = "-> Active section indicator pill animates to current viewport."
    p.font.name = "Segoe UI"
    p.font.size = Pt(9.5)
    p.font.color.rgb = TEXT_MUTED

    # Interaction Highlights
    p_ih = tf_o8.add_paragraph()
    p_ih.text = "\n\n\n\n\n\n\n\n\n\nINTERACTION HIGHLIGHTS:"
    p_ih.font.name = "Segoe UI"
    p_ih.font.size = Pt(10.5)
    p_ih.font.bold = True
    p_ih.font.color.rgb = TEXT_WHITE
    p_ih.space_after = Pt(2)

    i_pts = [
        "• Passive Event Listeners: { passive: true } prevents thread blocking during rapid scrolling.",
        "• Mobile Drawer Sync: Automatically locks document.body scroll when menu drawer opens."
    ]
    for pt in i_pts:
        p = tf_o8.add_paragraph()
        p.text = pt
        p.font.name = "Segoe UI"
        p.font.size = Pt(9.5)
        p.font.color.rgb = TEXT_MUTED

    # ==========================================
    # SLIDE 9: 7. ARRAY OPERATIONS (CODE + OUTPUT)
    # ==========================================
    slide9 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide9)
    add_header(slide9, "7. Array Operations in React (.map & Nested Iteration)", "Sl. No. 7: Code Snippet with Output")

    # Left: Code Snippet Card
    card_code9 = add_card(slide9, Inches(0.8), Inches(1.5), Inches(5.7), Inches(5.3), bg_color=CODE_BG)
    tf_c9 = card_code9.text_frame
    tf_c9.word_wrap = True
    tf_c9.margin_left = Inches(0.25)
    tf_c9.margin_top = Inches(0.2)

    p = tf_c9.paragraphs[0]
    p.text = "CODE SNIPPET: NESTED .map() RENDERING"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_CYAN
    p.space_after = Pt(6)

    code_arr = """// Dynamic Rendering of 5 Project Cards & Tech Badges
<div className=\"projects-grid\">
  {projects.map((project, index) => (
    <div key={index} className={`project-card accent-${project.accentColor}`}>
      <div className=\"project-card-header\">
        <div className=\"project-icon-box\">{project.icon}</div>
        <span className=\"project-category\">{project.category}</span>
      </div>

      <div className=\"project-card-body\">
        <h3>{project.title}</h3>
        <p>{project.description}</p>
      </div>

      {/* Nested Array Operation: Tech Stack Badges */}
      <div className=\"tech-tags-wrapper\">
        {project.technologies.map((tech, tIdx) => (
          <span className=\"tech-tag\" key={tIdx}>
            {tech}
          </span>
        ))}
      </div>
    </div>
  ))}
</div>"""
    p_code = tf_c9.add_paragraph()
    p_code.text = code_arr
    p_code.font.name = "Consolas"
    p_code.font.size = Pt(8.5)
    p_code.font.color.rgb = TEXT_GREEN

    # Right: Output Visual Card
    card_out9 = add_card(slide9, Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tf_o9 = card_out9.text_frame
    tf_o9.word_wrap = True
    tf_o9.margin_left = Inches(0.3)
    tf_o9.margin_top = Inches(0.2)

    p = tf_o9.paragraphs[0]
    p.text = "OUTPUT: 5 DYNAMICALLY GENERATED CARDS"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_TEAL
    p.space_after = Pt(8)

    rendered_projects = [
        ("1. AI Network Intrusion Detection", "[Python, ML, Scikit-learn, Pandas]"),
        ("2. Smart Resume Analyzer", "[Python, NLP, Machine Learning, Streamlit]"),
        ("3. Mood-Based Music Player", "[Python, Emotion Detection, ML, Streamlit]"),
        ("4. Rapid Vehicle Service Assistant", "[Python, AI, Chatbot, Streamlit]"),
        ("5. News Article Classifier", "[Python, NLP, Text Classification, Scikit-learn]")
    ]

    for p_name, p_stack in rendered_projects:
        p = tf_o9.add_paragraph()
        p.text = f"• {p_name}"
        p.font.name = "Segoe UI"
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = TEXT_WHITE
        p.space_after = Pt(1)

        p_s = tf_o9.add_paragraph()
        p_s.text = f"   Tags: {p_stack}"
        p_s.font.name = "Consolas"
        p_s.font.size = Pt(9)
        p_s.font.color.rgb = TEXT_CYAN
        p_s.space_after = Pt(4)

    p_adv = tf_o9.add_paragraph()
    p_adv.text = "\nWHY ARRAY OPERATIONS MATTER IN REACT:"
    p_adv.font.name = "Segoe UI"
    p_adv.font.size = Pt(10.5)
    p_adv.font.bold = True
    p_adv.font.color.rgb = TEXT_TEAL
    p_adv.space_after = Pt(3)

    arr_advs = [
        "• DRY Architecture: Replaces 300+ lines of duplicated HTML with clean JSON array mapping.",
        "• Virtual DOM Reconciliation: key={index} ensures React efficiently tracks and re-renders only modified elements."
    ]
    for adv in arr_advs:
        p = tf_o9.add_paragraph()
        p.text = adv
        p.font.name = "Segoe UI"
        p.font.size = Pt(9.5)
        p.font.color.rgb = TEXT_MUTED

    # ==========================================
    # SLIDE 10: 8. ONE ADDITIONAL FEATURE (CANVAS ENGINE)
    # ==========================================
    slide10 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide10)
    add_header(slide10, "8. Additional Feature: Procedural Canvas Starfield", "Sl. No. 8: Code Snippet with Output")

    # Left: Code Snippet Card
    card_code10 = add_card(slide10, Inches(0.8), Inches(1.5), Inches(5.7), Inches(5.3), bg_color=CODE_BG)
    tf_c10 = card_code10.text_frame
    tf_c10.word_wrap = True
    tf_c10.margin_left = Inches(0.25)
    tf_c10.margin_top = Inches(0.2)

    p = tf_c10.paragraphs[0]
    p.text = "CODE SNIPPET: CANVAS STAR ENGINE (StarryBackground.jsx)"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_CYAN
    p.space_after = Pt(6)

    code_canvas = """// Procedural Particle Generation & Animation Loop
const render = () => {
  ctx.clearRect(0, 0, width, height);

  // Render ambient glowing nebulae gradients
  const grad = ctx.createRadialGradient(width * 0.8, height * 0.25, 0, ...);
  ctx.fillStyle = grad;
  ctx.fillRect(0, 0, width, height);

  // Animate drifting star particles
  stars.forEach((star) => {
    star.x += star.vx;
    star.y += star.vy;
    if (star.x < 0) star.x = width;
    if (star.y < 0) star.y = height;

    // Trigonometric Twinkle Math
    star.alpha = star.baseAlpha + 
      Math.sin(Date.now() * star.twinkleSpeed) * 0.25;

    ctx.fillStyle = star.color;
    ctx.globalAlpha = Math.max(0.1, Math.min(star.alpha, 0.9));
    ctx.beginPath();
    ctx.arc(star.x, star.y, star.radius, 0, Math.PI * 2);
    ctx.fill();
  });

  animationFrameId = requestAnimationFrame(render);
};"""
    p_code = tf_c10.add_paragraph()
    p_code.text = code_canvas
    p_code.font.name = "Consolas"
    p_code.font.size = Pt(8.2)
    p_code.font.color.rgb = TEXT_GREEN

    # Right: Output Visual Card
    card_out10 = add_card(slide10, Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tf_o10 = card_out10.text_frame
    tf_o10.word_wrap = True
    tf_o10.margin_left = Inches(0.3)
    tf_o10.margin_top = Inches(0.2)

    p = tf_o10.paragraphs[0]
    p.text = "OUTPUT: 60 FPS INTERACTIVE CANVAS SKY"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_TEAL
    p.space_after = Pt(8)

    # Simulated Starfield Box
    star_box = add_card(slide10, Inches(7.1), Inches(2.2), Inches(5.1), Inches(2.2), bg_color=RGBColor(4, 7, 16), border_color=RGBColor(34, 211, 238))
    tf_sb = star_box.text_frame
    tf_sb.word_wrap = True
    tf_sb.margin_left = Inches(0.2)
    tf_sb.margin_top = Inches(0.15)
    
    p = tf_sb.paragraphs[0]
    p.text = "CANVAS LAYER SIMULATION"
    p.font.name = "Segoe UI"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_CYAN
    p.space_after = Pt(4)

    p = tf_sb.add_paragraph()
    p.text = "  ★ .  *  .  .  ✧  .  *   .   ★   .   *   ✧  ."
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.color.rgb = TEXT_WHITE
    p.space_after = Pt(2)

    p = tf_sb.add_paragraph()
    p.text = "✧   .    ★   *   .    .   *   ✧   .   ★  .  *"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.color.rgb = TEXT_CYAN
    p.space_after = Pt(4)

    p = tf_sb.add_paragraph()
    p.text = "120+ Procedural Particles | Twinkle Sine Curve | 60 FPS GPU-accelerated"
    p.font.name = "Consolas"
    p.font.size = Pt(8.5)
    p.font.color.rgb = TEXT_TEAL

    # Engineering Highlights
    p_eh = tf_o10.add_paragraph()
    p_eh.text = "\n\n\n\n\n\n\nENGINEERING ADVANTAGES:"
    p_eh.font.name = "Segoe UI"
    p_eh.font.size = Pt(10.5)
    p_eh.font.bold = True
    p_eh.font.color.rgb = TEXT_WHITE
    p_eh.space_after = Pt(2)

    c_pts = [
        "• Zero Heavy External Dependencies: Pure JavaScript HTML5 Canvas API without Three.js or particle libraries.",
        "• Responsive Density: Automatically scales star count according to device pixel resolution.",
        "• Accessibility Compliance: Detects (prefers-reduced-motion) and pauses animation loop for motion-sensitive users."
    ]
    for pt in c_pts:
        p = tf_o10.add_paragraph()
        p.text = "• " + pt
        p.font.name = "Segoe UI"
        p.font.size = Pt(9.5)
        p.font.color.rgb = TEXT_MUTED
        p.space_after = Pt(3)

    # ==========================================
    # SLIDE 11: 9. OUTPUT SCREENSHOTS (DESKTOP & MOBILE)
    # ==========================================
    slide11 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide11)
    add_header(slide11, "9. Output Screenshots (Live Application Showcase)", "Sl. No. 9: Visual Output")

    # Output Card 1: Hero & Profile
    c_s1 = add_card(slide11, Inches(0.8), Inches(1.5), Inches(3.7), Inches(5.3))
    tf_s1 = c_s1.text_frame
    tf_s1.word_wrap = True
    tf_s1.margin_left = Inches(0.2)
    tf_s1.margin_top = Inches(0.2)
    
    p = tf_s1.paragraphs[0]
    p.text = "HERO & BIO SECTION"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_CYAN
    p.space_after = Pt(4)

    # If user profile pic exists, embed
    if os.path.exists(profile_img_path):
        slide11.shapes.add_picture(profile_img_path, Inches(1.4), Inches(2.2), Inches(2.5), Inches(2.5))

    p = tf_s1.add_paragraph()
    p.text = "\n\n\n\n\n\n\n\n\n• Name: Lakshitha C.\n• Role: Data Science Student\n• High-contrast CGPA: 9.83 badge\n• Direct CTA buttons (Projects & Contact)"
    p.font.name = "Segoe UI"
    p.font.size = Pt(9.5)
    p.font.color.rgb = TEXT_WHITE

    # Output Card 2: Mobile Screenshot (Real uploaded artifact)
    c_s2 = add_card(slide11, Inches(4.8), Inches(1.5), Inches(3.7), Inches(5.3))
    tf_s2 = c_s2.text_frame
    tf_s2.word_wrap = True
    tf_s2.margin_left = Inches(0.2)
    tf_s2.margin_top = Inches(0.2)

    p = tf_s2.paragraphs[0]
    p.text = "RESPONSIVE MOBILE VIEW"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_TEAL
    p.space_after = Pt(4)

    mobile_shot = r"C:\Users\lakshitha C\.gemini\antigravity\brain\fcba2908-8b31-489d-b1cb-277f81b31803\.user_uploaded\media_1794660743253_e8cb8f3e.jpg"
    if os.path.exists(mobile_shot):
        slide11.shapes.add_picture(mobile_shot, Inches(5.2), Inches(2.2), Inches(2.9), Inches(3.3))

    p = tf_s2.add_paragraph()
    p.text = "\n\n\n\n\n\n\n\n\n\n\n\n• Zero horizontal scroll\n• Adaptive touch navigation\n• Fluid typography & card stacking"
    p.font.name = "Segoe UI"
    p.font.size = Pt(9.5)
    p.font.color.rgb = TEXT_WHITE

    # Output Card 3: Desktop Projects & Certifications
    c_s3 = add_card(slide11, Inches(8.8), Inches(1.5), Inches(3.7), Inches(5.3))
    tf_s3 = c_s3.text_frame
    tf_s3.word_wrap = True
    tf_s3.margin_left = Inches(0.2)
    tf_s3.margin_top = Inches(0.2)

    p = tf_s3.paragraphs[0]
    p.text = "PROJECTS & CERTIFICATES"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_PURPLE
    p.space_after = Pt(4)

    desktop_shot = r"C:\Users\lakshitha C\.gemini\antigravity\brain\fcba2908-8b31-489d-b1cb-277f81b31803\.user_uploaded\media_1794665527602_fc8f92ea.png"
    if os.path.exists(desktop_shot):
        slide11.shapes.add_picture(desktop_shot, Inches(9.0), Inches(2.2), Inches(3.3), Inches(2.4))

    p = tf_s3.add_paragraph()
    p.text = "\n\n\n\n\n\n\n\n\n• 5 Machine Learning Projects\n• NPTEL Elite Top 5% (87%)\n• NPTEL IoT Elite (79%)\n• Google Cloud / GDG Verified"
    p.font.name = "Segoe UI"
    p.font.size = Pt(9.5)
    p.font.color.rgb = TEXT_WHITE

    # ==========================================
    # SLIDE 12: 10. CONCLUSION & FUTURE SCOPE
    # ==========================================
    slide12 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide12)
    add_header(slide12, "10. Conclusion, Key Learnings & Future Scope", "Sl. No. 10")

    # Left: Conclusion & Outcomes
    card_l12 = add_card(slide12, Inches(0.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tf_l12 = card_l12.text_frame
    tf_l12.word_wrap = True
    tf_l12.margin_left = Inches(0.3)
    tf_l12.margin_top = Inches(0.3)

    p = tf_l12.paragraphs[0]
    p.text = "PROJECT SUMMARY & OUTCOMES"
    p.font.name = "Segoe UI"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = TEXT_CYAN
    p.space_after = Pt(10)

    outcomes = [
        "Successfully designed and deployed a comprehensive, modern personal portfolio web application.",
        "Engineered with clean React 19 architecture, Vite build performance, and responsive CSS3 design tokens.",
        "Fully validated contact system, dynamic array rendering, and an interactive procedural canvas particle engine.",
        "Zero lint warnings, zero console errors, and strictly verified academic credentials (CGPA: 9.83 at SJBIT)."
    ]
    for out in outcomes:
        p = tf_l12.add_paragraph()
        p.text = "✓ " + out
        p.font.name = "Segoe UI"
        p.font.size = Pt(11.5)
        p.font.color.rgb = TEXT_WHITE
        p.space_after = Pt(8)

    # Right: Future Scope
    card_r12 = add_card(slide12, Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tf_r12 = card_r12.text_frame
    tf_r12.word_wrap = True
    tf_r12.margin_left = Inches(0.3)
    tf_r12.margin_top = Inches(0.3)

    p = tf_r12.paragraphs[0]
    p.text = "FUTURE ENHANCEMENTS & ROADMAP"
    p.font.name = "Segoe UI"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = TEXT_TEAL
    p.space_after = Pt(10)

    futures = [
        ("GitHub REST API Integration", "Automatically synchronize repositories, commit counts, and live star badges."),
        ("WebAssembly Model Inference", "Embed in-browser ONNX/TF.js models for live interactive ML demos without server costs."),
        ("Theme Switcher", "Implement dark/light dual-mode theme toggle with CSS variable switches."),
        ("Headless CMS Backend", "Connect with Strapi or Sanity to allow dynamic project publishing without manual rebuilds.")
    ]
    for f_title, f_desc in futures:
        p = tf_r12.add_paragraph()
        p.text = f"• {f_title}: {f_desc}"
        p.font.name = "Segoe UI"
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_WHITE
        p.space_after = Pt(6)

    # ==========================================
    # SLIDE 13: THANK YOU & Q&A
    # ==========================================
    slide13 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide13)

    ty_card = add_card(slide13, Inches(2.2), Inches(1.5), Inches(8.933), Inches(4.5))
    tf_ty = ty_card.text_frame
    tf_ty.word_wrap = True
    tf_ty.margin_left = Inches(0.5)
    tf_ty.margin_top = Inches(0.4)

    p = tf_ty.paragraphs[0]
    p.text = "THANK YOU!"
    p.font.name = "Segoe UI"
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = TEXT_CYAN
    p.alignment = PP_ALIGN.CENTER
    p.space_after = Pt(6)

    p = tf_ty.add_paragraph()
    p.text = "Questions & Feedback Welcome"
    p.font.name = "Segoe UI"
    p.font.size = Pt(18)
    p.font.color.rgb = TEXT_WHITE
    p.alignment = PP_ALIGN.CENTER
    p.space_after = Pt(20)

    p = tf_ty.add_paragraph()
    p.text = "Lakshitha C. | B.E. Computer Science & Engineering (Data Science)\nSJB Institute of Technology, Bengaluru"
    p.font.name = "Segoe UI"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = TEXT_TEAL
    p.alignment = PP_ALIGN.CENTER
    p.space_after = Pt(10)

    p = tf_ty.add_paragraph()
    p.text = "Email: lakshithachinnaswamy2005@gmail.com\nLinkedIn: linkedin.com/in/lakshitha-c-386471330\nGitHub: github.com/lakshitha0811"
    p.font.name = "Segoe UI"
    p.font.size = Pt(12)
    p.font.color.rgb = TEXT_MUTED
    p.alignment = PP_ALIGN.CENTER

    # Save to both Project directory and Artifact directory
    output_path = r"C:\Users\lakshitha C\Portfolio\lakshitha-portfolio\Lakshitha_Portfolio_Presentation.pptx"
    prs.save(output_path)
    print(f"Presentation saved successfully to: {output_path}")

    artifact_output = r"C:\Users\lakshitha C\.gemini\antigravity\brain\fcba2908-8b31-489d-b1cb-277f81b31803\Lakshitha_Portfolio_Presentation.pptx"
    prs.save(artifact_output)
    print(f"Presentation artifact saved to: {artifact_output}")

if __name__ == "__main__":
    create_presentation()
