import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def build_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # Color Palette (Dark Theme matching portfolio)
    BG_DARK = RGBColor(7, 12, 24)       # #070C18
    CARD_BG = RGBColor(13, 24, 46)      # #0D182E
    CARD_BORDER = RGBColor(30, 48, 80)  # Border subtle
    CODE_BG = RGBColor(10, 18, 32)      # Terminal Dark #0A1220
    
    TEXT_WHITE = RGBColor(248, 250, 252)# Primary text #F8FAFC
    TEXT_MUTED = RGBColor(148, 163, 184)# Secondary text #94A3B8
    TEXT_CYAN = RGBColor(34, 211, 238)  # Cyan #22D3EE
    TEXT_TEAL = RGBColor(20, 184, 166)  # Teal #14B8A6
    TEXT_PURPLE = RGBColor(167, 139, 250)# Purple #A78BFA
    TEXT_GREEN = RGBColor(52, 211, 153) # Code Green #34D399
    TEXT_YELLOW = RGBColor(251, 191, 36)# Warning #FBBF24

    blank_layout = prs.slide_layouts[6]

    def set_bg(slide):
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

    user_up = r"C:\Users\lakshitha C\.gemini\antigravity\brain\fcba2908-8b31-489d-b1cb-277f81b31803\.user_uploaded"
    crops_dir = r"C:\Users\lakshitha C\Portfolio\lakshitha-portfolio\ppt_assets"
    
    img_hero = os.path.join(user_up, "media_1795682285957_8f89eb34.png")
    img_about = os.path.join(user_up, "media_1795682287800_9aa0005e.png")
    img_edu = os.path.join(user_up, "media_1795682289316_f278b370.png")
    img_proj = os.path.join(user_up, "media_1795682290427_ed49ed30.png")
    img_skills = os.path.join(user_up, "media_1795682291332_19a5d259.png")
    img_resume = os.path.join(user_up, "media_1795682293740_44938d69.png")
    img_contact = os.path.join(user_up, "media_1795682294733_3830173c.png")
    img_footer = os.path.join(user_up, "media_1795682296241_db5bf936.png")
    img_profile = r"C:\Users\lakshitha C\Portfolio\lakshitha-portfolio\public\images\profile.jpg"

    crop_css = os.path.join(crops_dir, "css_card_output.png")
    crop_form = os.path.join(crops_dir, "form_output.png")
    crop_clip = os.path.join(crops_dir, "clipboard_output.png")
    crop_canvas = os.path.join(crops_dir, "canvas_output.png")

    # ==========================================
    # SLIDE 1: TITLE SLIDE
    # ==========================================
    s1 = prs.slides.add_slide(blank_layout)
    set_bg(s1)

    tbox = s1.shapes.add_textbox(Inches(0.8), Inches(1.3), Inches(8.5), Inches(3.2))
    tf1 = tbox.text_frame
    tf1.word_wrap = True

    p = tf1.paragraphs[0]
    p.text = "ACADEMIC WEB DEVELOPMENT PROJECT"
    p.font.name = "Segoe UI"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = TEXT_CYAN
    p.space_after = Pt(8)

    p = tf1.add_paragraph()
    p.text = "Personal Portfolio Website"
    p.font.name = "Segoe UI"
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = TEXT_WHITE
    p.space_after = Pt(8)

    p = tf1.add_paragraph()
    p.text = "A Modern, Responsive & Interactive Web Application Built with React 19, Vite, and CSS3"
    p.font.name = "Segoe UI"
    p.font.size = Pt(15)
    p.font.color.rgb = TEXT_MUTED

    # Student Credentials Card
    icard = add_card(s1, Inches(0.8), Inches(4.5), Inches(11.733), Inches(2.4))
    itf = icard.text_frame
    itf.word_wrap = True
    itf.margin_left = Inches(0.3)
    itf.margin_top = Inches(0.2)

    p = itf.paragraphs[0]
    p.text = "STUDENT CREDENTIALS & INSTITUTION"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_TEAL
    p.space_after = Pt(6)

    bullets = [
        "Student Name: Lakshitha C.   |   Role: Data Science Student   |   CGPA: 9.83",
        "Degree: B.E. in Computer Science and Engineering (Data Science)   |   Batch: 2024 - 2028",
        "College: SJB Institute of Technology (SJBIT), Bengaluru, Karnataka, India",
        "Email: lakshithachinnaswamy2005@gmail.com   |   GitHub: github.com/lakshitha0811"
    ]
    for b in bullets:
        p = itf.add_paragraph()
        p.text = "• " + b
        p.font.name = "Segoe UI"
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_WHITE
        p.space_after = Pt(3)

    if os.path.exists(img_profile):
        s1.shapes.add_picture(img_profile, Inches(9.8), Inches(1.2), Inches(2.7), Inches(2.7))

    # ==========================================
    # SLIDE 2: AGENDA
    # ==========================================
    s2 = prs.slides.add_slide(blank_layout)
    set_bg(s2)
    add_header(s2, "Presentation Contents & Checklist", "Agenda")

    agenda = [
        ("01", "Introduction & Objectives", "Background, motivation & project goals"),
        ("02", "Technologies Used", "React 19, Vite 8, CSS3, JavaScript ES6+, HTML5 Canvas"),
        ("03", "Website Design & Structure", "Modern dark aesthetics, 10-section hierarchy"),
        ("04", "CSS Implementation", "Design tokens, CSS Grid, Flexbox, glassmorphic cards"),
        ("05", "Form & Validation", "Client-side validation, regex, inline UX error feedback"),
        ("06", "JavaScript Interactions", "React hooks, active scrollspy, clipboard API, mobile drawer"),
        ("07", "Array Operations", "Dynamic .map() rendering of 5 ML projects & skill tags"),
        ("08", "One Additional Feature", "Procedural 60 FPS HTML5 Canvas Starfield Simulation"),
        ("09", "Output Screenshots", "Visual evidence across all website sections & viewports"),
        ("10", "Conclusion & Future Scope", "Outcomes, technical mastery & future enhancements")
    ]

    for idx, (num, title, desc) in enumerate(agenda):
        col = idx // 5
        row = idx % 5
        x = Inches(0.8 + col * 5.95)
        y = Inches(1.5 + row * 1.1)

        card = add_card(s2, x, y, Inches(5.8), Inches(0.95))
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

        p = tf.add_paragraph()
        p.text = desc
        p.font.name = "Segoe UI"
        p.font.size = Pt(10.5)
        p.font.color.rgb = TEXT_MUTED

    # ==========================================
    # SLIDE 3: 1. INTRODUCTION AND OBJECTIVES
    # ==========================================
    s3 = prs.slides.add_slide(blank_layout)
    set_bg(s3)
    add_header(s3, "1. Introduction & Project Objectives", "Sl. No. 1")

    # Left: Background
    c_l3 = add_card(s3, Inches(0.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tf_l3 = c_l3.text_frame
    tf_l3.word_wrap = True
    tf_l3.margin_left = Inches(0.3)
    tf_l3.margin_top = Inches(0.3)

    p = tf_l3.paragraphs[0]
    p.text = "BACKGROUND & PROBLEM STATEMENT"
    p.font.name = "Segoe UI"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = TEXT_TEAL
    p.space_after = Pt(10)

    b_l3 = [
        "In the contemporary data science and software engineering landscape, an interactive digital portfolio is essential for showcasing practical capabilities to recruiters, mentors, and academic evaluators.",
        "Traditional static websites lack modularity, live interactivity, and responsive scalability. This project replaces static pages with a high-performance Single Page Application (SPA).",
        "Built to showcase academic excellence (CGPA: 9.83 at SJBIT), 5 practical machine learning projects, and validated professional credentials (NPTEL Elite, GDG)."
    ]
    for b in b_l3:
        p = tf_l3.add_paragraph()
        p.text = "• " + b
        p.font.name = "Segoe UI"
        p.font.size = Pt(11.5)
        p.font.color.rgb = TEXT_WHITE
        p.space_after = Pt(8)

    # Right: Objectives
    c_r3 = add_card(s3, Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tf_r3 = c_r3.text_frame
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
        "1. Component-Driven Architecture: Implement decoupled React components (Hero, About, Education, Projects, Skills, Resume, Contact).",
        "2. Developer Dark Aesthetics: Deep navy background (#070C18) with cyan/teal neon accents, starry animations, and glassmorphism.",
        "3. Interactive User Experience: Deliver smooth-scroll navigation, dynamic scrollspy tracking, one-click email copying, and mobile drawer.",
        "4. Strict Data Authenticity: Ensure verified academic records, real project tech stacks, and direct ATS-compliant resume download.",
        "5. Performance & Hygiene: Sub-second Vite bundling with 0 ESLint warnings, 0 console errors, and fully responsive layout."
    ]
    for o in objs:
        p = tf_r3.add_paragraph()
        p.text = o
        p.font.name = "Segoe UI"
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_WHITE
        p.space_after = Pt(6)

    # ==========================================
    # SLIDE 4: 2. TECHNOLOGIES USED
    # ==========================================
    s4 = prs.slides.add_slide(blank_layout)
    set_bg(s4)
    add_header(s4, "2. Technologies & Development Toolchain", "Sl. No. 2")

    techs = [
        ("React 19 (Frontend Framework)", TEXT_CYAN, [
            "Declarative UI component architecture with unidirectional data flow",
            "State management via React Hooks (useState, useEffect, useRef)",
            "Virtual DOM reconciliation for optimal 60 FPS re-rendering",
            "Decoupled modular components with custom SVG brand icons"
        ]),
        ("Vite 8 (Next-Gen Build Engine)", TEXT_TEAL, [
            "Lightning-fast Hot Module Replacement (HMR < 50ms) in VS Code",
            "Rollup-based optimized production asset bundling",
            "Native ES Modules (ESM) serving during local development",
            "Zero configuration overhead and lean dependency footprint"
        ]),
        ("Modern CSS3 & Design System", TEXT_PURPLE, [
            "CSS Custom Properties (:root) for centralized theme tokens",
            "CSS Grid (auto-fit minmax) & Flexbox layout systems",
            "Glassmorphism styling (backdrop-filter: blur(12px))",
            "Fluid responsiveness via CSS Media Queries (mobile-first)"
        ]),
        ("HTML5 Canvas & Tooling Suite", TEXT_YELLOW, [
            "HTML5 Canvas 2D Context for particle rendering loop",
            "Lucide React & Custom SVG for lightweight iconography",
            "Visual Studio Code with integrated terminal & live reload",
            "ESLint v10 for automated static code analysis and hygiene"
        ])
    ]

    for idx, (title, color, pts) in enumerate(techs):
        col = idx % 2
        row = idx // 2
        x = Inches(0.8 + col * 5.95)
        y = Inches(1.5 + row * 2.7)

        card = add_card(s4, x, y, Inches(5.8), Inches(2.5))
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
    s5 = prs.slides.add_slide(blank_layout)
    set_bg(s5)
    add_header(s5, "3. Website Architecture & Section Sequence", "Sl. No. 3")

    c_l5 = add_card(s5, Inches(0.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tf_l5 = c_l5.text_frame
    tf_l5.word_wrap = True
    tf_l5.margin_left = Inches(0.25)
    tf_l5.margin_top = Inches(0.25)

    p = tf_l5.paragraphs[0]
    p.text = "STRICT 10-SECTION HIERARCHY"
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

    c_r5 = add_card(s5, Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tf_r5 = c_r5.text_frame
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
    # SLIDE 6: 4. CSS IMPLEMENTATION (CODE + REAL OUTPUT)
    # ==========================================
    s6 = prs.slides.add_slide(blank_layout)
    set_bg(s6)
    add_header(s6, "4. CSS Implementation (Design Tokens & Glassmorphic Cards)", "Sl. No. 4: Code Snippet with Output")

    # Code Box Left
    c_c6 = add_card(s6, Inches(0.8), Inches(1.5), Inches(5.7), Inches(5.3), bg_color=CODE_BG)
    tf_c6 = c_c6.text_frame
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

    # Output Box Right with Real Screenshot Crop
    c_o6 = add_card(s6, Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tf_o6 = c_o6.text_frame
    tf_o6.word_wrap = True
    tf_o6.margin_left = Inches(0.3)
    tf_o6.margin_top = Inches(0.2)

    p = tf_o6.paragraphs[0]
    p.text = "LIVE OUTPUT: RENDERED GLASSMORPHIC CARD"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_TEAL
    p.space_after = Pt(6)

    # Embed Real Crop of Project Card
    if os.path.exists(crop_css):
        s6.shapes.add_picture(crop_css, Inches(7.1), Inches(2.1), Inches(5.1), Inches(2.6))

    p = tf_o6.add_paragraph()
    p.text = "\n\n\n\n\n\n\n\n\n\nCSS IMPLEMENTATION HIGHLIGHTS:"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_WHITE
    p.space_after = Pt(4)

    expls = [
        "• Frosted Glass Depth: backdrop-filter: blur(12px) blurs background stars softly.",
        "• Micro-interaction Hover: translateY(-6px) lifts the card on hover with volumetric cyan glow.",
        "• Global Design System: :root variables guarantee uniform spacing and effortless theme scaling."
    ]
    for ex in expls:
        p = tf_o6.add_paragraph()
        p.text = ex
        p.font.name = "Segoe UI"
        p.font.size = Pt(10)
        p.font.color.rgb = TEXT_MUTED
        p.space_after = Pt(2)

    # ==========================================
    # SLIDE 7: 5. FORM AND VALIDATION (CODE + REAL OUTPUT)
    # ==========================================
    s7 = prs.slides.add_slide(blank_layout)
    set_bg(s7)
    add_header(s7, "5. Form & Validation Implementation", "Sl. No. 5: Code Snippet with Output")

    c_c7 = add_card(s7, Inches(0.8), Inches(1.5), Inches(5.7), Inches(5.3), bg_color=CODE_BG)
    tf_c7 = c_c7.text_frame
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

    c_o7 = add_card(s7, Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tf_o7 = c_o7.text_frame
    tf_o7.word_wrap = True
    tf_o7.margin_left = Inches(0.3)
    tf_o7.margin_top = Inches(0.2)

    p = tf_o7.paragraphs[0]
    p.text = "LIVE OUTPUT: INTERACTIVE CONTACT FORM"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_TEAL
    p.space_after = Pt(6)

    if os.path.exists(crop_form):
        s7.shapes.add_picture(crop_form, Inches(7.1), Inches(2.1), Inches(5.1), Inches(2.6))

    p = tf_o7.add_paragraph()
    p.text = "\n\n\n\n\n\n\n\n\n\nVALIDATION & UX FEATURES:"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_WHITE
    p.space_after = Pt(4)

    v_pts = [
        "• Instant Inline Feedback: Error states clear dynamically as user types.",
        "• Native Mailto Fallback: Seamless client dispatch even in offline environments.",
        "• ARIA Accessible: aria-invalid and aria-describedby ensure screen reader compatibility."
    ]
    for pt in v_pts:
        p = tf_o7.add_paragraph()
        p.text = "• " + pt
        p.font.name = "Segoe UI"
        p.font.size = Pt(10)
        p.font.color.rgb = TEXT_MUTED
        p.space_after = Pt(2)

    # ==========================================
    # SLIDE 8: 6. JAVASCRIPT INTERACTIONS (CODE + REAL OUTPUT)
    # ==========================================
    s8 = prs.slides.add_slide(blank_layout)
    set_bg(s8)
    add_header(s8, "6. JavaScript Interactions & React Hooks", "Sl. No. 6: Code Snippet with Output")

    c_c8 = add_card(s8, Inches(0.8), Inches(1.5), Inches(5.7), Inches(5.3), bg_color=CODE_BG)
    tf_c8 = c_c8.text_frame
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

    code_js = """// 1. One-Click Clipboard API with Dynamic Feedback
const handleCopyEmail = () => {
  navigator.clipboard.writeText("lakshithachinnaswamy2005@gmail.com");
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

    c_o8 = add_card(s8, Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tf_o8 = c_o8.text_frame
    tf_o8.word_wrap = True
    tf_o8.margin_left = Inches(0.3)
    tf_o8.margin_top = Inches(0.2)

    p = tf_o8.paragraphs[0]
    p.text = "LIVE OUTPUT: ONE-CLICK CLIPBOARD TOOL"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_TEAL
    p.space_after = Pt(6)

    if os.path.exists(crop_clip):
        s8.shapes.add_picture(crop_clip, Inches(7.1), Inches(2.2), Inches(5.1), Inches(1.5))

    p = tf_o8.add_paragraph()
    p.text = "\n\n\n\n\n\n\nINTERACTION & UX ADVANTAGES:"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_WHITE
    p.space_after = Pt(4)

    i_pts = [
        "• Passive Scroll Listeners: { passive: true } prevents thread-blocking during rapid page scrolling.",
        "• Automatic Feedback Reset: 2.5-second setTimeout reverts copy state cleanly without manual clicks.",
        "• Scrollspy Indicator: Active navbar link dynamically follows viewport coordinates in real-time."
    ]
    for pt in i_pts:
        p = tf_o8.add_paragraph()
        p.text = "• " + pt
        p.font.name = "Segoe UI"
        p.font.size = Pt(10)
        p.font.color.rgb = TEXT_MUTED
        p.space_after = Pt(3)

    # ==========================================
    # SLIDE 9: 7. ARRAY OPERATIONS (CODE + REAL OUTPUT)
    # ==========================================
    s9 = prs.slides.add_slide(blank_layout)
    set_bg(s9)
    add_header(s9, "7. Array Operations in React (.map & Nested Iteration)", "Sl. No. 7: Code Snippet with Output")

    c_c9 = add_card(s9, Inches(0.8), Inches(1.5), Inches(5.7), Inches(5.3), bg_color=CODE_BG)
    tf_c9 = c_c9.text_frame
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

    c_o9 = add_card(s9, Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tf_o9 = c_o9.text_frame
    tf_o9.word_wrap = True
    tf_o9.margin_left = Inches(0.3)
    tf_o9.margin_top = Inches(0.2)

    p = tf_o9.paragraphs[0]
    p.text = "LIVE OUTPUT: DYNAMIC PROJECT GRID"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_TEAL
    p.space_after = Pt(6)

    # Embed Real Project Screenshot
    if os.path.exists(img_proj):
        s9.shapes.add_picture(img_proj, Inches(7.1), Inches(2.1), Inches(5.1), Inches(2.6))

    p = tf_o9.add_paragraph()
    p.text = "\n\n\n\n\n\n\n\n\n\nWHY ARRAY OPERATIONS MATTER IN REACT:"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_WHITE
    p.space_after = Pt(4)

    arr_advs = [
        "• DRY Architecture: Eliminates 300+ lines of duplicate HTML through clean JSON mapping.",
        "• Virtual DOM Reconciliation: key={index} optimizes re-rendering performance.",
        "• Nested Iteration: Renders dynamic technology badges inside each card seamlessly."
    ]
    for adv in arr_advs:
        p = tf_o9.add_paragraph()
        p.text = "• " + adv
        p.font.name = "Segoe UI"
        p.font.size = Pt(10)
        p.font.color.rgb = TEXT_MUTED
        p.space_after = Pt(2)

    # ==========================================
    # SLIDE 10: 8. ONE ADDITIONAL FEATURE (CANVAS ENGINE)
    # ==========================================
    s10 = prs.slides.add_slide(blank_layout)
    set_bg(s10)
    add_header(s10, "8. Additional Feature: Procedural Canvas Starfield", "Sl. No. 8: Code Snippet with Output")

    c_c10 = add_card(s10, Inches(0.8), Inches(1.5), Inches(5.7), Inches(5.3), bg_color=CODE_BG)
    tf_c10 = c_c10.text_frame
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

    c_o10 = add_card(s10, Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tf_o10 = c_o10.text_frame
    tf_o10.word_wrap = True
    tf_o10.margin_left = Inches(0.3)
    tf_o10.margin_top = Inches(0.2)

    p = tf_o10.paragraphs[0]
    p.text = "LIVE OUTPUT: 60 FPS INTERACTIVE CANVAS SKY"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_TEAL
    p.space_after = Pt(6)

    if os.path.exists(crop_canvas):
        s10.shapes.add_picture(crop_canvas, Inches(7.1), Inches(2.1), Inches(5.1), Inches(2.4))

    p = tf_o10.add_paragraph()
    p.text = "\n\n\n\n\n\n\n\n\nENGINEERING HIGHLIGHTS:"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_WHITE
    p.space_after = Pt(4)

    c_pts = [
        "• Pure JavaScript Canvas API: Zero heavy external 3D libraries (Three.js/WebGL).",
        "• Trigonometric Twinkle: Math.sin(time) models natural stellar luminance variation.",
        "• Accessibility Safeguard: Automatically detects prefers-reduced-motion to halt animation."
    ]
    for pt in c_pts:
        p = tf_o10.add_paragraph()
        p.text = "• " + pt
        p.font.name = "Segoe UI"
        p.font.size = Pt(10)
        p.font.color.rgb = TEXT_MUTED
        p.space_after = Pt(2)

    # ==========================================
    # SLIDE 11: 9. OUTPUT SCREENSHOTS - HERO & ABOUT
    # ==========================================
    s11 = prs.slides.add_slide(blank_layout)
    set_bg(s11)
    add_header(s11, "9. Output Screenshots (Hero & About Sections)", "Sl. No. 9: Visual Output")

    # Left Card: Hero Screenshot
    c_s11_1 = add_card(s11, Inches(0.8), Inches(1.4), Inches(5.7), Inches(5.5))
    tf = c_s11_1.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.15)
    p = tf.paragraphs[0]
    p.text = "HERO & NAVIGATION SECTION"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_CYAN

    if os.path.exists(img_hero):
        s11.shapes.add_picture(img_hero, Inches(1.0), Inches(1.9), Inches(5.3), Inches(2.8))

    p = tf.add_paragraph()
    p.text = "\n\n\n\n\n\n\n\n\n\n• Formal headshot avatar with available status badge\n• High-contrast cyan CGPA: 9.83 pill badge\n• Quick action CTAs: Explore Projects & Contact Me"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10)
    p.font.color.rgb = TEXT_WHITE

    # Right Card: About Screenshot
    c_s11_2 = add_card(s11, Inches(6.8), Inches(1.4), Inches(5.7), Inches(5.5))
    tf = c_s11_2.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.15)
    p = tf.paragraphs[0]
    p.text = "ABOUT ME SECTION"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_TEAL

    if os.path.exists(img_about):
        s11.shapes.add_picture(img_about, Inches(7.0), Inches(1.9), Inches(5.3), Inches(2.8))

    p = tf.add_paragraph()
    p.text = "\n\n\n\n\n\n\n\n\n\n• Detailed academic background at SJBIT (BE CSE-DS)\n• 4 capability highlight cards + engineering rigor card\n• Clean glassmorphic typography with zero clutter"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10)
    p.font.color.rgb = TEXT_WHITE

    # ==========================================
    # SLIDE 12: 9. OUTPUT SCREENSHOTS - EDUCATION & PROJECTS
    # ==========================================
    s12 = prs.slides.add_slide(blank_layout)
    set_bg(s12)
    add_header(s12, "9. Output Screenshots (Education & Projects Sections)", "Sl. No. 9: Visual Output")

    # Left: Education
    c_s12_1 = add_card(s12, Inches(0.8), Inches(1.4), Inches(5.7), Inches(5.5))
    tf = c_s12_1.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.15)
    p = tf.paragraphs[0]
    p.text = "MY EDUCATION SECTION"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_CYAN

    if os.path.exists(img_edu):
        s12.shapes.add_picture(img_edu, Inches(1.0), Inches(1.9), Inches(5.3), Inches(2.8))

    p = tf.add_paragraph()
    p.text = "\n\n\n\n\n\n\n\n\n\n• Bachelor of Engineering (BE) in CSE (Data Science)\n• Institution: SJB Institute of Technology, Bengaluru\n• Highlights academic excellence: Current CGPA 9.83"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10)
    p.font.color.rgb = TEXT_WHITE

    # Right: Projects
    c_s12_2 = add_card(s12, Inches(6.8), Inches(1.4), Inches(5.7), Inches(5.5))
    tf = c_s12_2.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.15)
    p = tf.paragraphs[0]
    p.text = "FEATURED PROJECTS SECTION"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_TEAL

    if os.path.exists(img_proj):
        s12.shapes.add_picture(img_proj, Inches(7.0), Inches(1.9), Inches(5.3), Inches(2.8))

    p = tf.add_paragraph()
    p.text = "\n\n\n\n\n\n\n\n\n\n• AI Network Intrusion Detection & Smart Resume Analyzer\n• Mood-Based Music Player & Rapid Vehicle Assistant\n• Categorized technology badges for instant evaluation"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10)
    p.font.color.rgb = TEXT_WHITE

    # ==========================================
    # SLIDE 13: 9. OUTPUT SCREENSHOTS - SKILLS & RESUME
    # ==========================================
    s13 = prs.slides.add_slide(blank_layout)
    set_bg(s13)
    add_header(s13, "9. Output Screenshots (Skills & Resume Sections)", "Sl. No. 9: Visual Output")

    # Left: Skills
    c_s13_1 = add_card(s13, Inches(0.8), Inches(1.4), Inches(5.7), Inches(5.5))
    tf = c_s13_1.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.15)
    p = tf.paragraphs[0]
    p.text = "SKILLS & CAPABILITIES SECTION"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_CYAN

    if os.path.exists(img_skills):
        s13.shapes.add_picture(img_skills, Inches(1.0), Inches(1.9), Inches(5.3), Inches(2.8))

    p = tf.add_paragraph()
    p.text = "\n\n\n\n\n\n\n\n\n\n• 3 Clear Categories: Languages, Tools, Areas of Interest\n• Zero artificial percentage bars - honest capability badges\n• Highlights Python, Scikit-learn, Streamlit, Git & SQL"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10)
    p.font.color.rgb = TEXT_WHITE

    # Right: Resume
    c_s13_2 = add_card(s13, Inches(6.8), Inches(1.4), Inches(5.7), Inches(5.5))
    tf = c_s13_2.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.15)
    p = tf.paragraphs[0]
    p.text = "MY RESUME SECTION"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_TEAL

    if os.path.exists(img_resume):
        s13.shapes.add_picture(img_resume, Inches(7.0), Inches(1.9), Inches(5.3), Inches(2.8))

    p = tf.add_paragraph()
    p.text = "\n\n\n\n\n\n\n\n\n\n• Dual CTA: 'View Resume' (in new tab) + 'Download PDF'\n• Points to verified real ATS-compliant resume file\n• Summarizes top credentials for quick recruiter screening"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10)
    p.font.color.rgb = TEXT_WHITE

    # ==========================================
    # SLIDE 14: 9. OUTPUT SCREENSHOTS - CONTACT & FOOTER
    # ==========================================
    s14 = prs.slides.add_slide(blank_layout)
    set_bg(s14)
    add_header(s14, "9. Output Screenshots (Contact & Footer Sections)", "Sl. No. 9: Visual Output")

    # Left: Contact
    c_s14_1 = add_card(s14, Inches(0.8), Inches(1.4), Inches(5.7), Inches(5.5))
    tf = c_s14_1.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.15)
    p = tf.paragraphs[0]
    p.text = "CONTACT ME SECTION"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_CYAN

    if os.path.exists(img_contact):
        s14.shapes.add_picture(img_contact, Inches(1.0), Inches(1.9), Inches(5.3), Inches(2.8))

    p = tf.add_paragraph()
    p.text = "\n\n\n\n\n\n\n\n\n\n• Interactive contact form with real-time input validation\n• One-click email copy tool with 2.5s feedback tooltip\n• Direct links to LinkedIn, GitHub, and Bengaluru location"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10)
    p.font.color.rgb = TEXT_WHITE

    # Right: Footer
    c_s14_2 = add_card(s14, Inches(6.8), Inches(1.4), Inches(5.7), Inches(5.5))
    tf = c_s14_2.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.2)
    tf.margin_top = Inches(0.15)
    p = tf.paragraphs[0]
    p.text = "MODERN FOOTER COMPONENT"
    p.font.name = "Segoe UI"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEXT_TEAL

    if os.path.exists(img_footer):
        s14.shapes.add_picture(img_footer, Inches(7.0), Inches(2.2), Inches(5.3), Inches(1.8))

    p = tf.add_paragraph()
    p.text = "\n\n\n\n\n\n\n\n• Quick navigation anchor links to jump to any section\n• Direct social icons for GitHub, LinkedIn, and Email\n• Smooth 'Back to Top' button for easy navigation"
    p.font.name = "Segoe UI"
    p.font.size = Pt(10)
    p.font.color.rgb = TEXT_WHITE

    # ==========================================
    # SLIDE 15: 10. CONCLUSION & FUTURE SCOPE
    # ==========================================
    s15 = prs.slides.add_slide(blank_layout)
    set_bg(s15)
    add_header(s15, "10. Conclusion, Key Learnings & Future Scope", "Sl. No. 10")

    c_l15 = add_card(s15, Inches(0.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tf_l15 = c_l15.text_frame
    tf_l15.word_wrap = True
    tf_l15.margin_left = Inches(0.3)
    tf_l15.margin_top = Inches(0.3)

    p = tf_l15.paragraphs[0]
    p.text = "PROJECT SUMMARY & OUTCOMES"
    p.font.name = "Segoe UI"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = TEXT_CYAN
    p.space_after = Pt(10)

    outcomes = [
        "Successfully designed, implemented, and refined a complete personal portfolio web application.",
        "Mastered React 19 component lifecycle, state management hooks, and modern CSS architecture.",
        "Demonstrated robust client-side validation, procedural Canvas particle loops, and array mapping.",
        "Maintained 100% data authenticity (CGPA: 9.83 at SJBIT, NPTEL Elite) with 0 lint warnings."
    ]
    for out in outcomes:
        p = tf_l15.add_paragraph()
        p.text = "✓ " + out
        p.font.name = "Segoe UI"
        p.font.size = Pt(11.5)
        p.font.color.rgb = TEXT_WHITE
        p.space_after = Pt(8)

    c_r15 = add_card(s15, Inches(6.8), Inches(1.5), Inches(5.7), Inches(5.3))
    tf_r15 = c_r15.text_frame
    tf_r15.word_wrap = True
    tf_r15.margin_left = Inches(0.3)
    tf_r15.margin_top = Inches(0.3)

    p = tf_r15.paragraphs[0]
    p.text = "FUTURE ENHANCEMENTS & ROADMAP"
    p.font.name = "Segoe UI"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = TEXT_TEAL
    p.space_after = Pt(10)

    futures = [
        ("GitHub REST API Integration", "Automatically fetch live commit history, active branches, and star counts."),
        ("WebAssembly Model Inference", "Execute in-browser ONNX/TF.js models for interactive machine learning demos."),
        ("Theme Switcher", "Support dark/light theme switching using CSS variable toggles."),
        ("Headless CMS Integration", "Connect with Strapi or Sanity to publish new projects without manual code rebuilds.")
    ]
    for f_title, f_desc in futures:
        p = tf_r15.add_paragraph()
        p.text = f"• {f_title}: {f_desc}"
        p.font.name = "Segoe UI"
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_WHITE
        p.space_after = Pt(6)

    # ==========================================
    # SLIDE 16: THANK YOU & Q&A
    # ==========================================
    s16 = prs.slides.add_slide(blank_layout)
    set_bg(s16)

    ty_card = add_card(s16, Inches(2.2), Inches(1.5), Inches(8.933), Inches(4.5))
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

    # Save to all target locations
    paths_to_save = [
        r"C:\Users\lakshitha C\Portfolio\lakshitha-portfolio\Lakshitha_Portfolio_Presentation.pptx",
        r"C:\Users\lakshitha C\Downloads\Lakshitha_Portfolio_Presentation.pptx",
        r"C:\Users\lakshitha C\OneDrive\Desktop\Lakshitha_Portfolio_Presentation.pptx",
        r"C:\Users\lakshitha C\Desktop\Lakshitha_Portfolio_Presentation.pptx"
    ]
    for pth in paths_to_save:
        try:
            prs.save(pth)
            print(f"Saved: {pth}")
        except Exception as e:
            print(f"Failed to save {pth}: {e}")

if __name__ == "__main__":
    build_presentation()
