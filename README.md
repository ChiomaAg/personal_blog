# Personal Blog Platform – Flask-Based Article Management System

## Overview

This project is a lightweight personal blog application built using Python's Flask framework. It allows users (specifically an admin) to log in, create new articles, and view them in a styled, user-friendly interface. Articles are stored as individual JSON files and rendered dynamically through the front-end.

This app was developed from scratch with pure HTML, CSS, and Flask. It does not use external front-end libraries like Bootstrap or Material UI, in order to maintain full control over layout and design decisions. This allows for deeper understanding of DOM manipulation, CSS box model, and responsive behavior.

## Features

- Admin login with session-based authentication
- Article creation form (title, publishing date, content)
- Article view page styled as a reading interface
- JSON file-based backend storage for posts
- Dynamic routing for article links
- Styled with custom CSS using no frameworks
- Visual design with responsive, accessible layout in mind

---

## Technologies Used

| Tech | Description |
|------|-------------|
| **Python** | Programming language used for backend logic |
| **Flask** | Lightweight web framework for routing and templating |
| **HTML5** | Markup for structure and forms |
| **CSS3** | Custom styling for layout, forms, buttons, and page structure |
| **JSON** | Lightweight file-based format to store each article individually |


## Article Storage Format

Each article is stored in the `articles/` directory as a `.json` file using the format:

```json
{
  "title": "Article Title",
  "date": "YYYY-MM-DD",
  "content": "Full body content of the article goes here."
}
The filename is auto-generated based on the date and title:
YYYY-MM-DD_Title.json

Setup Instructions
1. Clone the Repository
bash
Copy code
git clone https://github.com/yourusername/flask-blog-platform.git
cd flask-blog-platform
2. Create a Virtual Environment (Optional but Recommended)
bash
Copy code
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
3. Install Dependencies
bash
Copy code
pip install flask
4. Run the App
bash
Copy code
python app.py
Visit http://127.0.0.1:5000 in your browser.

Credentials
Currently, login is hardcoded for demo purposes:

Username: admin

Password: password

Once authenticated, you will be redirected to the admin dashboard.


Known Limitations
Only one user (admin) is supported

No CSRF protection (suitable for demo use only)

Content is not paginated or searchable

No persistent database

No image uploads or media embeds

License
This project is for educational and portfolio purposes. You are free to use or modify it, but please provide attribution.

Author
Chioma Agosi
Backend Engineer in training with strong interest in full-stack development and hands-on design.

Project idea from:https://roadmap.sh/projects/personal-blog

If you'd like to collaborate, give feedback, or view more projects, please get in touch.