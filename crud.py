from flask import Flask, render_template, url_for, request, flash, redirect
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.exc import IntegrityError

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
    name = request.form.get("name").strip()
    address = request.form.get("address").strip()
    phone = request.form.get("phone").strip()
    city = request.form.get("city").strip()
    
    if not name or not address or not phone or not city:
        flash("Please fill all the input fields")
        return redirect(url_for('home'))
    
    # Name validation
    # if name.i
    
    # Phone number validation
    if not phone.isdigit():
        flash("Phone number must contains only digits")
        return redirect(url_for("home"))
    
    # Phone number length
    if len(phone) != 10:
        flash("Phone number should be of 10 digits")
        return redirect(url_for("home"))
    
    existing_staff = Staff.query.filter_by(phone=phone).first()
    if existing_staff:
        flash("Phone number already exists")
        return redirect(url_for("home"))
    
    staff_list = Staff(name=name.title(), address=address, phone=phone, city=city)
    
    try:
        db.session.add(staff_list)
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        flash("Phone number already exists")
        return redirect(url_for("home"))
    
    flash("Data added")
    return redirect(url_for("home"))

# ========== Read ============
@crud_app.route("/staff")
def show_staff():
    staff = Staff.query.order_by(Staff.name).all()
    # staff = Staff.query.all()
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
        name = request.form.get("name")
        address = request.form.get("address")
        phone = request.form.get("phone")
        city = request.form.get("city")
        
        if not name or not address or not phone or not city:
            flash("Please fill all the inputs fields")
            return redirect(url_for("edit_staff", id=id))
        
        if not phone.isdigit():
            flash("Phone number must contain only digits")
            return redirect(url_for("edit_staff", id=id))
        
        if len(phone) != 10:
            flash("Phone number should contain 10 digits")
            return redirect(url_for("edit_staff", id=id))
        
        existing_staff = Staff.query.filter(
            Staff.phone == phone,
            Staff.id != id
        ).first()

        if existing_staff:
            flash("Phone number already exists")
            return redirect(url_for("edit_staff", id=id))
            
        staff.name = name.title()
        staff.address = address
        staff.phone = phone
        staff.city = city
        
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
    phone = db.Column(db.String(15) , unique=True)
    city = db.Column(db.String(30))
    
with crud_app.app_context():
    db.create_all()
    # total_staff = Staff.query.count()
    # print(f"total_staff: {total_staff}")
    # total_staffOfPatna = Staff.query.filter_by(city="Patna").count()
    # print(f"staffOfPatna: {total_staffOfPatna}")
    # staffNameInAssorder = Staff.query.order_by(Staff.name).all()
    # for staff in staffNameInAssorder:
    #     print(repr(staff.name))
    
    
    
    
if __name__ == "__main__":
    crud_app.run(debug=True)
