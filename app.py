from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = 'vehicle_mart_secret'

vehicles = [
    {'id': 1, 'type': 'car', 'make': 'Toyota', 'model': 'Corolla', 'year': 2018, 'price': 1000000, 'image': 'https://via.placeholder.com/300x200/FF6B6B/FFFFFF?text=Corolla+₹10L'},
    {'id': 2, 'type': 'car', 'make': 'Honda', 'model': 'Civic', 'year': 2019, 'price': 1150000, 'image': 'https://via.placeholder.com/300x200/4ECDC4/FFFFFF?text=Civic+₹11.5L'},
    {'id': 3, 'type': 'car', 'make': 'Ford', 'model': 'Focus', 'year': 2017, 'price': 750000, 'image': 'https://via.placeholder.com/300x200/45B7D1/FFFFFF?text=Focus+₹7.5L'},
    {'id': 4, 'type': 'car', 'make': 'Hyundai', 'model': 'Elantra', 'year': 2020, 'price': 1300000, 'image': 'https://via.placeholder.com/300x200/F7DC6F/000000?text=Elantra+₹13L'},
    {'id': 5, 'type': 'car', 'make': 'Nissan', 'model': 'Altima', 'year': 2016, 'price': 900000, 'image': 'https://via.placeholder.com/300x200/96CEB4/FFFFFF?text=Altima+₹9L'},
    {'id': 6, 'type': 'bike', 'make': 'Yamaha', 'model': 'MT-07', 'year': 2021, 'price': 620000, 'image': 'https://via.placeholder.com/300x200/FFA726/000000?text=MT-07+₹6.2L'},
    {'id': 7, 'type': 'bike', 'make': 'Honda', 'model': 'CBR650R', 'year': 2020, 'price': 700000, 'image': 'https://via.placeholder.com/300x200/42A5F5/FFFFFF?text=CBR650R+₹7L'},
    {'id': 8, 'type': 'bike', 'make': 'Kawasaki', 'model': 'Ninja 650', 'year': 2019, 'price': 580000, 'image': 'https://via.placeholder.com/300x200/AB47BC/FFFFFF?text=Ninja+₹5.8L'},
    {'id': 9, 'type': 'bike', 'make': 'Suzuki', 'model': 'GSX-8S', 'year': 2022, 'price': 790000, 'image': 'https://via.placeholder.com/300x200/26A69A/FFFFFF?text=GSX-8S+₹7.9L'},
    {'id': 10, 'type': 'bike', 'make': 'BMW', 'model': 'F900R', 'year': 2021, 'price': 910000, 'image': 'https://via.placeholder.com/300x200/EC407A/FFFFFF?text=F900R+₹9.1L'},
]

@app.route('/')
@app.route('/search')
def index():
    filter_type = request.args.get('type', 'all').lower()
    min_price_str = request.args.get('min_price', '')
    max_price_str = request.args.get('max_price', '')
    min_price = float(min_price_str) if min_price_str else 0
    max_price = float(max_price_str) if max_price_str else float('inf')

    filtered_vehicles = [
        v for v in vehicles 
        if (filter_type == 'all' or v['type'] == filter_type) and min_price <= v['price'] <= max_price
    ]
    return render_template(
        'index.html', 
        vehicles=filtered_vehicles, 
        filter_type=filter_type, 
        min_price=min_price_str, 
        max_price=max_price_str
    )

@app.route('/contact', methods=['POST'])
def contact():
    name = request.form['name']
    email = request.form['email']
    message = request.form['message']
    flash(f"Thank you, {name}! Your inquiry has been received. We'll contact you at {email}.")
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
