from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app

from app.models import (
    add_student,
    get_students,
    get_student,
    update_student,
    delete_student
)

main = Blueprint("main", __name__)


@main.route("/")
def index():
    students = get_students(current_app.config["DATABASE"])
    return render_template("index.html", students=students)


@main.route("/add", methods=["POST"])
def add():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    registration_number = request.form.get("registration_number", "").strip()
    department = request.form.get("department", "").strip()

    if not all([name, email, registration_number, department]):
        flash("All fields are required.", "error")
        return redirect(url_for("main.index"))

    try:
        add_student(
            current_app.config["DATABASE"],
            name,
            email,
            registration_number,
            department
        )
        flash("Student added successfully!", "success")

    except Exception as error:
        if "UNIQUE constraint failed" in str(error):
            flash("Email or registration number already exists.", "error")
        else:
            flash("Unable to add student.", "error")

    return redirect(url_for("main.index"))


@main.route("/edit/<int:student_id>")
def edit(student_id):
    student = get_student(current_app.config["DATABASE"], student_id)

    if student is None:
        flash("Student not found.", "error")
        return redirect(url_for("main.index"))

    return render_template("edit.html", student=student)


@main.route("/update/<int:student_id>", methods=["POST"])
def update(student_id):
    database = current_app.config["DATABASE"]

    student = get_student(database, student_id)

    if student is None:
        flash("Student not found.", "error")
        return redirect(url_for("main.index"))

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    registration_number = request.form.get("registration_number", "").strip()
    department = request.form.get("department", "").strip()

    if not all([name, email, registration_number, department]):
        flash("All fields are required.", "error")
        return redirect(url_for("main.edit", student_id=student_id))

    try:
        update_student(
            database,
            student_id,
            name,
            email,
            registration_number,
            department
        )
        flash("Student updated successfully!", "success")

    except Exception as error:
        if "UNIQUE constraint failed" in str(error):
            flash("Email or registration number already exists.", "error")
        else:
            flash("Unable to update student.", "error")
        return redirect(url_for("main.edit", student_id=student_id))

    return redirect(url_for("main.index"))


@main.route("/delete/<int:student_id>", methods=["POST"])
def delete(student_id):
    database = current_app.config["DATABASE"]

    if get_student(database, student_id) is None:
        flash("Student not found.", "error")
    else:
        delete_student(database, student_id)
        flash("Student deleted successfully!", "success")

    return redirect(url_for("main.index"))