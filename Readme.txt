Little Lemon Restaurant Back-End API Capstone Project

This project implements the booking and menu APIs for the Little Lemon restaurant using the Django REST Framework, with user registration and token-based authentication handled via Djoser.

How to Run the Server:
1. Make sure you are in the project folder (containing manage.py).
2. Run: python manage.py runserver
3. The server will start at http://127.0.0.1:8000/

API Endpoints to Test:

1. User Registration:
   - Path: POST http://127.0.0.1:8000/auth/users/
   - Request Body example:
     {
       "username": "customer1",
       "password": "CustomerPass123!"
     }

2. Retrieve Authentication Token (Login):
   - Path: POST http://127.0.0.1:8000/auth/token/login/
   - Request Body example:
     {
       "username": "customer1",
       "password": "CustomerPass123!"
     }
   - Response:
     {
       "auth_token": "your_token_value_here"
     }

3. Table Bookings:
   - Path: GET / POST http://127.0.0.1:8000/api/bookings/
   - Note: This endpoint requires token authentication. Add the following header to subsequent requests in Insomnia/Postman:
     Authorization: Token <your_token_value>
   - POST Request Body example:
     {
       "first_name": "John Doe",
       "reservation_date": "2026-07-01",
       "reservation_slot": 12
     }

4. Menu Items:
   - Path: GET / POST http://127.0.0.1:8000/api/menu/
   - Path (Single Item): GET / PUT / DELETE http://127.0.0.1:8000/api/menu/<id>
   - POST Request Body example:
     {
       "name": "Lemon Dessert",
       "price": 10,
       "menu_item_description": "A delicious sweet and sour dessert."
     }

Unit Tests:
- You can run the unit tests with the command:
  python manage.py test
