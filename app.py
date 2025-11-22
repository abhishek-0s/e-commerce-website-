from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home_page():

    return render_template('Ecommerce.html')

@app.route('/login')
def login_page():
    
    return render_template('login.html')

@app.route('/products')
def product_page():
    
    return render_template('products.html')


@app.route('/cart')
def card_page():
    
    return render_template('cart.html')



if __name__ == '__main__':
    
    app.run(debug=True)