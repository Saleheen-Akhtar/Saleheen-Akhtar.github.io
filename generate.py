import math

# ASCII art
detailed_ascii_art = [
    "                   .,1;:,,.                   ",
    "               .18@@@@@@@@@@8;                ",
    "             :8@@@88888888@@@@@8:             ",
    "           :8@@8;,.      .,;8@@@@@.           ",
    "          1@@8:              :8@@@@.          ",
    "         :@@8.                .8@@@@.         ",
    "         8@8:                  :@@@@8         ",
    "        ;@@8                    8@@@@;        ",
    "        1@@8                    8@@@@1        ",
    "        1@@8                    8@@@@1        ",
    "        ;@@8                    8@@@@;        ",
    "         8@8;                  ;8@@@8         ",
    "         .8@8:                :8@@@8.         ",
    "          .8@@;              ;8@@@8.          ",
    "            ;8@8;.        .;8@@@8;            ",
    "              :8@@88111188@@@8:               ",
    "                 .;1888881;.                  ",
    "                                              ",
    "              .,:;;111111;;:,.                ",
    "           .;8@@@@@@@@@@@@@@@@8;.             ",
    "         :8@@@81;:,......,;:18@@@8:           ",
    "       .8@@81.                .18@@8.         ",
    "      .8@@1.                    .1@@8.        ",
    "     .8@8:                        :8@8.       ",
    "    .8@8.                          .8@8.      ",
    "    1@8:                            :8@1      ",
    "   :@@;                              ;@@:     ",
    "   8@8                                8@8     ",
    "  :@8:                                :8@:    ",
    "  ;@8                                  8@;    ",
    "  1@8                                  8@1    "
]

def create_typing_animation(texts, x, y, font_size, fill_color, duration_per_text=4):
    total_duration = len(texts) * duration_per_text
    anim_elements = ""

    # 4s timeline mapped to total_duration
    t_type = 1.5 / total_duration
    t_hold = 3.0 / total_duration
    t_untype = 3.5 / total_duration
    t_end = 4.0 / total_duration

    for i, text in enumerate(texts):
        start_time = i * duration_per_text
        clip_id = f"typewriter-clip-{i}"

        anim_elements += f"""
        <clipPath id="{clip_id}">
            <rect x="{x}" y="{y-font_size}" width="0" height="{font_size*1.5}">
                <animate attributeName="width" values="0; 300; 300; 0; 0; 0" keyTimes="0; {t_type:.4f}; {t_hold:.4f}; {t_untype:.4f}; {t_end:.4f}; 1" begin="{start_time}s" dur="{total_duration}s" repeatCount="indefinite" />
            </rect>
        </clipPath>
        <text x="{x}" y="{y}" class="code-text" font-size="{font_size}" fill="{fill_color}" font-weight="500" clip-path="url(#{clip_id})">
            > {text}
        </text>
        """

    return anim_elements

def generate_svg(theme="dark"):
    is_dark = theme == "dark"

    bg_color = "#030712" if is_dark else "#FFFFFF"
    panel_bg = "rgba(15, 23, 42, 0.4)" if is_dark else "rgba(248, 250, 252, 0.5)"
    panel_bg_solid = "#0F172A" if is_dark else "#F8FAFC"
    border_color = "rgba(255,255,255,0.08)" if is_dark else "rgba(15,23,42,0.08)"
    text_primary = "#F8FAFC" if is_dark else "#0F172A"
    text_muted = "#94A3B8" if is_dark else "#475569"

    if is_dark:
        accent_1, accent_2, accent_3 = "#7C3AED", "#22D3EE", "#10B981"
        ascii_color_1, ascii_color_2 = "#22D3EE", "#7C3AED" # cyan to purple
        bg_glow_1 = "rgba(59, 130, 246, 0.15)" # blue
        bg_glow_2 = "rgba(147, 51, 234, 0.15)" # purple
        bg_glow_3 = "rgba(16, 185, 129, 0.1)" # emerald
        pill_hover_bg = "rgba(255, 255, 255, 0.1)"
        pill_border = "rgba(255,255,255,0.15)"
        pill_text = "#94A3B8"
    else:
        accent_1, accent_2, accent_3 = "#2563EB", "#06B6D4", "#10B981"
        ascii_color_1, ascii_color_2 = "#2563EB", "#06B6D4" # blue to cyan
        bg_glow_1 = "rgba(59, 130, 246, 0.08)" # blue
        bg_glow_2 = "rgba(6, 182, 212, 0.08)" # cyan
        bg_glow_3 = "rgba(16, 185, 129, 0.05)" # emerald
        pill_hover_bg = "rgba(15, 23, 42, 0.05)"
        pill_border = "rgba(15, 23, 42, 0.15)"
        pill_text = "#475569"

    # Generate left panel ASCII lines
    ascii_elements = ""
    y_start = 70
    line_height = 14
    for i, line in enumerate(detailed_ascii_art):
        delay = i * 0.05
        ascii_elements += f"""
        <text x="215" y="{y_start + i * line_height}" text-anchor="middle" class="code-text ascii-line" font-size="12" font-weight="600" fill="url(#ascii-gradient)" filter="url(#glow-filter)" letter-spacing="1">
            {line.replace(' ', '&#160;')}
            <animate attributeName="opacity" values="0; 1; 1" keyTimes="0; 0.1; 1" dur="{len(detailed_ascii_art)*0.05 + 2}s" begin="{delay}s" fill="freeze" />
        </text>
        """

    roles = [
        "Frontend Engineer",
        "Full Stack Developer",
        "Open Source Contributor",
        "UI Engineer",
        "AI Enthusiast"
    ]

    typing_anim = create_typing_animation(roles, 50, 140, 20, accent_2, 4)

    # Personal details revealing
    details = [
        ("Location", "Bengaluru, India"),
        ("Education", "Master of Computer Application (MCA)"),
        ("Current Focus", "AI-integrated tools &amp; Full Stack Web Apps"),
        ("Portfolio", "loudsilence.vercel.app"),
        ("Email", "Saleheenakhtar.56@gmail.com")
    ]

    details_elements = ""
    start_y = 190
    for i, (label, val) in enumerate(details):
        delay = 1.0 + (i * 0.3)
        details_elements += f"""
        <g opacity="0">
            <text x="50" y="{start_y + i * 36}" class="code-text" font-size="14" fill="{text_muted}" font-weight="500">{label}</text>
            <text x="200" y="{start_y + i * 36}" class="main-text" font-size="15" fill="{text_primary}" font-weight="600">{val}</text>
            <animate attributeName="opacity" values="0; 1" dur="0.8s" begin="{delay}s" fill="freeze" />
            <animate attributeName="transform" type="translate" values="-10,0; 0,0" dur="0.8s" begin="{delay}s" fill="freeze" />
        </g>
        """

    # Skills section
    skills = ["React", "Next.js", "Node.js", "TypeScript", "Tailwind", "Python", "Docker", "PostgreSQL", "AWS", "Git", "Figma", "MongoDB"]

    skills_elements = ""
    skill_x = 50
    skill_y = 390
    row_count = 0

    # Calculate initial delay
    skills_delay = 1.0 + (len(details) * 0.3) + 0.5

    for i, skill in enumerate(skills):
        skill_width = len(skill) * 9 + 30

        if skill_x + skill_width > 600:
            skill_x = 50
            skill_y += 45
            row_count += 1

        anim_delay = skills_delay + (i * 0.1)

        # Adding a filter for the glow on hover is tricky pure CSS without structural changes,
        # but scaling and stroke color changes are effective. We already defined `.skill-pill` styles.
        skills_elements += f"""
        <g class="skill-pill" transform="translate({skill_x}, {skill_y})" opacity="0">
            <rect width="{skill_width}" height="32" rx="16" fill="transparent" stroke="{pill_border}" stroke-width="1.5" />
            <text x="{skill_width/2}" y="21" text-anchor="middle" class="main-text" font-size="13" font-weight="500" fill="{pill_text}">{skill}</text>
            <animate attributeName="opacity" values="0; 1" dur="0.5s" begin="{anim_delay}s" fill="freeze" />
            <animate attributeName="transform" type="translate" values="{skill_x},-10; {skill_x},{skill_y}" dur="0.5s" begin="{anim_delay}s" fill="freeze" />
        </g>
        """

        skill_x += skill_width + 12

    # Social Icons
    socials_delay = skills_delay + (len(skills) * 0.1) + 0.5
    socials_elements = f"""
        <g opacity="0" transform="translate(50, 500)">
            <!-- GitHub -->
            <a href="https://github.com" target="_blank" class="social-icon">
                <svg x="0" y="0" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="url(#accent-gradient)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.87a3.37 3.37 0 0 0-.94-2.61c3.14-.35 6.44-1.54 6.44-7A5.44 5.44 0 0 0 20 4.77 5.07 5.07 0 0 0 19.91 1S18.73.65 16 2.48a13.38 13.38 0 0 0-7 0C6.27.65 5.09 1 5.09 1A5.07 5.07 0 0 0 5 4.77a5.44 5.44 0 0 0-1.5 3.78c0 5.42 3.3 6.61 6.44 7A3.37 3.37 0 0 0 9 18.13V22"></path>
                </svg>
            </a>
            <!-- LinkedIn -->
            <a href="https://linkedin.com" target="_blank" class="social-icon">
                <svg x="40" y="0" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="url(#accent-gradient)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"></path>
                    <rect x="2" y="9" width="4" height="12"></rect>
                    <circle cx="4" cy="4" r="2"></circle>
                </svg>
            </a>
            <!-- Twitter / X -->
            <a href="https://twitter.com" target="_blank" class="social-icon">
                <svg x="80" y="0" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="url(#accent-gradient)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M22 4s-.7 2.1-2 3.4c1.6 10-9.4 17.3-18 11.6 2.2.1 4.4-.6 6-2C3 15.5.5 9.6 3 5c2.2 2.6 5.6 4.1 9 4-.9-4.2 4-6.6 7-3.8 1.1 0 3-1.2 3-1.2z"></path>
                </svg>
            </a>
            <!-- Portfolio -->
            <a href="https://loudsilence.vercel.app" target="_blank" class="social-icon">
                <svg x="120" y="0" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="url(#accent-gradient)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <circle cx="12" cy="12" r="10"></circle>
                    <line x1="2" y1="12" x2="22" y2="12"></line>
                    <path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"></path>
                </svg>
            </a>

            <animate attributeName="opacity" values="0; 1" dur="1s" begin="{socials_delay}s" fill="freeze" />
            <animate attributeName="transform" type="translate" values="50,520; 50,500" dur="1s" begin="{socials_delay}s" fill="freeze" />
        </g>
    """

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1180 610" width="1180" height="610">
  <defs>
    <style>
      @import url('https://fonts.googleapis.com/css2?family=Fira+Code:wght@400;500;600;700&amp;family=Inter:wght@400;500;600;700&amp;display=swap');

      .main-text {{ font-family: 'Inter', -apple-system, sans-serif; }}
      .code-text {{ font-family: 'Fira Code', monospace; white-space: pre; }}

      .skill-pill {{
        transition: all 0.3s ease;
        cursor: pointer;
      }}

      .skill-pill:hover rect {{
        transform: scale(1.05);
        transform-origin: center;
        transform-box: fill-box;
        fill: {pill_hover_bg};
        stroke: {accent_2};
        filter: url(#glow-filter);
      }}

      .skill-pill:hover text {{
        transform: scale(1.05);
        transform-origin: center;
        transform-box: fill-box;
        fill: {text_primary};
      }}

      .social-icon {{
        transition: all 0.3s ease;
      }}
      .social-icon:hover {{
        transform: translateY(-2px);
      }}
      .social-icon:hover svg {{
        filter: url(#glow-filter);
      }}

      .ascii-line {{
        opacity: 0;
      }}

      @keyframes float {{
        0%, 100% {{ transform: translateY(0px); }}
        50% {{ transform: translateY(-10px); }}
      }}

      .floating {{
        animation: float 6s ease-in-out infinite;
      }}

      @keyframes blink {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0; }}
      }}
      .cursor-blink {{
        animation: blink 1s step-end infinite;
      }}
    </style>

    <!-- Linear Gradients -->
    <linearGradient id="accent-gradient" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{accent_1}">
        <animate attributeName="stop-color" values="{accent_1};{accent_2};{accent_3};{accent_1}" dur="8s" repeatCount="indefinite" />
      </stop>
      <stop offset="50%" stop-color="{accent_2}">
        <animate attributeName="stop-color" values="{accent_2};{accent_3};{accent_1};{accent_2}" dur="8s" repeatCount="indefinite" />
      </stop>
      <stop offset="100%" stop-color="{accent_3}">
        <animate attributeName="stop-color" values="{accent_3};{accent_1};{accent_2};{accent_3}" dur="8s" repeatCount="indefinite" />
      </stop>
    </linearGradient>

    <linearGradient id="ascii-gradient" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{ascii_color_1}">
        <animate attributeName="stop-color" values="{ascii_color_1};{ascii_color_2};{ascii_color_1}" dur="5s" repeatCount="indefinite" />
      </stop>
      <stop offset="100%" stop-color="{ascii_color_2}">
        <animate attributeName="stop-color" values="{ascii_color_2};{ascii_color_1};{ascii_color_2}" dur="5s" repeatCount="indefinite" />
      </stop>
    </linearGradient>

    <linearGradient id="panel-border" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{border_color}">
        <animate attributeName="stop-color" values="{border_color}; {text_primary}; {border_color}" dur="4s" repeatCount="indefinite" />
      </stop>
      <stop offset="50%" stop-color="transparent" />
      <stop offset="100%" stop-color="{border_color}">
        <animate attributeName="stop-color" values="{border_color}; {text_primary}; {border_color}" dur="4s" repeatCount="indefinite" begin="2s" />
      </stop>
    </linearGradient>

    <!-- Radial Gradients for Background Glows -->
    <radialGradient id="glow-1" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{bg_glow_1}" />
      <stop offset="100%" stop-color="transparent" />
    </radialGradient>
    <radialGradient id="glow-2" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{bg_glow_2}" />
      <stop offset="100%" stop-color="transparent" />
    </radialGradient>
    <radialGradient id="glow-3" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{bg_glow_3}" />
      <stop offset="100%" stop-color="transparent" />
    </radialGradient>

    <!-- Filters -->
    <filter id="noise" x="0%" y="0%" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency="0.65" numOctaves="3" stitchTiles="stitch"/>
      <feColorMatrix type="matrix" values="1 0 0 0 0, 0 1 0 0 0, 0 0 1 0 0, 0 0 0 0.05 0" />
    </filter>

    <filter id="glass-blur" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="24" result="blur" />
      <feComposite in="SourceGraphic" in2="blur" operator="over" />
    </filter>

    <filter id="glow-filter" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="6" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>

    <clipPath id="canvas-clip">
      <rect width="1180" height="610" rx="24" />
    </clipPath>
    <clipPath id="left-panel-clip">
      <rect width="430" height="550" rx="20" />
    </clipPath>
    <clipPath id="right-panel-clip">
      <rect width="660" height="550" rx="20" />
    </clipPath>
  </defs>

  <!-- Main Background Container -->
  <g clip-path="url(#canvas-clip)">
    <!-- Base Background -->
    <rect width="1180" height="610" rx="24" fill="{bg_color}" />


    <!-- Particles -->
    <circle cx="200" cy="100" r="1.5" fill="{text_primary}" opacity="0.3">
      <animate attributeName="cy" values="100; 80; 100" dur="3s" repeatCount="indefinite" begin="0s" />
      <animate attributeName="opacity" values="0.1; 0.6; 0.1" dur="2s" repeatCount="indefinite" begin="0.0s" />
    </circle>
    <circle cx="290" cy="200" r="2" fill="{text_primary}" opacity="0.3">
      <animate attributeName="cy" values="200; 180; 200" dur="4s" repeatCount="indefinite" begin="1s" />
      <animate attributeName="opacity" values="0.1; 0.6; 0.1" dur="3s" repeatCount="indefinite" begin="0.5s" />
    </circle>
    <circle cx="380" cy="300" r="1.5" fill="{text_primary}" opacity="0.3">
      <animate attributeName="cy" values="300; 280; 300" dur="5s" repeatCount="indefinite" begin="0s" />
      <animate attributeName="opacity" values="0.1; 0.6; 0.1" dur="2s" repeatCount="indefinite" begin="1.0s" />
    </circle>
    <circle cx="470" cy="400" r="2" fill="{text_primary}" opacity="0.3">
      <animate attributeName="cy" values="400; 380; 400" dur="3s" repeatCount="indefinite" begin="1s" />
      <animate attributeName="opacity" values="0.1; 0.6; 0.1" dur="3s" repeatCount="indefinite" begin="1.5s" />
    </circle>
    <circle cx="560" cy="500" r="1.5" fill="{text_primary}" opacity="0.3">
      <animate attributeName="cy" values="500; 480; 500" dur="4s" repeatCount="indefinite" begin="0s" />
      <animate attributeName="opacity" values="0.1; 0.6; 0.1" dur="2s" repeatCount="indefinite" begin="2.0s" />
    </circle>
    <circle cx="650" cy="100" r="2" fill="{text_primary}" opacity="0.3">
      <animate attributeName="cy" values="100; 80; 100" dur="5s" repeatCount="indefinite" begin="1s" />
      <animate attributeName="opacity" values="0.1; 0.6; 0.1" dur="3s" repeatCount="indefinite" begin="2.5s" />
    </circle>
    <circle cx="740" cy="200" r="1.5" fill="{text_primary}" opacity="0.3">
      <animate attributeName="cy" values="200; 180; 200" dur="3s" repeatCount="indefinite" begin="0s" />
      <animate attributeName="opacity" values="0.1; 0.6; 0.1" dur="2s" repeatCount="indefinite" begin="3.0s" />
    </circle>
    <circle cx="830" cy="300" r="2" fill="{text_primary}" opacity="0.3">
      <animate attributeName="cy" values="300; 280; 300" dur="4s" repeatCount="indefinite" begin="1s" />
      <animate attributeName="opacity" values="0.1; 0.6; 0.1" dur="3s" repeatCount="indefinite" begin="3.5s" />
    </circle>
    <circle cx="920" cy="400" r="1.5" fill="{text_primary}" opacity="0.3">
      <animate attributeName="cy" values="400; 380; 400" dur="5s" repeatCount="indefinite" begin="0s" />
      <animate attributeName="opacity" values="0.1; 0.6; 0.1" dur="2s" repeatCount="indefinite" begin="4.0s" />
    </circle>
    <circle cx="1010" cy="500" r="2" fill="{text_primary}" opacity="0.3">
      <animate attributeName="cy" values="500; 480; 500" dur="3s" repeatCount="indefinite" begin="1s" />
      <animate attributeName="opacity" values="0.1; 0.6; 0.1" dur="3s" repeatCount="indefinite" begin="4.5s" />
    </circle>
    <!-- Animated Floating Gradients -->
    <circle cx="200" cy="150" r="400" fill="url(#glow-1)">
      <animate attributeName="cx" values="200; 300; 150; 200" dur="20s" repeatCount="indefinite" />
      <animate attributeName="cy" values="150; 250; 100; 150" dur="25s" repeatCount="indefinite" />
    </circle>
    <circle cx="900" cy="450" r="500" fill="url(#glow-2)">
      <animate attributeName="cx" values="900; 800; 950; 900" dur="22s" repeatCount="indefinite" />
      <animate attributeName="cy" values="450; 350; 500; 450" dur="18s" repeatCount="indefinite" />
    </circle>
    <circle cx="600" cy="300" r="300" fill="url(#glow-3)">
      <animate attributeName="cx" values="600; 700; 500; 600" dur="15s" repeatCount="indefinite" />
      <animate attributeName="cy" values="300; 400; 200; 300" dur="19s" repeatCount="indefinite" />
    </circle>

    <!-- Noise Texture Overlay -->
    <rect width="1180" height="610" rx="24" style="pointer-events:none;" filter="url(#noise)" opacity="0.4" />

    <!-- Scanline Effect -->
    <line x1="0" y1="0" x2="1180" y2="0" stroke="rgba(255,255,255,0.05)" stroke-width="2">
      <animate attributeName="y1" values="0; 610; 0" dur="8s" repeatCount="indefinite" />
      <animate attributeName="y2" values="0; 610; 0" dur="8s" repeatCount="indefinite" />
    </line>

    <!-- LEFT PANEL -->
    <g transform="translate(30, 30)">
      <rect width="430" height="550" rx="20" fill="{panel_bg_solid}" opacity="0.5" />
      <rect width="430" height="550" rx="20" fill="{panel_bg}" filter="url(#glass-blur)" />
      <rect width="430" height="550" rx="20" fill="none" stroke="url(#panel-border)" stroke-width="1.5" />

      <g clip-path="url(#left-panel-clip)">
        <g class="floating">
            {ascii_elements}
            <rect x="180" y="{y_start + len(detailed_ascii_art) * line_height + 20}" width="70" height="15" fill="url(#ascii-gradient)" class="cursor-blink" />
        </g>
      </g>
    </g>

    <!-- RIGHT PANEL -->
    <g transform="translate(490, 30)">
      <rect width="660" height="550" rx="20" fill="{panel_bg_solid}" opacity="0.5" />
      <rect width="660" height="550" rx="20" fill="{panel_bg}" filter="url(#glass-blur)" />
      <rect width="660" height="550" rx="20" fill="none" stroke="url(#panel-border)" stroke-width="1.5" />

      <g clip-path="url(#right-panel-clip)">

        <!-- Terminal Header / Greeting -->
        <g opacity="0">
            <text x="50" y="70" class="main-text" font-size="32" font-weight="700" fill="{text_primary}">Hi 👋</text>
            <text x="50" y="110" class="main-text" font-size="42" font-weight="800" fill="url(#accent-gradient)">I'm Saleheen Akhtar</text>
            <animate attributeName="opacity" values="0; 1" dur="1s" begin="0.5s" fill="freeze" />
            <animate attributeName="transform" type="translate" values="0,20; 0,0" dur="1s" begin="0.5s" fill="freeze" />
        </g>

        <!-- Typing Role Animation -->
        {typing_anim}
        <text x="50" y="140" class="code-text cursor-blink" font-size="20" font-weight="500" fill="{accent_2}">
            <animate attributeName="x" values="50; 280; 280; 50; 50" keyTimes="0; 0.375; 0.75; 0.875; 1" dur="4s" repeatCount="indefinite" />
            _
        </text>

        <!-- Personal Details -->
        {details_elements}

        <!-- Skills Section -->
        {skills_elements}

        <!-- Social Icons -->
        {socials_elements}

      </g>
    </g>
  </g>

  <rect width="1180" height="610" rx="24" fill="none" stroke="url(#panel-border)" stroke-width="1" />
</svg>
"""
    with open(f"{theme}.svg", "w") as f:
        f.write(svg)

generate_svg("dark")
generate_svg("light")
