import sys

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

css_injection = """
        /* ================== LOGIN SYSTEM ================== */
        body.login-active {
            overflow: hidden;
        }

        #login-screen {
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw;
            height: 100vh;
            background-color: var(--bg);
            z-index: 9995; /* Below cinematic loader (9999), above navbar (1000) */
            display: flex;
            justify-content: center;
            align-items: center;
            transition: transform 0.8s cubic-bezier(0.4, 0, 0.2, 1), opacity 0.8s ease;
        }

        #login-screen.hidden {
            transform: translateY(-100%);
            opacity: 0;
            pointer-events: none;
        }

        .login-blobs {
            position: absolute;
            width: 100%;
            height: 100%;
            overflow: hidden;
            z-index: -1;
        }

        .login-blob {
            position: absolute;
            border-radius: 50%;
            filter: blur(80px);
            opacity: 0.15;
            animation: floatLoginBlobs 10s infinite alternate ease-in-out;
        }

        .login-blob.blob-1 {
            width: 400px;
            height: 400px;
            background: var(--accent);
            top: -100px;
            left: -100px;
        }

        .login-blob.blob-2 {
            width: 300px;
            height: 300px;
            background: var(--highlight);
            bottom: -50px;
            right: -50px;
            animation-delay: -5s;
        }

        @keyframes floatLoginBlobs {
            0% { transform: translate(0, 0) scale(1); }
            100% { transform: translate(50px, 30px) scale(1.1); }
        }

        .login-container {
            width: 90%;
            max-width: 420px;
            padding: 2.5rem;
            border-radius: 24px;
            background: var(--glass-bg);
            border: 1px solid var(--glass-border);
            backdrop-filter: blur(20px);
            box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);
            transform: translateY(20px);
            opacity: 0;
            animation: loginSlideUp 0.6s ease forwards 2.8s; /* Start after cinematic loader finishes */
        }

        @keyframes loginSlideUp {
            to { transform: translateY(0); opacity: 1; }
        }

        .login-header {
            text-align: center;
            margin-bottom: 2rem;
        }

        .login-header h2 {
            font-family: 'Poppins', sans-serif;
            font-size: 2rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
            background: linear-gradient(135deg, #ffffff, var(--accent));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .login-header p {
            color: var(--text-muted);
            font-size: 0.95rem;
        }

        .login-container .input-group {
            position: relative;
            margin-bottom: 1.5rem;
        }

        .login-container input {
            width: 100%;
            background: rgba(255, 255, 255, 0.03);
            border: 1px solid rgba(255, 255, 255, 0.1);
            padding: 1.2rem 1.2rem 0.8rem;
            border-radius: 12px;
            color: var(--text-main);
            font-size: 1rem;
            outline: none;
            transition: all 0.3s ease;
        }

        .login-container input:focus {
            border-color: var(--accent);
            background: rgba(255, 255, 255, 0.05);
            box-shadow: 0 0 0 4px rgba(0, 212, 255, 0.1);
        }

        .login-container label {
            position: absolute;
            left: 1.2rem;
            top: 50%;
            transform: translateY(-50%);
            color: var(--text-muted);
            pointer-events: none;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            background: transparent;
            padding: 0;
        }

        .login-container input:focus ~ label,
        .login-container input:not(:placeholder-shown) ~ label {
            top: 0.8rem;
            font-size: 0.75rem;
            color: var(--accent);
        }

        .login-btn {
            width: 100%;
            padding: 1rem;
            border-radius: 12px;
            border: none;
            background: var(--accent);
            color: var(--bg);
            font-family: 'Poppins', sans-serif;
            font-weight: 600;
            font-size: 1.1rem;
            cursor: pointer;
            position: relative;
            overflow: hidden;
            transition: all 0.3s ease;
            display: flex;
            justify-content: center;
            align-items: center;
            margin-top: 1rem;
        }

        .login-btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 20px -10px var(--accent);
        }

        .login-btn:active {
            transform: translateY(0);
        }

        .login-btn .btn-loader {
            display: none;
            width: 24px;
            height: 24px;
            border: 3px solid rgba(10, 15, 30, 0.3);
            border-top-color: var(--bg);
            border-radius: 50%;
            animation: spin 1s linear infinite;
        }

        .login-btn.loading .btn-text {
            display: none;
        }

        .login-btn.loading .btn-loader {
            display: block;
        }

        .login-btn.success {
            background: var(--green, #10b981);
            color: white;
            box-shadow: 0 10px 20px -10px var(--green, #10b981);
        }

        @keyframes spin {
            to { transform: rotate(360deg); }
        }

        .login-footer {
            margin-top: 2rem;
            text-align: center;
            font-size: 0.9rem;
            color: var(--text-muted);
        }

        .login-footer a {
            color: var(--accent);
            text-decoration: none;
            font-weight: 500;
            transition: color 0.3s;
        }

        .login-footer a:hover {
            color: #ffffff;
            text-decoration: underline;
        }
"""

html_injection = """
    <!-- SECTION: Login Screen -->
    <div id="login-screen">
        <div class="login-blobs">
            <div class="login-blob blob-1"></div>
            <div class="login-blob blob-2"></div>
        </div>
        <div class="login-container glass-panel">
            <div class="login-header">
                <h2>Welcome Back</h2>
                <p>Sign in to continue to Career🚀Launch</p>
            </div>
            <form id="login-form" autocomplete="off">
                <div class="input-group">
                    <input type="email" id="login-email" required placeholder=" ">
                    <label for="login-email">Email Address</label>
                </div>
                <div class="input-group">
                    <input type="password" id="login-password" required placeholder=" ">
                    <label for="login-password">Password</label>
                </div>
                <button type="submit" class="login-btn" id="login-submit-btn">
                    <span class="btn-text">Launch Career →</span>
                    <div class="btn-loader"></div>
                </button>
            </form>
            <div class="login-footer">
                <p>Don't have an account? <a href="#">Sign up</a></p>
            </div>
        </div>
    </div>
"""

js_injection = """
        // ================== LOGIN SYSTEM LOGIC ==================
        const loginForm = document.getElementById('login-form');
        const loginBtn = document.getElementById('login-submit-btn');
        const loginScreen = document.getElementById('login-screen');

        if(loginForm) {
            loginForm.addEventListener('submit', (e) => {
                e.preventDefault();
                
                const email = document.getElementById('login-email').value;
                const password = document.getElementById('login-password').value;
                
                if (email && password) {
                    // Start loading animation
                    loginBtn.classList.add('loading');
                    
                    // Simulate network request
                    setTimeout(() => {
                        loginBtn.classList.remove('loading');
                        loginBtn.classList.add('success');
                        loginBtn.querySelector('.btn-text').textContent = 'Access Granted ✓';
                        loginBtn.querySelector('.btn-text').style.display = 'block';
                        
                        // Wait a moment, then hide login screen
                        setTimeout(() => {
                            loginScreen.classList.add('hidden');
                            document.body.classList.remove('login-active');
                            
                            // Scroll to top just in case
                            window.scrollTo(0, 0);
                        }, 800);
                        
                    }, 1500);
                }
            });
        }
"""

if '#login-screen' not in content:
    # 1. Update body tag
    if '<body>' in content:
        content = content.replace('<body>', '<body class="login-active">', 1)
    
    # 2. Inject CSS before /* Cinematic Loader */
    if '/* Cinematic Loader */' in content:
        content = content.replace('/* Cinematic Loader */', css_injection + '\n        /* Cinematic Loader */', 1)
    
    # 3. Inject HTML right after <body class="login-active">
    if '<body class="login-active">' in content:
        content = content.replace('<body class="login-active">', '<body class="login-active">\n' + html_injection, 1)
        
    # 4. Inject JS before // SECTION 0: Cinematic Loader Logic
    if '// SECTION 0: Cinematic Loader Logic' in content:
        content = content.replace('// SECTION 0: Cinematic Loader Logic', js_injection + '\n        // SECTION 0: Cinematic Loader Logic', 1)
        
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print('Successfully added Login System')
else:
    print('Login System already exists.')
