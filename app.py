from flask import Flask, render_template, request
from rag_system import ask_question

app = Flask(__name__)

# -----------------------
# HOME PAGE
# -----------------------

@app.route("/")
def home():
    return render_template("index.html")


# -----------------------
# CHATBOT ROUTE
# -----------------------

@app.route("/ask", methods=["POST"])
def ask():

    question = request.form["question"]

    answer = ask_question(question)

    return render_template(
        "index.html",
        question=question,
        answer=answer
    )


# -----------------------
# EMAIL GENERATOR
# -----------------------

@app.route("/email", methods=["POST"])
def email():

    email_type = request.form["email_type"]

    if email_type == "certificate":

        generated_email = """

Subject: Certificate Request

Dear Administration,

I would like to request a university certificate.

Name:
Student ID:

Thank you.
"""

    elif email_type == "internship":

        generated_email = """

Subject: Internship Request

Dear Administration,

I would like to request approval for my internship.

Name:
Student ID:
Company:

Thank you.
"""

    elif email_type == "absence":

        generated_email = """

Subject: Absence Justification

Dear Professor,

I would like to justify my absence.

Name:
Student ID:
Date:

Attached is my medical certificate.

Thank you.
"""

    else:

        generated_email = "No email generated"


    return render_template(
        "index.html",
        email=generated_email
    )


# -----------------------

if __name__ == "__main__":
    app.run(debug=True)