import sys

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

css_injection = """
        /* Cinematic Loader */
        #cinematic-loader {
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw;
            height: 100vh;
            background-color: #0a0f1e;
            z-index: 9999;
            display: flex;
            justify-content: center;
            align-items: center;
            transition: opacity 500ms ease;
        }

        .loader-brackets {
            position: absolute;
            width: 90%;
            height: 90%;
            pointer-events: none;
        }

        .bracket {
            position: absolute;
            width: 40px;
            height: 40px;
            border-color: #00d4ff;
            border-style: solid;
            animation: pulseBracket 2s infinite alternate;
        }

        .bracket.top-left { top: 0; left: 0; border-width: 3px 0 0 3px; }
        .bracket.top-right { top: 0; right: 0; border-width: 3px 3px 0 0; }
        .bracket.bottom-left { bottom: 0; left: 0; border-width: 0 0 3px 3px; }
        .bracket.bottom-right { bottom: 0; right: 0; border-width: 0 3px 3px 0; }

        @keyframes pulseBracket {
            from { opacity: 0.3; transform: scale(1); }
            to { opacity: 1; transform: scale(1.1); filter: drop-shadow(0 0 8px rgba(0,212,255,0.5)); }
        }

        .loader-content {
            text-align: center;
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 1.5rem;
        }

        .loader-logo {
            font-family: 'Poppins', sans-serif;
            font-size: 3.5rem;
            font-weight: 800;
            background: linear-gradient(90deg, #00d4ff, #7c3aed);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin: 0;
            display: flex;
        }

        .loader-logo span {
            opacity: 0;
            transform: translateY(10px);
            animation: letterFadeIn 400ms forwards;
        }

        @keyframes letterFadeIn {
            to { opacity: 1; transform: translateY(0); }
        }

        .loader-tagline {
            font-family: 'Inter', sans-serif;
            font-size: 1.2rem;
            color: #94a3b8;
            opacity: 0;
            transform: translateY(20px);
            animation: taglineSlideUp 600ms forwards;
            animation-delay: 400ms;
        }

        @keyframes taglineSlideUp {
            to { opacity: 1; transform: translateY(0); }
        }

        .loader-bar-container {
            width: 300px;
            height: 2px;
            background: rgba(255,255,255,0.08);
            margin-top: 1rem;
            border-radius: 2px;
            overflow: hidden;
            position: relative;
        }

        .loader-bar {
            height: 100%;
            width: 0%;
            background: #00d4ff;
            box-shadow: 4px 0 8px rgba(0,212,255,0.8);
            animation: barFill 2.2s cubic-bezier(0.4, 0, 0.2, 1) forwards;
        }

        @keyframes barFill {
            0% { width: 0%; }
            100% { width: 100%; }
        }

        .loader-status {
            font-family: 'Inter', sans-serif;
            font-size: 0.9rem;
            color: #00d4ff;
            opacity: 0.8;
            min-height: 1.5rem;
            transition: opacity 300ms;
        }
"""

html_injection = """
    <!-- SECTION 0: Cinematic Loading Screen -->
    <div id="cinematic-loader">
        <div class="loader-brackets">
            <div class="bracket top-left"></div>
            <div class="bracket top-right"></div>
            <div class="bracket bottom-left"></div>
            <div class="bracket bottom-right"></div>
        </div>
        <div class="loader-content">
            <h1 id="loader-logo" class="loader-logo"></h1>
            <p class="loader-tagline">Think. Apply. Launch.</p>
            <div class="loader-bar-container">
                <div class="loader-bar"></div>
            </div>
            <p id="loader-status" class="loader-status">Initializing Career Engine...</p>
        </div>
    </div>
"""

js_injection = """
        // SECTION 0: Cinematic Loader Logic
        const loaderLogo = document.getElementById('loader-logo');
        const logoText = "Career🚀Launch";
        
        Array.from(logoText).forEach((char, index) => {
            const span = document.createElement('span');
            span.textContent = char;
            span.style.animationDelay = `${index * 60}ms`;
            loaderLogo.appendChild(span);
        });

        const loaderStatuses = [
            "Initializing Career Engine...",
            "Loading Interview Questions...",
            "Building Your Roadmap...",
            "Almost Ready..."
        ];
        const statusEl = document.getElementById('loader-status');
        let statusIndex = 0;
        
        const statusInterval = setInterval(() => {
            statusIndex++;
            if (statusIndex < loaderStatuses.length) {
                statusEl.style.opacity = '0';
                setTimeout(() => {
                    statusEl.textContent = loaderStatuses[statusIndex];
                    statusEl.style.opacity = '0.8';
                }, 300);
            }
        }, 600);

        window.addEventListener('load', () => {
            setTimeout(() => {
                clearInterval(statusInterval);
                const loader = document.getElementById('cinematic-loader');
                if (loader) {
                    loader.style.opacity = '0';
                    setTimeout(() => loader.remove(), 500);
                }
            }, 2800);
        });
"""

if '#cinematic-loader' not in content:
    # Inject CSS before /* Navbar */
    if '/* Navbar */' in content:
        content = content.replace('/* Navbar */', css_injection + '\n        /* Navbar */', 1)
    
    # Inject HTML after <body>
    if '<body>' in content:
        content = content.replace('<body>', '<body>\n' + html_injection, 1)
        
    # Inject JS after <script>
    if '<script>' in content:
        content = content.replace('<script>', '<script>\n' + js_injection, 1)
        
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print('Successfully added SECTION 0 (Cinematic Loader)')
else:
    print('Cinematic Loader already exists.')
