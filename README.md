# booking_2
🏨 Hotel Booking API
A powerful backend service for hotel booking, built with Django and Django REST Framework. It supports user roles, hotel and room management, multilingual content, booking logic with date validation, reviews, JWT authentication, and more.


Features
🔐 JWT authentication (register, login, logout)

👤 User roles: client, hotel owner, admin

🏨 Hotel and room management (CRUD)

📅 Booking system with date conflict validation

⭐ Review system with 1–5 rating

🌍 Multilingual support via django-modeltranslation

📸 Image upload for hotels and rooms

🔍 Filtering, search, and sorting

📄 Swagger documentation via drf-yasg

🛡️ Role-based access control

🔗 Social login (Google, GitHub)


# Clone the repository
git clone https://github.com/your-username/hotel-booking-api.git
cd hotel-booking-api

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Apply migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run the server
python manage.py runserver


📬 Contact
Developer: Aziat