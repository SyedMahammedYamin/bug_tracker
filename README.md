🐞 Bug Tracker  (Jira-like)

This project is my attempt to build a real-world issue tracking system inspired by tools like Jira, Linear, and ClickUp.

The goal was simple:
👉 Build something practical that real teams could actually use
👉 Learn how professional backend + frontend systems work together

This is not a tutorial project — it’s a working product with authentication, roles, drag-and-drop boards, comments, and ticket assignment.

✨ What This App Does

You can use this app to manage projects and track work inside a team.

🧩 Core Features

Create projects

Add team members to projects

Create tickets / issues

Drag & drop tickets between statuses (like Jira boards)

Assign / unassign tickets to team members

Add comments to tickets

Role-based access control (Admin / Developer / Viewer)

🧠 How It Works (Simple Explanation)

A Project contains multiple Tickets

Each project has members with specific roles

Tickets move through stages:

TODO

IN_PROGRESS

REVIEW

DONE

Only authorized users can:

Create tickets

Assign users

Change status

Everything updates in real-time on the UI

🖥️ Tech Stack
Backend

FastAPI

SQLAlchemy

PostgreSQL

JWT Authentication

Role & permission system

Frontend

React

Axios

@dnd-kit (drag & drop)

Clean, minimal UI

🔐 Authentication & Roles

Users have roles inside a project:

ADMIN

Full control

Manage team

Assign tickets

DEV

Work on tickets

Update status

Assign tickets

VIEWER

Read-only access

This makes the app behave like a real production tool.

📌 Ticket Assignment (Jira-style)

Tickets can be assigned to any project member

Tickets can also be unassigned

Only Admins / Developers can assign tickets

Assignee name is visible directly on the ticket card

💬 Comments System

Each ticket has its own comment thread

Comments are stored in the database

Useful for discussions, uplading bug screenshort, updates

🧪 Why I Built This

I wanted to:

Understand real backend architecture

Learn how permissions & roles work in practice

Build something that feels close to industry tools

Go beyond CRUD and build actual product logic

This project helped me connect:

database design → API design → frontend state → user experience

🚀 How to Run Locally
Backend
# create virtual environment
python -m venv env
env\Scripts\activate on Windows


# install dependencies
pip install -r requirements.txt


# run server
uvicorn app.main:app --reload
Frontend
npm install
npm start

Backend runs on: http://127.0.0.1:8000
Frontend runs on: http://localhost:3000

📈 Project Status

✔ Core features completed
✔ Stable backend & frontend
✔ Ready for demos / interviews

Future improvements (optional):

Ticket priority

Labels / tags

Activity history

Search & filters

🙌 Final Note

This project represents my learning journey into real-world backend & frontend development.

It’s not perfect — but it’s thoughtful, functional, and built with care.

If you’re reviewing this repo:
Thanks for stopping by 🙏
Feel free to explore, clone, or suggest improvements.