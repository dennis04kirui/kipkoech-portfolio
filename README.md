Dennis Kipkoech | Personal Portfolio

A personal portfolio website developed using Python and Flask to present my background in Information Technology, technical skills, practical experience and software projects.

About the Project

This website serves as my professional online portfolio. It provides an overview of my education, IT experience, technical capabilities and selected projects.

I built it to demonstrate my interest in web development and my ability to apply programming skills to practical projects.

Features

- Professional personal introduction.
- About section and educational background.
- Technical skills and work experience.
- Selected software and academic projects.
- Contact information and professional links.
- CV viewing and download.
- Responsive layout for mobile and desktop screens.
- Protected CV management area.

Technologies Used

Technology| Purpose
Python| Backend programming
Flask| Web application framework
HTML| Page structure
CSS| Styling and responsive layout
JavaScript| Frontend interactions
Gunicorn| Production application server
Git and GitHub| Version control and source code hosting
Render| Application deployment

Project Structure

kipkoech-portfolio/
│
├── app.py
├── requirements.txt
├── .gitignore
│
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── script.js
│   └── files/
│       └── Dennis_Kipkoech_CV.pdf
│
└── templates/
    └── index.html

Running Locally

Clone the repository:

git clone https://github.com/dennis04kirui/kipkoech-portfolio.git

Enter the project directory:

cd kipkoech-portfolio

Install dependencies:

pip install -r requirements.txt

Configure the required environment variables:

SECRET_KEY=your-secret-key
UPLOAD_PASSWORD_HASH=your-password-hash

Run the application:

python app.py

Open your browser at:

http://127.0.0.1:5000

Deployment

The application is deployed using Render with Gunicorn as the production server.

Developer

Dennis Kipkoech

BSc Information Technology Graduate

- GitHub: https://github.com/dennis04kirui
- LinkedIn: https://www.linkedin.com/in/dennis-kipkoech-a8b60a335
- Email: sinnediurik@gmail.com

Purpose

This project is part of my practical learning in Python programming, web application development and deployment. I continue to improve it as I develop my technical skills.

---

Built and maintained by Dennis Kipkoech.
