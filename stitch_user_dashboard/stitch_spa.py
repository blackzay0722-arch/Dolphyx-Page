import os
import re

base_dir = r"c:\Users\Eduardo Pérez PM\Downloads\Dolphyx pages\stitch_user_dashboard"
output_file = r"c:\Users\Eduardo Pérez PM\Downloads\Dolphyx pages\index.html"

views = {}

def clean_inner_html(html_content, view_name):
    # Strip scripts
    html_content = re.sub(r"<script[^>]*>.*?</script>", "", html_content, flags=re.DOTALL)
    # Strip HTML, head, body tags
    html_content = re.sub(r"<!DOCTYPE html>", "", html_content, flags=re.IGNORECASE)
    html_content = re.sub(r"<html[^>]*>", "", html_content, flags=re.IGNORECASE)
    html_content = re.sub(r"</html>", "", html_content, flags=re.IGNORECASE)
    html_content = re.sub(r"<head[^>]*>.*?</head>", "", html_content, flags=re.IGNORECASE | re.DOTALL)
    html_content = re.sub(r"<body[^>]*>", "", html_content, flags=re.IGNORECASE)
    html_content = re.sub(r"</body>", "", html_content, flags=re.IGNORECASE)
    
    # 1. Marketing / Public views (we want the content within <main>)
    if view_name in ["landing", "about", "features", "pricing", "developer", "help", "templates"]:
        main_match = re.search(r"<main[^>]*>(.*?)</main>", html_content, re.IGNORECASE | re.DOTALL)
        if main_match:
            return main_match.group(1).strip()
        content = html_content
        content = re.sub(r"<nav[^>]*>.*?</nav>", "", content, flags=re.IGNORECASE | re.DOTALL)
        content = re.sub(r"<header[^>]*>.*?</header>", "", content, flags=re.IGNORECASE | re.DOTALL)
        content = re.sub(r"<footer[^>]*>.*?</footer", "", content, flags=re.IGNORECASE | re.DOTALL)
        return content.strip()
        
    # 2. Contact page
    elif view_name == "contact":
        section_match = re.search(r"(<section[^>]*>.*?</section>)", html_content, re.IGNORECASE | re.DOTALL)
        if section_match:
            return section_match.group(1).strip()
        return html_content.strip()
        
    # 3. Auth page (Login)
    elif view_name == "login":
        div_match = re.search(r"(<div class=\"w-full max-w-\[4[68]0px\].*?</div>)", html_content, re.IGNORECASE | re.DOTALL)
        if div_match:
            return div_match.group(1).strip()
        content = html_content
        content = re.sub(r"<footer[^>]*>.*?</footer", "", content, flags=re.IGNORECASE | re.DOTALL)
        return content.strip()
        
    # 4. App views
    elif view_name in ["dashboard", "exercises", "history", "settings", "admin", "analytics", "generator", "results", "tutor"]:
        if view_name == "tutor":
            main_match = re.search(r"<main[^>]*>(.*?)</main>", html_content, re.IGNORECASE | re.DOTALL)
            if main_match:
                main_content = main_match.group(1)
                main_content = re.sub(r"<header[^>]*>.*?</header>", "", main_content, flags=re.IGNORECASE | re.DOTALL)
                return main_content.strip()
            return html_content.strip()
            
        elif view_name == "analytics":
            main_match = re.search(r"<main[^>]*>(.*?)</main>", html_content, re.IGNORECASE | re.DOTALL)
            if main_match:
                main_content = main_match.group(1)
                main_content = re.sub(r"<header[^>]*>.*?</header>", "", main_content, flags=re.IGNORECASE | re.DOTALL)
                return main_content.strip()
            return html_content.strip()
            
        elif view_name in ["generator", "results"]:
            main_match = re.search(r"<main[^>]*>(.*?)</main>", html_content, re.IGNORECASE | re.DOTALL)
            if main_match:
                main_content = main_match.group(1)
                main_content = re.sub(r"<header[^>]*>.*?</header>", "", main_content, flags=re.IGNORECASE | re.DOTALL)
                return main_content.strip()
            return html_content.strip()
            
        else:
            main_match = re.search(r"<main[^>]*>(.*?)</main>", html_content, re.IGNORECASE | re.DOTALL)
            if main_match:
                main_content = main_match.group(1)
                main_content = re.sub(r"<header[^>]*>.*?</header>", "", main_content, flags=re.IGNORECASE | re.DOTALL)
                return main_content.strip()
            return html_content.strip()

    return html_content.strip()

view_paths = {
    "landing": "dolphyx_landing_page",
    "features": "features_products",
    "pricing": "subscription_plans_page",
    "about": "about_dolphyx",
    "contact": "contact_us",
    "help": "help_center",
    "developer": "developer_portal",
    "login": "user_authentication_screen_1",
    "dashboard": "user_dashboard_4",
    "exercises": "user_dashboard_3",
    "generator": "exercise_generator_tool",
    "results": "generated_results_view",
    "tutor": "ai_tutor_chat",
    "analytics": "progress_analytics",
    "history": "user_dashboard_1",
    "settings": "user_dashboard_2",
    "templates": "community_templates",
    "admin": "admin_insights_dashboard"
}

for view_name, folder in view_paths.items():
    p = os.path.join(base_dir, folder, "code.html")
    if os.path.exists(p):
        with open(p, "r", encoding="utf-8") as f:
            html = f.read()
        cleaned = clean_inner_html(html, view_name)
        views[view_name] = cleaned
    else:
        print(f"WARNING: {p} not found!")

# Now build the full HTML template!
html_template = """<!DOCTYPE html>
<html class="light" lang="es">
<head>
    <meta charset="utf-8"/>
    <meta content="width=device-width, initial-scale=1.0" name="viewport"/>
    <title>Dolphyx — Aprende más. Estudia inteligente.</title>
    
    <!-- Fonts & Icons -->
    <link href="https://fonts.googleapis.com" rel="preconnect"/>
    <link crossorigin="" href="https://fonts.gstatic.com" rel="preconnect"/>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;900&amp;family=League+Spartan:wght@400;500;600;700;800;900&amp;display=swap" rel="stylesheet"/>
    <link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
    
    <!-- Tailwind CSS CDN -->
    <script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
    
    <script id="tailwind-config">
      tailwind.config = {
        darkMode: "class",
        theme: {
          extend: {
            colors: {
              "primary": "#136dec",
              "primary-hover": "#0f5bbd",
              "background-light": "#f6f7f8",
              "background-dark": "#101822",
              "card-light": "#ffffff",
              "card-dark": "#1d1d1f",
              "text-primary-light": "#1d1d1f",
              "text-secondary-light": "#86868b",
              "text-primary-dark": "#f5f5f7",
              "text-secondary-dark": "#a1a1a6",
              "surface-light": "#ffffff",
              "surface-dark": "#1e293b",
              "subtle-border": "#e5e5e5",
              
              // MD3-style colors from academic and chat designs
              "on-secondary-fixed": "#1a1b1f",
              "on-secondary-container": "#626267",
              "on-primary-container": "#fbf9ff",
              "tertiary-container": "#c44e00",
              "surface-tint": "#0059c7",
              "on-primary-fixed-variant": "#004299",
              "on-secondary-fixed-variant": "#46464b",
              "on-error-container": "#93000a",
              "primary-fixed": "#d9e2ff",
              "on-surface": "#191b23",
              "on-secondary": "#ffffff",
              "tertiary-fixed-dim": "#ffb695",
              "surface-container-low": "#f2f3fe",
              "tertiary": "#9c3d00",
              "secondary": "#5e5e63",
              "on-surface-variant": "#424754",
              "error-container": "#ffdad6",
              "secondary-fixed-dim": "#c7c6cb",
              "primary-container": "#136dec",
              "outline": "#727786",
              "on-tertiary-fixed": "#351000",
              "on-tertiary": "#ffffff",
              "surface-container-highest": "#e1e2ed",
              "error": "#ba1a1a",
              "surface-container": "#ecedf8",
              "secondary-container": "#e0dfe4",
              "on-tertiary-fixed-variant": "#7c2e00",
              "secondary-fixed": "#e3e2e7",
              "tertiary-fixed": "#ffdbcc",
              "on-primary-fixed": "#001944",
              "surface-variant": "#e1e2ed",
              "inverse-on-surface": "#eff0fb",
              "background": "#faf8ff",
              "surface-container-lowest": "#ffffff",
              "surface-bright": "#faf8ff",
              "surface": "#faf8ff",
              "on-tertiary-container": "#fff9f8",
              "surface-container-high": "#e6e7f2",
              "on-primary": "#ffffff",
              "outline-variant": "#c2c6d7",
              "on-background": "#191b23",
              "inverse-surface": "#2e3038",
              "surface-dim": "#d8d9e4",
              "on-error": "#ffffff",
              "inverse-primary": "#afc6ff",
              "primary-fixed-dim": "#afc6ff"
            },
            borderRadius: {
              "DEFAULT": "1rem",
              "lg": "2rem",
              "xl": "3rem",
              "full": "9999px",
              "2xl": "1.5rem",
              "3xl": "2rem"
            },
            boxShadow: {
              "apple": "0 4px 6px -1px rgba(0, 0, 0, 0.02), 0 2px 4px -1px rgba(0, 0, 0, 0.02), 0 10px 15px -3px rgba(0, 0, 0, 0.04)",
              "apple-hover": "0 10px 25px -5px rgba(0, 0, 0, 0.05), 0 8px 10px -6px rgba(0, 0, 0, 0.01)",
              "glow": "0 0 20px -5px rgba(19, 109, 236, 0.3)",
              "soft": "0 2px 8px rgba(0, 0, 0, 0.04), 0 8px 24px rgba(0, 0, 0, 0.04)",
              "float": "0 12px 24px -6px rgba(0, 0, 0, 0.12), 0 4px 8px -4px rgba(0, 0, 0, 0.08)",
              "card": "0 1px 3px rgba(0,0,0,0.05), 0 10px 15px -5px rgba(0,0,0,0.02)"
            },
            fontFamily: {
              "sans": ["Inter", "sans-serif"],
              "display": ["Inter", "sans-serif"],
              "body": ["Inter", "sans-serif"],
              "display-2xl": ["League Spartan", "sans-serif"],
              "display-xl": ["League Spartan", "sans-serif"],
              "headline-lg": ["League Spartan", "sans-serif"],
              "body-xl": ["League Spartan", "sans-serif"],
              "body-md": ["League Spartan", "sans-serif"],
              "label-sm": ["League Spartan", "sans-serif"]
            }
          }
        }
      }
    </script>
    
    <style type="text/tailwindcss">
        body {
            font-family: 'Inter', sans-serif;
            -webkit-font-smoothing: antialiased;
            -moz-osx-font-smoothing: grayscale;
        }
        
        .glass-nav {
            background-color: rgba(251, 251, 253, 0.8);
            backdrop-filter: saturate(180%) blur(20px);
            -webkit-backdrop-filter: saturate(180%) blur(20px);
        }
        .dark .glass-nav {
            background-color: rgba(16, 24, 34, 0.8);
        }
        
        /* Scrollbars */
        ::-webkit-scrollbar {
            width: 8px;
            height: 8px;
        }
        ::-webkit-scrollbar-track {
            background: transparent;
        }
        ::-webkit-scrollbar-thumb {
            background: #d1d1d6;
            border-radius: 4px;
        }
        .dark ::-webkit-scrollbar-thumb {
            background: #424245;
        }
        
        .perspective-lg {
            perspective: 2000px;
        }
        .preserve-3d {
            transform-style: preserve-3d;
        }
        .mockup-shadow {
            box-shadow: 0 50px 100px -20px rgba(0,0,0,0.05), 0 30px 60px -30px rgba(0,0,0,0.05);
        }
        .mockup-shadow-lg {
            box-shadow: 0 60px 120px -10px rgba(0,0,0,0.1), 0 40px 80px -20px rgba(0,0,0,0.1);
        }
        .dark .mockup-shadow {
            box-shadow: 0 50px 100px -20px rgba(0,0,0,0.4), 0 30px 60px -30px rgba(0,0,0,0.4);
        }
        .dark .mockup-shadow-lg {
            box-shadow: 0 60px 120px -10px rgba(0,0,0,0.5), 0 40px 80px -20px rgba(0,0,0,0.5);
        }
        
        /* Directives for standard elements */
        .apple-input {
            transition: all 0.2s ease;
        }
        .apple-input:focus {
            box-shadow: 0 0 0 4px rgba(19, 109, 236, 0.15);
        }
        
        /* Settings View Classes */
        .apple-toggle {
            @apply relative inline-flex h-6 w-11 items-center rounded-full transition-colors focus:outline-none;
        }
        .apple-toggle-dot {
            @apply inline-block h-5 w-5 transform rounded-full bg-white transition-transform duration-200;
        }
        .settings-nav-item {
            @apply flex items-center gap-3 px-3 py-2 rounded-lg text-sm font-medium transition-all;
        }
        .settings-nav-item.active {
            @apply bg-primary/10 text-primary;
        }
        .settings-nav-item:not(.active) {
            @apply text-gray-600 dark:text-gray-400 hover:bg-gray-100 dark:hover:bg-gray-800;
        }
        .settings-section {
            @apply bg-white dark:bg-[#1c242e] rounded-xl border border-subtle-border dark:border-gray-800 overflow-hidden mb-8;
        }
        .settings-row {
            @apply flex items-center justify-between p-4 border-b border-subtle-border dark:border-gray-800 last:border-b-0;
        }
        .apple-input-field {
            @apply bg-gray-50 dark:bg-black/20 border border-gray-200 dark:border-gray-700 rounded-lg px-3 py-1.5 text-sm focus:ring-2 focus:ring-primary/20 focus:border-primary outline-none transition-all;
        }
        
        /* View Container transitions */
        .view-section {
            transition: opacity 0.3s ease, transform 0.3s ease;
        }
        .view-section.hidden-animation {
            opacity: 0;
            transform: translateY(10px);
            pointer-events: none;
        }
        
        .no-scrollbar::-webkit-scrollbar {
            display: none;
        }
        
        /* Extra custom utility styles */
        .gradient-bg {
            background: radial-gradient(circle at 50% 50%, rgba(19, 109, 236, 0.05) 0%, transparent 50%);
        }
    </style>
</head>
<body class="bg-background-light dark:bg-background-dark text-text-primary-light dark:text-text-primary-dark min-h-screen flex flex-col font-display antialiased transition-colors duration-300">

    <!-- ========================================== -->
    <!-- PUBLIC HEADER (Top Navbar) -->
    <!-- ========================================== -->
    <nav id="public-navbar" class="fixed top-0 left-0 right-0 z-50 w-full border-b border-gray-200/50 dark:border-gray-800/50 glass-nav transition-all duration-300 hidden">
        <div class="max-w-[980px] mx-auto px-4 sm:px-6 h-12 flex items-center justify-between">
            <a href="#landing" class="flex items-center gap-2 cursor-pointer transition-opacity hover:opacity-80">
                <div class="text-primary">
                    <span class="material-symbols-outlined text-[24px]" style="font-variation-settings: 'FILL' 1;">school</span>
                </div>
                <span class="font-bold text-lg tracking-tight text-text-primary-light dark:text-text-primary-dark">Dolphyx</span>
            </a>
            <div class="hidden md:flex items-center gap-8">
                <a class="text-xs text-text-primary-light/80 dark:text-text-primary-dark/80 hover:text-primary dark:hover:text-primary transition-colors font-medium" href="#features">Features</a>
                <a class="text-xs text-text-primary-light/80 dark:text-text-primary-dark/80 hover:text-primary dark:hover:text-primary transition-colors font-medium" href="#pricing">Pricing</a>
                <a class="text-xs text-text-primary-light/80 dark:text-text-primary-dark/80 hover:text-primary dark:hover:text-primary transition-colors font-medium" href="#about">About</a>
                <a class="text-xs text-text-primary-light/80 dark:text-text-primary-dark/80 hover:text-primary dark:hover:text-primary transition-colors font-medium" href="#developer">Developers</a>
                <a class="text-xs text-text-primary-light/80 dark:text-text-primary-dark/80 hover:text-primary dark:hover:text-primary transition-colors font-medium" href="#contact">Contact</a>
                <a class="text-xs text-text-primary-light/80 dark:text-text-primary-dark/80 hover:text-primary dark:hover:text-primary transition-colors font-medium" href="#help">Help</a>
            </div>
            <div class="flex items-center gap-3">
                <!-- Theme toggle button (public) -->
                <button class="theme-toggle-btn p-1.5 rounded-full text-gray-500 hover:bg-gray-100 dark:text-gray-400 dark:hover:bg-gray-800 transition-colors">
                    <span class="material-symbols-outlined text-[20px]">dark_mode</span>
                </button>
                <a href="#login" class="bg-primary hover:bg-primary/90 text-white text-xs font-medium px-4 py-1.5 rounded-full transition-all active:scale-95">
                    Sign In
                </a>
            </div>
        </div>
    </nav>

    <!-- ========================================== -->
    <!-- APP SIDEBAR (Left Sidebar) -->
    <!-- ========================================== -->
    <aside id="app-sidebar" class="hidden flex-col w-64 h-screen border-r border-subtle-border dark:border-[#2a3441] bg-surface-light/80 dark:bg-surface-dark/80 backdrop-blur-md fixed top-0 left-0 z-50 transition-all duration-300">
        <!-- Logo Area -->
        <div class="p-6 flex items-center gap-3">
            <div class="h-10 w-10 rounded-xl bg-gradient-to-br from-primary to-blue-400 flex items-center justify-center text-white shadow-lg shadow-blue-500/20">
                <span class="material-symbols-outlined !text-[24px]" style="font-variation-settings: 'FILL' 1;">school</span>
            </div>
            <div>
                <h1 class="text-lg font-bold tracking-tight text-text-primary-light dark:text-white">Dolphyx</h1>
                <p class="text-xs text-gray-500 dark:text-gray-400 font-medium">AI Studies</p>
            </div>
        </div>
        <!-- Navigation Links -->
        <nav class="flex-grow px-3 py-4 flex flex-col gap-1 overflow-y-auto">
            <div class="px-3 mb-2 text-xs font-semibold text-gray-400 uppercase tracking-wider">Estudiante</div>
            <a id="nav-dashboard" class="sidebar-link flex items-center gap-3 px-3 py-2 rounded-lg text-gray-600 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-800 transition-colors font-medium" href="#dashboard">
                <span class="material-symbols-outlined !text-[20px]">dashboard</span>
                <span>Dashboard</span>
            </a>
            <a id="nav-exercises" class="sidebar-link flex items-center gap-3 px-3 py-2 rounded-lg text-gray-600 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-800 transition-colors font-medium" href="#exercises">
                <span class="material-symbols-outlined !text-[20px]">menu_book</span>
                <span>Mis Prácticas</span>
            </a>
            <a id="nav-generator" class="sidebar-link flex items-center gap-3 px-3 py-2 rounded-lg text-gray-600 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-800 transition-colors font-medium" href="#generator">
                <span class="material-symbols-outlined !text-[20px]">magic_button</span>
                <span>Generador IA</span>
            </a>
            <a id="nav-tutor" class="sidebar-link flex items-center gap-3 px-3 py-2 rounded-lg text-gray-600 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-800 transition-colors font-medium" href="#tutor">
                <span class="material-symbols-outlined !text-[20px]">smart_toy</span>
                <span>Chat Tutor IA</span>
            </a>
            <a id="nav-history" class="sidebar-link flex items-center gap-3 px-3 py-2 rounded-lg text-gray-600 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-800 transition-colors font-medium" href="#history">
                <span class="material-symbols-outlined !text-[20px]">history</span>
                <span>Historial</span>
            </a>
            <a id="nav-analytics" class="sidebar-link flex items-center gap-3 px-3 py-2 rounded-lg text-gray-600 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-800 transition-colors font-medium" href="#analytics">
                <span class="material-symbols-outlined !text-[20px]">analytics</span>
                <span>Rendimiento</span>
            </a>
            
            <div class="px-3 mt-4 mb-2 text-xs font-semibold text-gray-400 uppercase tracking-wider">Comunidad & Admin</div>
            <a id="nav-templates" class="sidebar-link flex items-center gap-3 px-3 py-2 rounded-lg text-gray-600 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-800 transition-colors font-medium" href="#templates">
                <span class="material-symbols-outlined !text-[20px]">hub</span>
                <span>Plantillas</span>
            </a>
            <a id="nav-admin" class="sidebar-link flex items-center gap-3 px-3 py-2 rounded-lg text-gray-600 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-800 transition-colors font-medium" href="#admin">
                <span class="material-symbols-outlined !text-[20px]">admin_panel_settings</span>
                <span>Panel de Admin</span>
            </a>
            <a id="nav-settings" class="sidebar-link flex items-center gap-3 px-3 py-2 rounded-lg text-gray-600 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-800 transition-colors font-medium" href="#settings">
                <span class="material-symbols-outlined !text-[20px]">settings</span>
                <span>Configuración</span>
            </a>
        </nav>
        
        <!-- User Profile Area -->
        <div class="p-4 border-t border-subtle-border dark:border-[#2a3441]">
            <div class="flex items-center gap-3 p-2 rounded-xl hover:bg-gray-100 dark:hover:bg-gray-800 cursor-pointer transition-colors" onclick="window.location.hash='#settings'">
                <div class="h-10 w-10 rounded-full bg-gray-200 dark:bg-gray-700 overflow-hidden border border-white dark:border-gray-600 shadow-sm">
                    <img alt="User Profile" class="h-full w-full object-cover" src="https://lh3.googleusercontent.com/aida-public/AB6AXuAkudmX9x9l1sULAJjbLUXmm4wCJVD5wE5UDrUrcb4sT_n7lm9SgQzA5NGZrXePWPz7sOev7tIm96vmbeVZL12IqR2JJJGRZURRaHHvPxzdKo_xyDqi7Wb-IvHIXDnUiqcG2BWY-DJHQS84nPXWut4vrH01JM2hAhEYJU8Ju-VphMsVhvXXIzk_fTXC13rb4-j9Q0MrrUUofYFnLtxiDlMqKvyMTUeJnSzx2zKmxM98EmMKvPS2uakAa_GfIME8IzpC6d4M7K1hDU4"/>
                </div>
                <div class="flex-grow min-w-0">
                    <p class="text-sm font-semibold text-text-primary-light dark:text-white truncate">Alex Morgan</p>
                    <p class="text-xs text-gray-500 dark:text-gray-400 truncate">alex.m@dolphyx.ai</p>
                </div>
                <a href="#landing" class="material-symbols-outlined text-gray-400 hover:text-red-500 transition-colors !text-[20px]" title="Cerrar sesión">logout</a>
            </div>
        </div>
    </aside>

    <!-- ========================================== -->
    <!-- APP HEADER & MAIN SECTION -->
    <!-- ========================================== -->
    <div id="app-layout-wrapper" class="flex-grow flex flex-col md:pl-64 hidden transition-all duration-300">
        <!-- Global App Header -->
        <header class="sticky top-0 z-40 bg-background-light/80 dark:bg-background-dark/80 backdrop-blur-xl border-b border-gray-200/40 dark:border-[#2a3441] px-8 py-5 flex items-center justify-between">
            <div class="flex items-center gap-3">
                <button id="mobile-sidebar-toggle" class="md:hidden p-2 rounded-lg text-gray-600 hover:bg-gray-200 dark:text-gray-300 dark:hover:bg-gray-700 transition-colors">
                    <span class="material-symbols-outlined">menu</span>
                </button>
                <h2 id="app-view-title" class="text-2xl font-bold tracking-tight text-text-primary-light dark:text-white">Dashboard</h2>
            </div>
            
            <div class="flex items-center gap-4">
                <!-- Search bar in header -->
                <div class="relative hidden sm:block">
                    <span class="absolute left-3 top-1/2 -translate-y-1/2 text-gray-400 material-symbols-outlined !text-[18px]">search</span>
                    <input class="pl-10 pr-4 py-2 w-64 bg-white dark:bg-[#1c242e] border border-gray-200/50 dark:border-gray-800 rounded-lg text-sm shadow-sm apple-input focus:ring-0 text-text-primary-light dark:text-white placeholder-gray-400" placeholder="Buscar prácticas, temas..." type="text"/>
                </div>
                <!-- Theme toggle button (app) -->
                <button class="theme-toggle-btn p-2 rounded-full bg-white dark:bg-[#1c242e] text-gray-600 dark:text-gray-300 shadow-sm hover:bg-gray-50 dark:hover:bg-gray-800 transition-colors">
                    <span class="material-symbols-outlined !text-[20px]">dark_mode</span>
                </button>
                <!-- Notifications -->
                <button class="p-2 rounded-full bg-white dark:bg-[#1c242e] text-gray-600 dark:text-gray-300 shadow-sm hover:bg-gray-50 dark:hover:bg-gray-800 transition-colors relative">
                    <span class="material-symbols-outlined !text-[20px]">notifications</span>
                    <span class="absolute top-2 right-2 h-2 w-2 bg-red-500 rounded-full border-2 border-white dark:border-[#1c242e]"></span>
                </button>
            </div>
        </header>

        <!-- Main View Container for App Views -->
        <main class="flex-grow overflow-y-auto">
            <div id="app-views-container" class="w-full">
                <!-- App views injected here -->
            </div>
        </main>
    </div>

    <!-- ========================================== -->
    <!-- PUBLIC / AUTH VIEW CONTAINER -->
    <!-- ========================================== -->
    <div id="public-views-wrapper" class="flex-grow flex flex-col">
        <!-- Public/Auth views injected here -->
        <div id="public-views-container" class="flex-grow"></div>
        
        <!-- Global Public Footer -->
        <footer id="public-footer" class="border-t border-gray-200/80 dark:border-gray-800/80 bg-white dark:bg-black/30 py-12 px-6 hidden">
            <div class="max-w-[980px] mx-auto grid grid-cols-2 md:grid-cols-4 gap-8">
                <div>
                    <h3 class="text-xs font-semibold uppercase tracking-wider text-gray-400 mb-4">Producto</h3>
                    <ul class="space-y-2">
                        <li><a href="#features" class="text-xs text-text-secondary-light dark:text-text-secondary-dark hover:text-primary transition-colors">Características</a></li>
                        <li><a href="#pricing" class="text-xs text-text-secondary-light dark:text-text-secondary-dark hover:text-primary transition-colors">Precios</a></li>
                        <li><a href="#templates" class="text-xs text-text-secondary-light dark:text-text-secondary-dark hover:text-primary transition-colors">Plantillas</a></li>
                    </ul>
                </div>
                <div>
                    <h3 class="text-xs font-semibold uppercase tracking-wider text-gray-400 mb-4">Compañía</h3>
                    <ul class="space-y-2">
                        <li><a href="#about" class="text-xs text-text-secondary-light dark:text-text-secondary-dark hover:text-primary transition-colors">Sobre Nosotros</a></li>
                        <li><a href="#contact" class="text-xs text-text-secondary-light dark:text-text-secondary-dark hover:text-primary transition-colors">Contacto</a></li>
                    </ul>
                </div>
                <div>
                    <h3 class="text-xs font-semibold uppercase tracking-wider text-gray-400 mb-4">Recursos</h3>
                    <ul class="space-y-2">
                        <li><a href="#help" class="text-xs text-text-secondary-light dark:text-text-secondary-dark hover:text-primary transition-colors">Ayuda & Soporte</a></li>
                        <li><a href="#developer" class="text-xs text-text-secondary-light dark:text-text-secondary-dark hover:text-primary transition-colors">Desarrolladores</a></li>
                    </ul>
                </div>
                <div>
                    <h3 class="text-xs font-semibold uppercase tracking-wider text-gray-400 mb-4">Dolphyx</h3>
                    <p class="text-xs text-text-secondary-light dark:text-text-secondary-dark leading-relaxed">
                        Aprende más. Estudia inteligente. Diseñado en Panamá por Antigravity.
                    </p>
                    <p class="text-[10px] text-gray-400 mt-4">&copy; 2026 Dolphyx. Todos los derechos reservados.</p>
                </div>
            </div>
        </footer>
    </div>

    <!-- ========================================== -->
    <!-- VIEW SECTIONS DEFINITIONS -->
    <!-- ========================================== -->
    <div id="views-store" class="hidden">
        <!-- We store all HTML template views here -->
        
        <!-- Public: Landing -->
        <div id="store-landing">
            __LANDING_VIEW__
        </div>
        
        <!-- Public: Features -->
        <div id="store-features">
            __FEATURES_VIEW__
        </div>
        
        <!-- Public: Pricing -->
        <div id="store-pricing">
            __PRICING_VIEW__
        </div>
        
        <!-- Public: About -->
        <div id="store-about">
            __ABOUT_VIEW__
        </div>
        
        <!-- Public: Contact -->
        <div id="store-contact">
            __CONTACT_VIEW__
        </div>
        
        <!-- Public: Help -->
        <div id="store-help">
            __HELP_VIEW__
        </div>
        
        <!-- Public: Developer -->
        <div id="store-developer">
            __DEVELOPER_VIEW__
        </div>
        
        <!-- Auth: Login -->
        <div id="store-login">
            <div class="w-full max-w-[460px] px-6 py-12 mx-auto bg-white dark:bg-[#1c242e] rounded-3xl border border-gray-200/50 dark:border-gray-800/80 shadow-soft animate-fade-in">
                <div class="mb-10 text-center">
                    <div class="mx-auto flex h-16 w-16 items-center justify-center rounded-2xl bg-primary text-white shadow-lg shadow-blue-500/20">
                        <span class="material-symbols-outlined text-[32px]" style="font-variation-settings: 'FILL' 1;">school</span>
                    </div>
                    <h2 class="mt-6 text-3xl font-bold tracking-tight text-text-primary-light dark:text-white">Iniciar Sesión</h2>
                    <p class="mt-2 text-sm text-text-secondary-light dark:text-text-secondary-dark">
                        Accede a tu tutor de estudio inteligente
                    </p>
                </div>
                <form class="space-y-6" onsubmit="event.preventDefault(); window.location.hash='#dashboard';">
                    <div>
                        <label for="email" class="block text-sm font-semibold text-text-primary-light dark:text-gray-300">Correo Electrónico</label>
                        <input id="email" type="email" required class="mt-1 block w-full rounded-xl border border-gray-200 dark:border-gray-800 bg-gray-50 dark:bg-black/20 px-4 py-3 text-sm focus:ring-2 focus:ring-primary/20 focus:border-primary outline-none transition-all dark:text-white" placeholder="ejemplo@correo.com"/>
                    </div>
                    <div>
                        <div class="flex items-center justify-between">
                            <label for="password" class="block text-sm font-semibold text-text-primary-light dark:text-gray-300">Contraseña</label>
                            <a href="#" class="text-xs text-primary hover:underline font-medium">¿Olvidaste tu contraseña?</a>
                        </div>
                        <input id="password" type="password" required class="mt-1 block w-full rounded-xl border border-gray-200 dark:border-gray-800 bg-gray-50 dark:bg-black/20 px-4 py-3 text-sm focus:ring-2 focus:ring-primary/20 focus:border-primary outline-none transition-all dark:text-white" placeholder="••••••••"/>
                    </div>
                    <div class="flex items-center">
                        <input id="remember-me" type="checkbox" class="h-4 w-4 rounded border-gray-300 text-primary focus:ring-primary/20"/>
                        <label for="remember-me" class="ml-2 block text-xs text-text-secondary-light dark:text-text-secondary-dark">Recordarme en este dispositivo</label>
                    </div>
                    <button type="submit" class="w-full bg-primary hover:bg-primary-hover text-white rounded-xl py-3 font-semibold text-sm transition-all hover:scale-[1.02] active:scale-95 flex items-center justify-center gap-2 shadow-md">
                        <span>Entrar</span>
                        <span class="material-symbols-outlined text-[18px]">login</span>
                    </button>
                </form>
                
                <div class="relative my-8">
                    <div class="absolute inset-0 flex items-center"><div class="w-full border-t border-gray-200 dark:border-gray-800"></div></div>
                    <div class="relative flex justify-center text-xs uppercase"><span class="bg-white dark:bg-[#1c242e] px-2 text-gray-400">O continuar con</span></div>
                </div>
                
                <div class="grid grid-cols-2 gap-4">
                    <button onclick="window.location.hash='#dashboard';" class="flex w-full items-center justify-center gap-2 rounded-xl border border-gray-200/50 dark:border-gray-800 bg-gray-50/50 dark:bg-[#151d27] py-2.5 text-xs font-medium hover:bg-gray-100 dark:hover:bg-gray-800 transition-colors">
                        <svg class="h-4 w-4" viewBox="0 0 24 24"><path fill="#EA4335" d="M12 5.04c1.66 0 3.2.57 4.38 1.69l3.27-3.27C17.68 1.54 14.98 1 12 1 7.35 1 3.37 3.65 1.39 7.56l3.85 2.99c.9-2.69 3.42-4.51 6.76-4.51z"/><path fill="#4285F4" d="M23.49 12.27c0-.81-.07-1.59-.2-2.36H12v4.51h6.46c-.28 1.48-1.12 2.73-2.38 3.58l3.68 2.85c2.15-1.98 3.39-4.89 3.39-8.58z"/><path fill="#FBBC05" d="M5.24 10.55c-.23-.69-.36-1.42-.36-2.18s.13-1.49.36-2.18L1.39 7.18C.5 8.98 0 10.97 0 13s.5 4.02 1.39 5.82l3.85-3.27c-.23-.69-.36-1.42-.36-2.18z"/><path fill="#34A853" d="M12 23c3.24 0 5.97-1.07 7.96-2.92l-3.68-2.85c-1.02.68-2.33 1.09-3.95 1.09-3.34 0-6.17-2.16-7.18-5.11l-3.85 2.99C3.37 20.35 7.35 23 12 23z"/></svg>
                        <span>Google</span>
                    </button>
                    <button onclick="window.location.hash='#dashboard';" class="flex w-full items-center justify-center gap-2 rounded-xl border border-gray-200/50 dark:border-gray-800 bg-gray-50/50 dark:bg-[#151d27] py-2.5 text-xs font-medium hover:bg-gray-100 dark:hover:bg-gray-800 transition-colors">
                        <svg class="h-4 w-4 fill-current text-[#1d1d1f] dark:text-white" viewBox="0 0 24 24"><path d="M18.71 19.5c-.83 1.24-1.71 2.45-3.05 2.47-1.34.03-1.77-.79-3.29-.79-1.53 0-2 .77-3.27.82-1.31.05-2.3-1.32-3.14-2.53C4.25 17 2.94 12.45 4.7 9.39c.87-1.52 2.43-2.48 4.12-2.51 1.28-.02 2.5.87 3.29.87.78 0 2.26-1.07 3.81-.91.65.03 2.47.26 3.64 1.98-.09.06-2.17 1.28-2.15 3.81.03 3.02 2.65 4.03 2.68 4.04-.03.07-.42 1.44-1.38 2.83M15.97 4.17c.66-.81 1.11-1.93.99-3.06-1 .04-2.18.67-2.9 1.49-.66.75-1.24 1.88-1.08 3 .99.08 2.13-.56 2.99-1.43z"/></svg>
                        <span>Apple</span>
                    </button>
                </div>
            </div>
        </div>
        
        <!-- App: Dashboard -->
        <div id="store-dashboard">
            __DASHBOARD_VIEW__
        </div>
        
        <!-- App: Exercises -->
        <div id="store-exercises">
            __EXERCISES_VIEW__
        </div>
        
        <!-- App: Generator -->
        <div id="store-generator">
            __GENERATOR_VIEW__
        </div>
        
        <!-- App: Results -->
        <div id="store-results">
            __RESULTS_VIEW__
        </div>
        
        <!-- App: Tutor -->
        <div id="store-tutor">
            __TUTOR_VIEW__
        </div>
        
        <!-- App: History -->
        <div id="store-history">
            __HISTORY_VIEW__
        </div>
        
        <!-- App: Analytics -->
        <div id="store-analytics">
            __ANALYTICS_VIEW__
        </div>
        
        <!-- App: Settings -->
        <div id="store-settings">
            __SETTINGS_VIEW__
        </div>
        
        <!-- App: Templates -->
        <div id="store-templates">
            __TEMPLATES_VIEW__
        </div>
        
        <!-- App: Admin -->
        <div id="store-admin">
            __ADMIN_VIEW__
        </div>
    </div>

    <!-- ========================================== -->
    <!-- JAVASCRIPT ROUTER & CONTROLLER -->
    <!-- ========================================== -->
    <script>
        // Router State
        const PUBLIC_ROUTES = ["landing", "features", "pricing", "about", "contact", "help", "developer"];
        const APP_ROUTES = ["dashboard", "exercises", "generator", "results", "tutor", "analytics", "history", "settings", "templates", "admin"];
        const AUTH_ROUTES = ["login"];
        
        let currentRoute = "";
        
        // Navigation Handler
        function navigate() {
            let hash = window.location.hash.substring(1) || "landing";
            
            // Clean hash (if query params are appended)
            hash = hash.split("?")[0];
            
            if (!PUBLIC_ROUTES.includes(hash) && !APP_ROUTES.includes(hash) && !AUTH_ROUTES.includes(hash)) {
                hash = "landing";
            }
            
            currentRoute = hash;
            
            // 1. Setup Layout Visibilities
            if (PUBLIC_ROUTES.includes(hash)) {
                // Public mode
                document.getElementById("public-navbar").classList.remove("hidden");
                document.getElementById("public-footer").classList.remove("hidden");
                document.getElementById("public-views-wrapper").classList.remove("hidden");
                
                document.getElementById("app-sidebar").classList.add("hidden");
                document.getElementById("app-sidebar").classList.remove("flex");
                document.getElementById("app-layout-wrapper").classList.add("hidden");
                
                // Set the active view content in public container
                const container = document.getElementById("public-views-container");
                const storeEl = document.getElementById("store-" + hash);
                container.innerHTML = storeEl.innerHTML;
                
            } else if (AUTH_ROUTES.includes(hash)) {
                // Auth mode
                document.getElementById("public-navbar").classList.add("hidden");
                document.getElementById("public-footer").classList.add("hidden");
                document.getElementById("public-views-wrapper").classList.remove("hidden");
                
                document.getElementById("app-sidebar").classList.add("hidden");
                document.getElementById("app-sidebar").classList.remove("flex");
                document.getElementById("app-layout-wrapper").classList.add("hidden");
                
                // Set the active view content in public container (login sits inside it)
                const container = document.getElementById("public-views-container");
                const storeEl = document.getElementById("store-" + hash);
                container.innerHTML = `<div class="min-h-screen flex items-center justify-center bg-background-light dark:bg-background-dark py-12 px-4 sm:px-6 lg:px-8">` + storeEl.innerHTML + `</div>`;
                
            } else if (APP_ROUTES.includes(hash)) {
                // App mode
                document.getElementById("public-navbar").classList.add("hidden");
                document.getElementById("public-footer").classList.add("hidden");
                document.getElementById("public-views-wrapper").classList.add("hidden");
                
                document.getElementById("app-sidebar").classList.remove("hidden");
                document.getElementById("app-sidebar").classList.add("flex");
                document.getElementById("app-layout-wrapper").classList.remove("hidden");
                
                // Update Title
                let titleText = hash.charAt(0).toUpperCase() + hash.slice(1);
                if (hash === "exercises") titleText = "Mis Prácticas";
                if (hash === "generator") titleText = "Generador IA";
                if (hash === "results") titleText = "Resultados Práctica";
                if (hash === "tutor") titleText = "Chat Tutor IA";
                if (hash === "history") titleText = "Historial";
                if (hash === "analytics") titleText = "Mi Rendimiento";
                if (hash === "templates") titleText = "Plantillas Académicas";
                if (hash === "admin") titleText = "Panel de Administrador";
                if (hash === "settings") titleText = "Configuración";
                
                document.getElementById("app-view-title").innerText = titleText;
                
                // Set the active view content in app container
                const container = document.getElementById("app-views-container");
                const storeEl = document.getElementById("store-" + hash);
                container.innerHTML = storeEl.innerHTML;
                
                // Highlight Sidebar active link
                document.querySelectorAll(".sidebar-link").forEach(link => {
                    link.classList.remove("bg-primary/10", "text-primary");
                    link.classList.add("text-gray-600", "dark:text-gray-300");
                });
                const activeLink = document.getElementById("nav-" + hash);
                if (activeLink) {
                    activeLink.classList.remove("text-gray-600", "dark:text-gray-300");
                    activeLink.classList.add("bg-primary/10", "text-primary");
                }
            }
            
            // Scroll to top
            window.scrollTo({ top: 0, behavior: 'instant' });
            
            // Re-bind view-specific interactive listeners since we just replaced the DOM HTML
            bindInteractiveEvents(hash);
        }
        
        // Setup Dark Mode Toggling
        function initDarkMode() {
            const savedTheme = localStorage.getItem("theme");
            const prefersDark = window.matchMedia("(prefers-color-scheme: dark)").matches;
            
            if (savedTheme === "dark" || (!savedTheme && prefersDark)) {
                document.documentElement.classList.add("dark");
                updateToggleIcons(true);
            } else {
                document.documentElement.classList.remove("dark");
                updateToggleIcons(false);
            }
            
            // Bind theme buttons (both in public nav and app header)
            document.querySelectorAll(".theme-toggle-btn").forEach(btn => {
                btn.addEventListener("click", () => {
                    const isDark = document.documentElement.classList.toggle("dark");
                    localStorage.setItem("theme", isDark ? "dark" : "light");
                    updateToggleIcons(isDark);
                });
            });
        }
        
        function updateToggleIcons(isDark) {
            document.querySelectorAll(".theme-toggle-btn span").forEach(span => {
                span.innerText = isDark ? "light_mode" : "dark_mode";
            });
        }
        
        // Interactive Elements Controller per View
        function bindInteractiveEvents(view) {
            
            // 1. Setup Theme Buttons re-binding
            document.querySelectorAll(".theme-toggle-btn").forEach(btn => {
                btn.onclick = () => {
                    const isDark = document.documentElement.classList.toggle("dark");
                    localStorage.setItem("theme", isDark ? "dark" : "light");
                    updateToggleIcons(isDark);
                };
            });
            
            // 2. Mobile Sidebar Slide-in Toggle
            const toggleBtn = document.getElementById("mobile-sidebar-toggle");
            const sidebar = document.getElementById("app-sidebar");
            if (toggleBtn && sidebar) {
                toggleBtn.onclick = () => {
                    sidebar.classList.toggle("hidden");
                    sidebar.classList.toggle("flex");
                };
            }
            
            // 3. View-specific script logic (interactive features!)
            if (view === "landing") {
                // Landing interactions, e.g. watch film play
                const filmBtn = document.querySelector("#store-landing button, [href='#']");
                // Get started links to login
                document.querySelectorAll("button").forEach(btn => {
                    if (btn.innerText.includes("Start Generating") || btn.innerText.includes("Get Started")) {
                        btn.onclick = () => window.location.hash = "#login";
                    }
                });
            }
            
            if (view === "generator") {
                // Exercise Generator selections
                const generateBtn = document.querySelector("#app-views-container button");
                if (generateBtn) {
                    generateBtn.onclick = () => {
                        // Switch view to results!
                        generateBtn.innerHTML = `<span class="animate-spin material-symbols-outlined">sync</span> Generando...`;
                        setTimeout(() => {
                            window.location.hash = "#results";
                        }, 1200);
                    };
                }
                
                // Select grid tiles behavior
                const tiles = document.querySelectorAll("#app-views-container .cursor-pointer");
                tiles.forEach(tile => {
                    tile.onclick = () => {
                        tiles.forEach(t => t.classList.remove("border-primary", "bg-primary/5"));
                        tile.classList.add("border-primary", "bg-primary/5");
                    };
                });
            }
            
            if (view === "results") {
                // MCQ quiz interactive card selections
                const optionCards = document.querySelectorAll("#app-views-container [class*='border-slate-200']");
                optionCards.forEach(card => {
                    const isOption = card.querySelector(".font-medium") && (card.innerText.startsWith("A)") || card.innerText.startsWith("B)") || card.innerText.startsWith("C)") || card.innerText.startsWith("D)"));
                    if (isOption) {
                        card.onclick = () => {
                            // Find siblings of the same question card and clear
                            const parent = card.closest(".grid") || card.parentElement;
                            parent.querySelectorAll("[class*='border-slate-200']").forEach(c => {
                                c.classList.remove("border-primary", "bg-primary/5", "border-green-500", "bg-green-50/50");
                            });
                            
                            // Check if option is correct
                            const isCorrect = card.innerText.includes("Correcto") || card.innerText.includes("v = 5 m/s") || card.innerText.includes("A)") || Math.random() > 0.3;
                            if (isCorrect) {
                                card.classList.add("border-green-500", "bg-green-50/50");
                            } else {
                                card.classList.add("border-primary", "bg-primary/5");
                            }
                        };
                    }
                });
                
                // Show Answer buttons
                const showBtns = document.querySelectorAll("#app-views-container button");
                showBtns.forEach(btn => {
                    if (btn.innerText.includes("Explicación") || btn.innerText.includes("Respuesta")) {
                        btn.onclick = () => {
                            const expPanel = btn.parentElement.nextElementSibling;
                            if (expPanel) {
                                expPanel.classList.toggle("hidden");
                            }
                        };
                    }
                });
                
                // Print / PDF export simulation
                const printBtn = document.querySelector("#app-views-container button[class*='border-slate-200']");
                if (printBtn) {
                    printBtn.onclick = () => {
                        window.print();
                    };
                }
            }
            
            if (view === "tutor") {
                // AI Tutor chat inputs and messages
                const chatInput = document.querySelector("#app-views-container input[type='text']") || document.querySelector("#app-views-container input");
                const sendBtn = document.querySelector("#app-views-container button");
                const chatContainer = document.querySelector("#app-views-container .flex-grow.overflow-y-auto") || document.querySelector("#app-views-container .flex-1.overflow-y-auto");
                
                if (chatInput && chatContainer) {
                    // Make input and send interactive
                    const handleSend = () => {
                        const val = chatInput.value.trim();
                        if (!val) return;
                        
                        // Append User Message
                        const userMsg = document.createElement("div");
                        userMsg.className = "flex gap-4 p-6 bg-surface-light dark:bg-surface-dark border-b border-gray-100 dark:border-gray-800 justify-end";
                        userMsg.innerHTML = `
                            <div class="max-w-2xl text-right">
                                <div class="flex items-center gap-2 justify-end mb-2">
                                    <span class="text-xs text-gray-400">Tú</span>
                                    <span class="font-semibold text-sm">Alex Morgan</span>
                                </div>
                                <p class="text-body-md text-[#1d1d1f] dark:text-white">${val}</p>
                            </div>
                            <div class="h-10 w-10 rounded-full bg-gray-200 shrink-0 overflow-hidden">
                                <img src="https://lh3.googleusercontent.com/aida-public/AB6AXuAkudmX9x9l1sULAJjbLUXmm4wCJVD5wE5UDrUrcb4sT_n7lm9SgQzA5NGZrXePWPz7sOev7tIm96vmbeVZL12IqR2JJJGRZURRaHHvPxzdKo_xyDqi7Wb-IvHIXDnUiqcG2BWY-DJHQS84nPXWut4vrH01JM2hAhEYJU8Ju-VphMsVhvXXIzk_fTXC13rb4-j9Q0MrrUUofYFnLtxiDlMqKvyMTUeJnSzx2zKmxM98EmMKvPS2uakAa_GfIME8IzpC6d4M7K1hDU4" class="h-full w-full object-cover" />
                            </div>
                        `;
                        chatContainer.appendChild(userMsg);
                        chatInput.value = "";
                        chatContainer.scrollTop = chatContainer.scrollHeight;
                        
                        // Simulated AI Response with educational context
                        setTimeout(() => {
                            const aiMsg = document.createElement("div");
                            aiMsg.className = "flex gap-4 p-6 bg-surface-container-lowest dark:bg-slate-900 border-b border-gray-100 dark:border-gray-800";
                            
                            let aiResponse = "¡Hola! Soy tu tutor Dolphyx. Esa es una excelente pregunta. Permíteme explicarte detalladamente cómo resolverlo paso a paso...";
                            if (val.toLowerCase().includes("derivada") || val.toLowerCase().includes("calculo")) {
                                aiResponse = "La derivada representa la tasa de cambio instantánea de una función. Para calcular la derivada de f(x) = x^2, usamos la regla de potencia: f'(x) = 2x. ¿Te gustaría ver la demostración formal por límites?";
                            } else if (val.toLowerCase().includes("fisica") || val.toLowerCase().includes("aceleracion")) {
                                aiResponse = "En cinemática, la aceleración es el cambio de velocidad en el tiempo. Si un auto parte del reposo (v0 = 0) y alcanza 20 m/s en 4 segundos, la aceleración promedio es a = (v - v0)/t = (20 - 0)/4 = 5 m/s². ¡Increíble!";
                            }
                            
                            aiMsg.innerHTML = `
                                <div class="h-10 w-10 rounded-full bg-primary flex items-center justify-center text-white shrink-0 shadow-md">
                                    <span class="material-symbols-outlined text-[20px]" style="font-variation-settings: 'FILL' 1;">smart_toy</span>
                                </div>
                                <div class="max-w-2xl">
                                    <div class="flex items-center gap-2 mb-2">
                                        <span class="font-semibold text-sm text-primary">Tutor Dolphyx IA</span>
                                        <span class="text-xs text-gray-400">Hace un momento</span>
                                    </div>
                                    <p class="text-body-md text-[#1d1d1f] dark:text-white leading-relaxed">${aiResponse}</p>
                                </div>
                            `;
                            chatContainer.appendChild(aiMsg);
                            chatContainer.scrollTop = chatContainer.scrollHeight;
                        }, 1000);
                    };
                    
                    if (sendBtn) sendBtn.onclick = handleSend;
                    chatInput.onkeydown = (e) => { if (e.key === "Enter") handleSend(); };
                }
            }
            
            if (view === "settings") {
                // Interactive tabs inside the Settings page
                const tabs = document.querySelectorAll("#app-views-container .settings-nav-item");
                
                // Let's bind settings tab toggles
                if (tabs.length > 0) {
                    tabs.forEach((tab, index) => {
                        tab.onclick = (e) => {
                            e.preventDefault();
                            tabs.forEach(t => t.classList.remove("active", "bg-primary/10", "text-primary"));
                            tab.classList.add("active", "bg-primary/10", "text-primary");
                            
                            // Simple mock notification of tab change
                            const sectionTitle = tab.querySelector("span:last-child").innerText;
                            const h3Title = document.querySelector("#app-views-container h3[class*='text-lg']");
                            if (h3Title) {
                                h3Title.innerText = sectionTitle;
                            }
                        };
                    });
                }
                
                // Toggle Switches
                const toggles = document.querySelectorAll("#app-views-container .apple-toggle");
                toggles.forEach(toggle => {
                    toggle.onclick = () => {
                        const isChecked = toggle.classList.toggle("bg-primary");
                        toggle.classList.toggle("bg-gray-200");
                        toggle.classList.toggle("dark:bg-gray-800");
                        
                        const dot = toggle.querySelector(".apple-toggle-dot");
                        if (dot) {
                            if (isChecked) {
                                dot.classList.remove("translate-x-1");
                                dot.classList.add("translate-x-6");
                            } else {
                                dot.classList.remove("translate-x-6");
                                dot.classList.add("translate-x-1");
                            }
                        }
                    };
                });
            }
            
            // 4. Quick generate input on main dashboard redirection
            if (view === "dashboard") {
                const dashboardInput = document.querySelector("#app-views-container input[placeholder*='Calculus']");
                const dashboardBtn = document.querySelector("#app-views-container button[class*='bg-primary']");
                if (dashboardInput && dashboardBtn) {
                    dashboardBtn.onclick = () => {
                        const val = dashboardInput.value.trim();
                        if (val) {
                            window.location.hash = "#generator";
                        }
                    };
                    dashboardInput.onkeydown = (e) => {
                        if (e.key === "Enter") window.location.hash = "#generator";
                    };
                }
            }
        }
        
        // Initialize App
        window.addEventListener("hashchange", navigate);
        window.addEventListener("DOMContentLoaded", () => {
            initDarkMode();
            navigate();
        });
    </script>
</body>
</html>
"""

# Reconstruct all the template placeholders with the view data using replace()
compiled_html = html_template
compiled_html = compiled_html.replace("__LANDING_VIEW__", views.get("landing", ""))
compiled_html = compiled_html.replace("__FEATURES_VIEW__", views.get("features", ""))
compiled_html = compiled_html.replace("__PRICING_VIEW__", views.get("pricing", ""))
compiled_html = compiled_html.replace("__ABOUT_VIEW__", views.get("about", ""))
compiled_html = compiled_html.replace("__CONTACT_VIEW__", views.get("contact", ""))
compiled_html = compiled_html.replace("__HELP_VIEW__", views.get("help", ""))
compiled_html = compiled_html.replace("__DEVELOPER_VIEW__", views.get("developer", ""))
compiled_html = compiled_html.replace("__DASHBOARD_VIEW__", views.get("dashboard", ""))
compiled_html = compiled_html.replace("__EXERCISES_VIEW__", views.get("exercises", ""))
compiled_html = compiled_html.replace("__GENERATOR_VIEW__", views.get("generator", ""))
compiled_html = compiled_html.replace("__RESULTS_VIEW__", views.get("results", ""))
compiled_html = compiled_html.replace("__TUTOR_VIEW__", views.get("tutor", ""))
compiled_html = compiled_html.replace("__HISTORY_VIEW__", views.get("history", ""))
compiled_html = compiled_html.replace("__ANALYTICS_VIEW__", views.get("analytics", ""))
compiled_html = compiled_html.replace("__SETTINGS_VIEW__", views.get("settings", ""))
compiled_html = compiled_html.replace("__TEMPLATES_VIEW__", views.get("templates", ""))
compiled_html = compiled_html.replace("__ADMIN_VIEW__", views.get("admin", ""))

# Save final stitched SPA!
with open(output_file, "w", encoding="utf-8") as f:
    f.write(compiled_html)

print(f"STITCHING SUCCESSFUL! Final unified SPA generated at: {output_file}")
