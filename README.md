# Online Grocery Shopping System – Source Code Snippets

These are starter/demo snippets aligned with the SRS project plan:
- Frontend: HTML, CSS, JavaScript (Bootstrap can be added for responsive components)
- Backend: Python Flask
- Database: MySQL

## Files
- `index.html` – grocery storefront page
- `style.css` – page styling
- `script.js` – product search and cart demonstration
- `app.py` – sample Flask API to list products and create orders
- `database.sql` – database and table creation statements

## Run the frontend
Open `index.html` in a browser.

## Run the backend
1. Install Python 3.
2. Install packages: `pip install flask mysql-connector-python`
3. Run `database.sql` in MySQL.
4. Set `DB_HOST`, `DB_USER`, `DB_PASSWORD`, and `DB_NAME` environment variables as needed.
5. Run: `python app.py`

The Flask API provides:
- `GET /api/products`
- `POST /api/orders`

Example JSON for creating an order:
```json
{
  "customer_id": 1,
  "payment_method": "COD",
  "items": [
    {"product_id": 1, "quantity": 2}
  ]
}
```

## Important
This is an educational starter project, not a production-ready application. Add password hashing and login/session handling, input validation, CSRF protection, authorization for admin/delivery roles, secure payment-gateway integration, and proper error handling before real deployment. Do not commit database passwords, API keys, or other secrets to GitHub.
