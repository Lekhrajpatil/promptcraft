import os

file_path = r"index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

target_str = """        // Confetti
        function triggerConfetti() {
        function submitAnswer(isAutoOrSkip) {"""

replacement_str = """        // Confetti
        function triggerConfetti() {
            const canvas = document.getElementById('confetti-canvas');
            if(!canvas) return;
            const ctx = canvas.getContext('2d');
            canvas.width = window.innerWidth;
            canvas.height = window.innerHeight;
            
            const pieces = [];
            for(let i=0; i<100; i++) {
                pieces.push({
                    x: Math.random() * canvas.width,
                    y: Math.random() * canvas.height - canvas.height,
                    vx: (Math.random() - 0.5) * 10,
                    vy: Math.random() * 5 + 5,
                    size: Math.random() * 10 + 5,
                    color: Math.random() > 0.5 ? '#00d4ff' : (Math.random() > 0.5 ? '#7c3aed' : '#2ed573'),
                    rotation: Math.random() * 360,
                    rs: (Math.random() - 0.5) * 10
                });
            }
            
            let frame;
            function animate() {
                ctx.clearRect(0,0,canvas.width,canvas.height);
                let active = false;
                pieces.forEach(p => {
                    p.x += p.vx;
                    p.y += p.vy;
                    p.rotation += p.rs;
                    if(p.y < canvas.height) active = true;
                    
                    ctx.save();
                    ctx.translate(p.x, p.y);
                    ctx.rotate(p.rotation * Math.PI / 180);
                    ctx.fillStyle = p.color;
                    ctx.fillRect(-p.size/2, -p.size/2, p.size, p.size);
                    ctx.restore();
                });
                if(active) frame = requestAnimationFrame(animate);
                else ctx.clearRect(0,0,canvas.width,canvas.height);
            }
            animate();
        }

        function triggerFullConfetti() {
            triggerConfetti();
        }

        // 1. Navbar Scroll Effect
        const navbar = document.getElementById('navbar');
        window.addEventListener('scroll', () => {
            if (window.scrollY > 20) navbar.classList.add('scrolled');
            else navbar.classList.remove('scrolled');
        });

        // 2. Typing Animation
        const typeText = document.getElementById('typewriter');
        const words = ['SWE Role.', 'Product Gig.', 'Data Job.', 'Next Big Thing.'];
        if(typeText) {
            let wordIdx = 0, charIdx = 0, isDeleting = false;
            function type() {
                const currentWord = words[wordIdx];
                if (isDeleting) {
                    typeText.innerText = currentWord.substring(0, charIdx - 1);
                    charIdx--;
                } else {
                    typeText.innerText = currentWord.substring(0, charIdx + 1);
                    charIdx++;
                }

                let typeSpeed = isDeleting ? 50 : 100;
                if (!isDeleting && charIdx === currentWord.length) {
                    typeSpeed = 2000;
                    isDeleting = true;
                } else if (isDeleting && charIdx === 0) {
                    isDeleting = false;
                    wordIdx = (wordIdx + 1) % words.length;
                    typeSpeed = 500;
                }
                setTimeout(type, typeSpeed);
            }
            setTimeout(type, 1000);
        }

        // 3. Counter Animation
        const counters = document.querySelectorAll('.counter-value');
        const animateCounters = () => {
            counters.forEach(counter => {
                const updateCount = () => {
                    const target = +counter.getAttribute('data-target');
                    const count = +counter.innerText.replace(/,/g, '');
                    const inc = target / 200;
                    if (count < target) {
                        counter.innerText = Math.ceil(count + inc).toLocaleString();
                        setTimeout(updateCount, 20);
                    } else {
                        counter.innerText = target.toLocaleString();
                    }
                };
                updateCount();
            });
        };

        // 4. Scroll Reveal
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('visible');
                    if (entry.target.classList.contains('stats-container')) animateCounters();
                    if (entry.target.querySelector('.animated-underline')) entry.target.querySelector('.animated-underline').classList.add('drawn');
                    observer.unobserve(entry.target);
                }
            });
        }, { threshold: 0.1 });
        document.querySelectorAll('.fade-up').forEach(el => observer.observe(el));

        // 5. Canvas Network Background
        const heroCanvas = document.getElementById('hero-canvas');
        if(heroCanvas) {
            const ctxHero = heroCanvas.getContext('2d');
            let w, h, particles = [];
            function resizeHero() { w = window.innerWidth; h = window.innerHeight; heroCanvas.width = w; heroCanvas.height = h; }
            window.addEventListener('resize', resizeHero);
            resizeHero();

            class Particle {
                constructor() {
                    this.x = Math.random() * w; this.y = Math.random() * h;
                    this.vx = (Math.random() - 0.5) * 1.5; this.vy = (Math.random() - 0.5) * 1.5;
                    this.r = Math.random() * 2 + 1;
                    this.color = Math.random() > 0.5 ? '#00d4ff' : '#7c3aed';
                }
                update() {
                    this.x += this.vx; this.y += this.vy;
                    if (this.x < 0 || this.x > w) this.vx *= -1;
                    if (this.y < 0 || this.y > h) this.vy *= -1;
                }
                draw() {
                    ctxHero.beginPath(); ctxHero.arc(this.x, this.y, this.r, 0, Math.PI*2);
                    ctxHero.fillStyle = this.color; ctxHero.fill();
                }
            }

            for(let i=0; i<80; i++) particles.push(new Particle());

            function drawNetwork() {
                ctxHero.clearRect(0,0,w,h);
                for(let i=0; i<particles.length; i++) {
                    particles[i].update(); particles[i].draw();
                    for(let j=i+1; j<particles.length; j++) {
                        const dist = Math.hypot(particles[i].x - particles[j].x, particles[i].y - particles[j].y);
                        if(dist < 150) {
                            ctxHero.beginPath();
                            ctxHero.strokeStyle = `rgba(0, 212, 255, ${1 - dist/150})`;
                            if(particles[i].color === '#7c3aed' || particles[j].color === '#7c3aed') ctxHero.strokeStyle = `rgba(124, 58, 237, ${1 - dist/150})`;
                            ctxHero.lineWidth = 0.5;
                            ctxHero.moveTo(particles[i].x, particles[i].y);
                            ctxHero.lineTo(particles[j].x, particles[j].y);
                            ctxHero.stroke();
                        }
                    }
                }
                requestAnimationFrame(drawNetwork);
            }
            drawNetwork();
        }

        // ================== RESUME BUILDER LOGIC ==================
        let currentStep = 1; const totalSteps = 4;
        function updateWizardUI() {
            document.querySelectorAll('.wizard-step').forEach(el => el.classList.remove('active'));
            document.getElementById(`step${currentStep}`).classList.add('active');
            for(let i=1; i<=totalSteps; i++) {
                const c = document.getElementById(`circle${i}`);
                if(i < currentStep) { c.className = 'step-circle completed'; c.innerHTML = '✓'; }
                else if(i === currentStep) { c.className = 'step-circle active'; c.innerHTML = i; }
                else { c.className = 'step-circle'; c.innerHTML = i; }
            }
            for(let i=1; i<totalSteps; i++) {
                document.getElementById(`line${i}`).className = i < currentStep ? 'step-line completed' : 'step-line';
            }
            document.getElementById('prevBtn').style.display = currentStep === 1 ? 'none' : 'block';
            document.getElementById('nextBtn').style.display = currentStep === totalSteps ? 'none' : 'block';
            document.getElementById('generateBtn').style.display = currentStep === totalSteps ? 'block' : 'none';
            updatePreview();
        }
        
        document.getElementById('nextBtn')?.addEventListener('click', () => { if(currentStep < totalSteps) { currentStep++; updateWizardUI(); }});
        document.getElementById('prevBtn')?.addEventListener('click', () => { if(currentStep > 1) { currentStep--; updateWizardUI(); }});

        document.getElementById('addExpBtn')?.addEventListener('click', () => {
            const container = document.getElementById('experienceContainer');
            const div = document.createElement('div');
            div.className = 'dynamic-field-group';
            div.innerHTML = `
                <div class="input-group"><label>Role & Company</label><input type="text" class="glass-input exp-role" placeholder="e.g. Frontend Intern @ Google"></div>
                <div class="input-group"><label>Duration</label><input type="text" class="glass-input exp-dur" placeholder="e.g. May 2025 - Aug 2025"></div>
                <div class="input-group"><label>Key Achievement</label><input type="text" class="glass-input exp-desc" placeholder="e.g. Improved load time by 40%"></div>
            `;
            container.appendChild(div);
            attachInputListeners();
        });

        document.getElementById('addProjBtn')?.addEventListener('click', () => {
            const container = document.getElementById('projectContainer');
            const div = document.createElement('div');
            div.className = 'dynamic-field-group';
            div.innerHTML = `
                <div class="input-group"><label>Project Name & Tech Stack</label><input type="text" class="glass-input proj-name" placeholder="e.g. CareerLaunch (React, Node.js)"></div>
                <div class="input-group"><label>Description</label><input type="text" class="glass-input proj-desc" placeholder="e.g. Built a full-stack platform..."></div>
            `;
            container.appendChild(div);
            attachInputListeners();
        });

        function updatePreview() {
            if(document.getElementById('prevName')) document.getElementById('prevName').innerText = document.getElementById('fullName')?.value || 'John Doe';
            if(document.getElementById('prevEmail')) document.getElementById('prevEmail').innerText = document.getElementById('email')?.value || 'john@example.com';
            if(document.getElementById('prevPhone')) document.getElementById('prevPhone').innerText = document.getElementById('phone')?.value || '+1 234 567 890';
            if(document.getElementById('prevLinkedIn')) document.getElementById('prevLinkedIn').innerText = document.getElementById('linkedin')?.value || 'linkedin.com/in/johndoe';

            if(document.getElementById('prevUni')) document.getElementById('prevUni').innerText = document.getElementById('university')?.value || 'University Name';
            if(document.getElementById('prevDegree')) document.getElementById('prevDegree').innerText = document.getElementById('degree')?.value || 'B.Tech Computer Science';
            if(document.getElementById('prevGrad')) document.getElementById('prevGrad').innerText = document.getElementById('gradYear')?.value || '2026';

            const expRoles = document.querySelectorAll('.exp-role');
            const expDurs = document.querySelectorAll('.exp-dur');
            const expDescs = document.querySelectorAll('.exp-desc');
            let expHtml = '';
            for(let i=0; i<expRoles.length; i++) {
                if(expRoles[i].value) {
                    expHtml += `<div style="margin-bottom: 10px;"><div style="font-weight: 600; color: #fff;">${expRoles[i].value}</div><div style="font-size: 0.8rem; color: #a1a1aa;">${expDurs[i].value}</div><div style="font-size: 0.85rem; margin-top: 4px;">• ${expDescs[i].value}</div></div>`;
                }
            }
            if(document.getElementById('prevExp')) document.getElementById('prevExp').innerHTML = expHtml || '<div style="font-size: 0.85rem; color: #a1a1aa;">No experience added yet.</div>';

            const projNames = document.querySelectorAll('.proj-name');
            const projDescs = document.querySelectorAll('.proj-desc');
            let projHtml = '';
            for(let i=0; i<projNames.length; i++) {
                if(projNames[i].value) {
                    projHtml += `<div style="margin-bottom: 10px;"><div style="font-weight: 600; color: #fff;">${projNames[i].value}</div><div style="font-size: 0.85rem; margin-top: 4px;">• ${projDescs[i].value}</div></div>`;
                }
            }
            if(document.getElementById('prevProj')) document.getElementById('prevProj').innerHTML = projHtml || '<div style="font-size: 0.85rem; color: #a1a1aa;">No projects added yet.</div>';

            if(document.getElementById('prevSkills')) document.getElementById('prevSkills').innerText = document.getElementById('skills')?.value || 'JavaScript, React, Node.js, Python, Figma';
        }

        function attachInputListeners() {
            document.querySelectorAll('input, textarea').forEach(el => el.addEventListener('input', updatePreview));
        }
        attachInputListeners();

        document.getElementById('buildResumeBtn')?.addEventListener('click', () => document.querySelector('#resume')?.scrollIntoView({ behavior: 'smooth' }));

        document.getElementById('generateBtn')?.addEventListener('click', () => {
            const btn = document.getElementById('generateBtn');
            btn.innerHTML = 'Generating...'; btn.disabled = true;
            setTimeout(() => {
                const printContents = document.getElementById('resumePreview').outerHTML;
                const originalContents = document.body.innerHTML;
                document.body.innerHTML = `<div style="background: #0a0f1e; color: #e2e8f0; padding: 40px; min-height: 100vh;"><style>.resume-preview { width: 100%; max-width: 800px; margin: 0 auto; box-shadow: none; border: 1px solid #334155; }</style>${printContents}</div>`;
                window.print();
                document.body.innerHTML = originalContents;
                location.reload(); 
            }, 1000);
        });

        // ================== MOCK INTERVIEW LOGIC ==================
        const hrQuestions = [
            { q: "Tell me about yourself.", a: "Focus on present, past, future. Keep it under 2 mins." },
            { q: "What is your biggest weakness?", a: "Share a real weakness and the steps you take to improve it." },
            { q: "Where do you see yourself in 5 years?", a: "Align your goals with the role." }
        ];

        const techQuestions = {
            se: [
                { q: "Explain REST vs GraphQL.", a: "REST is endpoint-based, GraphQL is query-based." },
                { q: "How does garbage collection work in JS?", a: "Mark and sweep algorithm." }
            ],
            da: [
                { q: "WHERE vs HAVING in SQL?", a: "WHERE filters before grouping, HAVING filters after." }
            ],
            ui: [
                { q: "UI vs UX?", a: "UI is visuals, UX is overall feel and structural design." }
            ],
            mkt: [
                { q: "How to measure campaign success?", a: "CPA, ROAS, Conversion Rate, CTR, ROI." }
            ],
            fin: [
                { q: "What is WACC?", a: "Weighted Average Cost of Capital." }
            ],
            pm: [
                { q: "How do you prioritize features?", a: "Using frameworks like RICE or MoSCoW." }
            ]
        };

        let selectedDomain = null;
        let selectedStyle = 'tech';
        let intState = { currentQIdx: 0, questions: [], answers: [], timer: null, timeRemaining: 60 };
        const selectedCount = 3;

        const phase1 = document.getElementById('phase1');
        const phase2 = document.getElementById('phase2');
        const phase3 = document.getElementById('phase3');
        const startBtn = document.getElementById('startInterviewBtn');
        const domainCards = document.querySelectorAll('.domain-card');
        const styleToggles = document.querySelectorAll('#styleToggle .pill-option');
        const intDomainLabel = document.getElementById('intDomainLabel');
        const intProgressFill = document.getElementById('intProgressFill');
        const intQBadge = document.getElementById('intQBadge');
        const intQText = document.getElementById('intQText');
        const intAnswer = document.getElementById('intAnswer');
        const timerText = document.getElementById('timerText');

        domainCards.forEach(card => {
            card.addEventListener('click', () => {
                domainCards.forEach(c => c.classList.remove('active'));
                card.classList.add('active');
                selectedDomain = card.getAttribute('data-domain');
                if(startBtn) {
                    startBtn.disabled = false;
                    startBtn.classList.add('glow-btn');
                    startBtn.innerText = `Start Interview 🚀`;
                }
            });
        });

        styleToggles.forEach(toggle => {
            toggle.addEventListener('click', () => {
                styleToggles.forEach(t => t.classList.remove('active'));
                toggle.classList.add('active');
                selectedStyle = toggle.getAttribute('data-val');
            });
        });

        startBtn?.addEventListener('click', () => {
            if(!selectedDomain) return;
            const pool = selectedStyle === 'hr' ? hrQuestions : (techQuestions[selectedDomain] || hrQuestions);
            intState.questions = [...pool].sort(() => 0.5 - Math.random()).slice(0, selectedCount);
            intState.currentQIdx = 0;
            intState.answers = new Array(selectedCount).fill({text: "", words: 0});
            
            const domainName = document.querySelector(`.domain-card[data-domain="${selectedDomain}"] .domain-name`)?.innerText || '';
            const styleName = selectedStyle === 'hr' ? 'HR Round' : 'Technical Round';
            if(intDomainLabel) intDomainLabel.innerText = `💻 ${domainName} — ${styleName}`;

            if(phase1) phase1.style.opacity = '0';
            setTimeout(() => {
                if(phase1) phase1.style.display = 'none';
                if(phase2) {
                    phase2.style.display = 'block';
                    setTimeout(() => phase2.style.opacity = '1', 50);
                }
                loadQuestion();
            }, 400);
        });

        function loadQuestion() {
            if(intAnswer) intAnswer.value = "";
            if(intQBadge) intQBadge.innerText = `Q${intState.currentQIdx + 1}`;
            if(intQText) intQText.innerText = intState.questions[intState.currentQIdx].q;
            if(intProgressFill) intProgressFill.style.width = `${(intState.currentQIdx / selectedCount) * 100}%`;
            
            intState.timeRemaining = 60;
            if(timerText) {
                timerText.innerText = intState.timeRemaining;
                timerText.style.color = '#fff';
            }
            
            clearInterval(intState.timer);
            intState.timer = setInterval(() => {
                intState.timeRemaining--;
                if(timerText) {
                    timerText.innerText = intState.timeRemaining;
                    if(intState.timeRemaining <= 15) timerText.style.color = '#ff4757';
                }
                
                if(intState.timeRemaining <= 0) {
                    clearInterval(intState.timer);
                    submitAnswer(true);
                }
            }, 1000);
        }

        function submitAnswer(isAutoOrSkip) {"""

if target_str in content:
    new_content = content.replace(target_str, replacement_str)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(new_content)
    print("Successfully replaced content")
else:
    print("Target string not found in content!")
