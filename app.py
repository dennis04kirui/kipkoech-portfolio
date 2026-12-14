
import os
import secrets
from pathlib import Path
from functools import wraps

from flask import (
    Flask, request, redirect, url_for, session,
    render_template_string, send_file, flash, abort
)
from werkzeug.security import check_password_hash
from werkzeug.utils import secure_filename

app = Flask(__name__)

app.secret_key = os.environ.get("SECRET_KEY")
if not app.secret_key:
    app.secret_key = secrets.token_hex(32)

UPLOAD_PASSWORD_HASH = os.environ.get("UPLOAD_PASSWORD_HASH", "")

BASE_DIR = Path(__file__).resolve().parent
CV_FOLDER = BASE_DIR / "static" / "files"
CV_FOLDER.mkdir(parents=True, exist_ok=True)

CV_PATH = CV_FOLDER / "Dennis_Kipkoech_CV.pdf"
MAX_CONTENT_LENGTH = 10 * 1024 * 1024
app.config["MAX_CONTENT_LENGTH"] = MAX_CONTENT_LENGTH

EMAIL = "sinnediurik@gmail.com"
PHONE = "0704096395"
LINKEDIN = "https://www.linkedin.com/in/dennis-kipkoech-a8b60a335"
GITHUB = "https://github.com/dennis04kirui"


def owner_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get("owner_logged_in"):
            return redirect(url_for("owner_login"))
        return view(*args, **kwargs)
    return wrapped


PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Dennis Kipkoech | Information Technology</title>
<meta name="description" content="Dennis Kipkoech - Information Technology graduate, IT support, networking and fibre optics.">
<style>
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;font-family:Arial,sans-serif;background:#f8fafc;color:#172033;line-height:1.7}
header{background:white;border-bottom:1px solid #e5e7eb;position:sticky;top:0;z-index:10}
nav{max-width:1050px;margin:auto;padding:15px 20px;display:flex;justify-content:space-between;align-items:center;gap:15px}
nav a{color:#334155;text-decoration:none;font-size:14px;margin-left:14px}
.logo{font-weight:bold;font-size:21px;color:#0f172a}
main{max-width:1050px;margin:auto;padding:25px 20px}
.hero{padding:85px 0 65px}
.eyebrow{color:#2563eb;font-size:13px;font-weight:bold;letter-spacing:2px}
h1{font-size:clamp(38px,7vw,64px);line-height:1.1;margin:15px 0}
h2{font-size:28px;margin:0 0 20px}
h3{margin-bottom:5px}
.intro{max-width:680px;color:#475569;font-size:18px}
.buttons{display:flex;flex-wrap:wrap;gap:12px;margin-top:25px}
.btn{display:inline-block;background:#1d4ed8;color:white;padding:11px 18px;border-radius:7px;text-decoration:none}
.btn.secondary{background:white;color:#1d4ed8;border:1px solid #1d4ed8}
section{padding:45px 0;border-top:1px solid #e2e8f0}
.section-number{font-size:12px;color:#2563eb;font-weight:bold}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}
.card{background:white;border:1px solid #e2e8f0;border-radius:10px;padding:22px}
.muted{color:#64748b}
ul{padding-left:20px}
a{overflow-wrap:anywhere}
footer{text-align:center;padding:30px;color:#64748b;font-size:13px}
.flash{padding:12px;background:#eff6ff;color:#1e40af;border-radius:7px;margin:15px 0}
input{display:block;width:100%;padding:12px;margin:10px 0 18px;border:1px solid #cbd5e1;border-radius:6px}
label{font-weight:bold}
@media(max-width:650px){
 nav{align-items:flex-start;flex-direction:column}
 nav a{margin:0 12px 0 0;display:inline-block}
 .grid{grid-template-columns:1fr}
 .hero{padding:55px 0}
}
</style>
</head>
<body>
<header>
<nav>
<div class="logo">DK.</div>
<div>
<a href="#about">About</a>
<a href="#skills">Skills</a>
<a href="#experience">Experience</a>
<a href="#projects">Projects</a>
<a href="#contact">Contact</a>
</div>
</nav>
</header>

<main>
<div class="hero">
<div class="eyebrow">INFORMATION TECHNOLOGY · KENYA</div>
<h1>Dennis Kipkoech</h1>
<h3>Information Technology Graduate</h3>
<p class="muted">IT Support | Networking | Information Systems</p>
<p class="intro">I have worked on computer setup, Windows installation, printer support and basic network troubleshooting. I also have experience with fibre internet installation and enjoy building small software applications using Python.</p>
<div class="buttons">
<a class="btn" href="#projects">View Projects</a>
<a class="btn secondary" href="#contact">Contact Me</a>
</div>
</div>

<section id="about">
<div class="section-number">01 / ABOUT</div>
<h2>A little about me</h2>
<p>I graduated from the University of Embu with a Bachelor of Science in Information Technology. My interest is in practical IT work: understanding problems, finding their causes and helping users get their systems working.</p>
<p>My experience at Kenya Breweries Limited has given me exposure to workplace IT operations, while my time at Agapetech introduced me to fibre installation and customer connectivity support.</p>
</section>

<section id="skills">
<div class="section-number">02 / SKILLS</div>
<h2>What I can work with</h2>
<div class="grid">
<div class="card"><h3>IT Support</h3><p>Windows installation, reimaging, software setup and basic troubleshooting.</p></div>
<div class="card"><h3>Networking</h3><p>IP addressing, Wi-Fi, LAN concepts, switches and patch panels.</p></div>
<div class="card"><h3>Fibre Optics</h3><p>Fibre cabling, termination, router setup and splicing exposure.</p></div>
<div class="card"><h3>Development</h3><p>Python, Flask, HTML, CSS and JavaScript fundamentals.</p></div>
<div class="card"><h3>Databases</h3><p>SQL fundamentals and PostgreSQL.</p></div>
<div class="card"><h3>Tools</h3><p>Git, GitHub and Windows administration basics.</p></div>
</div>
</section>

<section id="experience">
<div class="section-number">03 / EXPERIENCE</div>
<h2>Work experience</h2>
<div class="card">
<p class="muted">OCTOBER – DECEMBER 2026</p>
<h3>IT Support Intern</h3>
<p>Kenya Breweries Limited (EABL) · Kisumu Region</p>
<ul>
<li>Assisted with laptop preparation, Windows installation and reimaging.</li>
<li>Helped with user onboarding and application configuration.</li>
<li>Handled basic computer, Wi-Fi and printer support tasks.</li>
<li>Traced network cables between patch panels and switch ports.</li>
<li>Checked meeting-room Logitech equipment and helped set up Orbis displays.</li>
</ul>
</div>
<div class="card" style="margin-top:18px">
<p class="muted">MAY – AUGUST 2025</p>
<h3>Fibre Optics Technician</h3>
<p>Agapetech Home Fibre Internet · Nyeri</p>
<ul>
<li>Assisted with fibre cabling and termination.</li>
<li>Participated in router configuration and customer installations.</li>
<li>Gained practical exposure to fusion splicing.</li>
<li>Helped troubleshoot basic connectivity problems.</li>
</ul>
</div>
</section>

<section id="projects">
<div class="section-number">04 / PROJECTS</div>
<h2>Some of my work</h2>
<div class="grid">
<div class="card">
<h3>AI Crop Price Forecasting</h3>
<p>An academic project exploring machine learning for crop price prediction.</p>
<p class="muted">Python · Flask · HTML · CSS</p>
<a href="https://github.com/dennis04kirui" target="_blank" rel="noopener">View on GitHub ↗</a>
</div>
<div class="card">
<h3>Portfolio Website</h3>
<p>A personal website built to present my education, practical experience, technical skills and projects.</p>
<p class="muted">Python · Flask · HTML · CSS</p>
<a href="https://github.com/dennis04kirui" target="_blank" rel="noopener">View on GitHub ↗</a>
</div>
</div>
</section>

<section id="education">
<div class="section-number">05 / EDUCATION</div>
<h2>Education</h2>
<div class="card">
<h3>Bachelor of Science in Information Technology</h3>
<p>University of Embu</p>
<p>September 2022 – August 2026</p>
<p>Second Class Honours, Lower Division</p>
</div>
</section>

<section id="cv">
<div class="section-number">06 / MY CV</div>
<h2>Curriculum Vitae</h2>
<p>My CV is available here for viewing or downloading.</p>
{% if cv_exists %}
<div class="buttons">
<a class="btn" href="{{ url_for('view_cv') }}" target="_blank">View CV</a>
<a class="btn secondary" href="{{ url_for('download_cv') }}">Download CV</a>
</div>
{% else %}
<p class="muted">My CV has not been uploaded yet.</p>
{% endif %}
</section>

<section id="contact">
<div class="section-number">07 / CONTACT</div>
<h2>Get in touch</h2>
<p>Email: <a href="mailto:{{ email }}">{{ email }}</a></p>
<p>Phone: <a href="tel:+254704096395">{{ phone }}</a></p>
<p><a href="{{ linkedin }}" target="_blank" rel="noopener">LinkedIn Profile</a></p>
<p><a href="{{ github }}" target="_blank" rel="noopener">GitHub Profile</a></p>
</section>
</main>

<footer>© 2026 Dennis Kipkoech</footer>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(
        PAGE,
        cv_exists=CV_PATH.is_file(),
        email=EMAIL,
        phone=PHONE,
        linkedin=LINKEDIN,
        github=GITHUB
    )


@app.route("/owner-login", methods=["GET", "POST"])
def owner_login():
    if request.method == "POST":
        password = request.form.get("password", "")

        if not UPLOAD_PASSWORD_HASH:
            abort(503, description="Upload password has not been configured.")

        if check_password_hash(UPLOAD_PASSWORD_HASH, password):
            session.clear()
            session["owner_logged_in"] = True
            session["csrf_token"] = secrets.token_urlsafe(32)
            return redirect(url_for("owner_upload"))

        flash("Incorrect password.")

    return render_template_string("""
    <!doctype html>
    <html><head><meta name="viewport" content="width=device-width,initial-scale=1">
    <title>Owner Login</title></head>
    <body style="font-family:Arial;max-width:420px;margin:60px auto;padding:20px">
    <h2>Private CV Upload Login</h2>
    {% with messages = get_flashed_messages() %}
      {% for message in messages %}<p style="color:red">{{ message }}</p>{% endfor %}
    {% endwith %}
    <form method="post">
      <label>Upload password</label>
      <input type="password" name="password" required style="width:100%;padding:12px;margin:12px 0">
      <button style="padding:12px 20px">Log in</button>
    </form>
    </body></html>
    """)


@app.route("/owner-upload", methods=["GET", "POST"])
@owner_required
def owner_upload():
    if request.method == "POST":
        if request.form.get("csrf_token") != session.get("csrf_token"):
            abort(400, description="Invalid form token.")

        file = request.files.get("cv")

        if not file or not file.filename:
            flash("Please select a PDF file.")
        elif Path(secure_filename(file.filename)).suffix.lower() != ".pdf":
            flash("Only PDF files are accepted.")
        else:
            header = file.stream.read(5)
            file.stream.seek(0)

            if header != b"%PDF-":
                flash("The selected file does not appear to be a valid PDF.")
            else:
                file.save(CV_PATH)
                flash("Your CV has been uploaded successfully.")

    return render_template_string("""
    <!doctype html>
    <html><head><meta name="viewport" content="width=device-width,initial-scale=1">
    <title>Upload CV</title></head>
    <body style="font-family:Arial;max-width:500px;margin:50px auto;padding:20px">
    <h2>Upload your CV</h2>
    {% with messages = get_flashed_messages() %}
      {% for message in messages %}<p>{{ message }}</p>{% endfor %}
    {% endwith %}
    <form method="post" enctype="multipart/form-data">
      <input type="hidden" name="csrf_token" value="{{ session.csrf_token }}">
      <label>Select your CV (PDF only)</label><br><br>
      <input type="file" name="cv" accept=".pdf,application/pdf" required>
      <br><br><button type="submit">Upload CV</button>
    </form>
    <p><a href="{{ url_for('owner_logout') }}">Log out</a></p>
    </body></html>
    """)


@app.route("/owner-logout")
@owner_required
def owner_logout():
    session.clear()
    return redirect(url_for("home"))


@app.route("/cv")
def view_cv():
    if not CV_PATH.is_file():
        return "CV has not been uploaded.", 404
    return send_file(CV_PATH, mimetype="application/pdf", as_attachment=False)


@app.route("/cv/download")
def download_cv():
    if not CV_PATH.is_file():
        return "CV has not been uploaded.", 404
    return send_file(
        CV_PATH,
        mimetype="application/pdf",
        as_attachment=True,
        download_name="Dennis_Kipkoech_CV.pdf"
    )


@app.errorhandler(413)
def too_large(error):
    return "File too large. Maximum upload size is 10 MB.", 413


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=False)
