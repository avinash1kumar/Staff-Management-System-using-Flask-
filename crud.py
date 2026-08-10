from flask import Flask, render_template, url_for, request, flash, redirect
from flask_sqlalchemy import SQLAlchemy

crud_app = Flask(__name__)
crud_app.secret_key = "this is app"


crud_app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///staff_list.db"
db = SQLAlchemy(crud_app)


@crud_app.route("/")
def home():
    return render_template("index.html")

# ========= Create ==========
@crud_app.route("/add-staff", methods=["POST"])
def add_staff():
    name = request.form.get("name")
    address = request.form.get("address")
    phone = request.form.get("phone")
    city = request.form.get("city")
    
    # if not name or not address or not phone or not city:
    #     flash("Please fill all the input fields")
    #     return redirect(url_for('home'))
    
    staff_list = Staff(name=name, address=address, phone=phone, city=city)
    
    db.session.add(staff_list)
    db.session.commit()
    
    flash("Data added")
    return redirect(url_for("home"))

# ========== Read ============
@crud_app.route("/staff")
def show_staff():
    staff = Staff.query.all()
    return render_template("staff.html", staff=staff)

# ========== Update ==========
# @crud_app.route("/updated_data")
# def update_data():
#     staff = Staff.query.get(6)

#     if staff:
#         staff.address = "dharampura"
#         db.session.commit()
#         return "Updated successfully"

#     return "Staff not found"

# ========== Dynamic Update ===========
@crud_app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_staff(id):
    staff = Staff.query.get(id)
    
    if not staff:
        return "staff not found"
    
    if request.method=="POST":
        staff.name = request.form.get("name")
        staff.address = request.form.get("address")
        staff.phone = request.form.get("phone")
        staff.city = request.form.get("city")
        
        db.session.commit()
        
        flash("Staff updated successfully")
        return redirect(url_for("edit_staff", id=id))
    
    return render_template("edit.html", staff=staff)
        

# ========= Delete ===========
# @crud_app.route("/delete_staff")
# def delete_staff():
#     staff = Staff.query.get(6)
    
#     if staff:
#         db.session.delete(staff)
#         db.session.commit()
#         return "Staff get deleted"
    
#     return "Staff not found"

# =========== Dynamic route for Delete ===========
@crud_app.route("/delete/<int:id>")
def delete_staff(id):
    staff = Staff.query.get(id)
    
    if staff:
        db.session.delete(staff)
        db.session.commit()
        return redirect(url_for('show_staff'))
    else:
        return "Staff not found"
    
    

# Database operations

# create a model
class Staff(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(50))
    address = db.Column(db.String(100))
    phone = db.Column(db.String(15))
    city = db.Column(db.String(30))
    
with crud_app.app_context():
    db.create_all()
    
    
    
if __name__ == "__main__":
    crud_app.run(debug=True)
