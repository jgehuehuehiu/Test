import os
from flask import Flask, render_template, request, redirect
from vercel_kv import KV

app = Flask(__name__)
kv = KV()

# Configuration
ADMIN_COOKIE_NAME = "access_token"
ADMIN_COOKIE_VALUE = "alpha-99-zebra"
DEFAULT_IMAGE = "https://via.placeholder.com/600x400"

@app.route('/')
def index():
    # 1. Fetch the image URL from the database (or use default if empty)
    current_image = kv.get("portfolio_image") or DEFAULT_IMAGE
    
    # 2. Check for the secret cookie
    user_cookie = request.cookies.get(ADMIN_COOKIE_NAME)
    is_admin = (user_cookie == ADMIN_COOKIE_VALUE)
    
    return render_template('index.html', 
                           image_url=current_image, 
                           is_admin=is_admin)

@app.route('/update-image', methods=['POST'])
def update_image():
    # Security check
    if request.cookies.get(ADMIN_COOKIE_NAME) != ADMIN_COOKIE_VALUE:
        return "Access Denied", 403

    new_url = request.form.get('new_url')
    if new_url:
        # 3. Save the new URL permanently to KV storage
        kv.set("portfolio_image", new_url)
        
    return redirect('/')