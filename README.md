# Vehicle Rental Management System (Flask)

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0.3-000000?logo=flask)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite)
![HTML5](https://img.shields.io/badge/HTML5-Frontend-E34F26?logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-Design-1572B6?logo=css3)
![JavaScript](https://img.shields.io/badge/JavaScript-Interactive-F7DF1E?logo=javascript&logoColor=black)
![Project](https://img.shields.io/badge/Project-Full%20Stack-success)

## 📌 Project Overview

The Vehicle Rental Management System is a full-stack web application developed using Python, Flask, SQLite, HTML, CSS and JavaScript. The application is designed to simplify vehicle rental operations by providing an integrated platform for vehicle discovery, customer registration, online reservations, fleet management and administrative monitoring.

The system incorporates an Indian heritage-inspired user interface, combining traditional cultural design elements with modern web development techniques. It features Indian vehicle models, local pickup locations, Indian Rupee (INR) pricing and a responsive website layout.

Customers can browse available vehicles, select rental dates, calculate rental costs, manage their reservations and update their personal profiles. Administrators can manage vehicle inventory, monitor customer bookings, approve reservations and evaluate completed rental revenue.

![Indian Journey Illustration](static/journey.svg)

---

## 🎯 Project Objectives

- Digitize and simplify vehicle rental operations.
- Provide an interactive and user-friendly booking platform.
- Automate rental duration and pricing calculations.
- Prevent overlapping vehicle reservations.
- Maintain organized customer and vehicle records.
- Implement secure authentication and role-based access.
- Improve fleet management and operational efficiency.
- Demonstrate practical full-stack Python development.
- Incorporate Indian cultural elements into modern website design.

---

## ✨ Key Features

### Customer Portal

- Customer registration and login.
- Secure password authentication.
- Interactive vehicle catalogue.
- Vehicle search and category filtering.
- Pickup location filtering.
- Vehicle specification details.
- Date-based vehicle reservations.
- Automatic rental cost calculation.
- Personal customer dashboard.
- Booking history and status tracking.
- Booking cancellation.
- Customer profile management.
- Driving licence information management.

### Administrator Portal

- Role-based administrator authentication.
- Centralized administrative dashboard.
- Vehicle inventory management.
- Add, edit and delete eligible vehicles.
- Enable or disable vehicle availability.
- Customer account monitoring.
- Booking approval and cancellation.
- Rental completion management.
- Completed rental revenue monitoring.
- Fleet and reservation summaries.

### Reservation Management

- Pickup and return date validation.
- Rental duration calculation.
- Vehicle availability verification.
- Overlapping reservation prevention.
- Server-side rental price calculation.
- Pending, confirmed, completed and cancelled booking statuses.
- Customer-specific booking management.

---

## 🇮🇳 Indian Cultural Website Design

The website incorporates an Indian-inspired visual identity that combines traditional aesthetics with modern digital interfaces.

The design includes heritage-inspired geometric patterns, traditional architectural elements, warm colours, original vector illustrations and Indian travel-inspired visuals.

### Colour Palette

| Colour | Hex Code | Purpose |
|--------|----------|---------|
| Forest Green | #173A30 | Primary branding and navigation |
| Saffron | #C65A22 | Buttons and highlights |
| Ivory | #FBF4E5 | Background and content areas |
| Royal Gold | #DAB775 | Decorative elements and accents |

### Design Highlights

- Indian heritage-inspired interface.
- Modern and responsive website layout.
- Indian Rupee currency representation.
- Popular vehicle models in India.
- Indian city-based pickup locations.
- Smooth hover effects and transitions.
- Original SVG illustrations.
- Consistent typography and colour combinations.

---

## 🛠️ Technology Stack

| Technology | Application |
|------------|-------------|
| Python | Backend application development |
| Flask | Web application framework |
| SQLite | Relational database management |
| HTML5 | Website structure |
| CSS3 | Website styling and responsive design |
| JavaScript | Interactive functionality |
| Jinja2 | Dynamic template rendering |
| Werkzeug | Password hashing and authentication |
| SVG | Website illustrations |
| VS Code | Development environment |
| GitHub | Version control and documentation |

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Vehicle Rental Website] --> B[Flask Application]
    B --> C[Authentication Module]
    B --> D[Customer Portal]
    B --> E[Booking Management]
    B --> F[Administrator Portal]
    C --> G[(SQLite Database)]
    D --> G
    E --> G
    F --> G
    B --> H[Jinja2 Templates]
    H --> I[HTML CSS JavaScript]
```

The application follows a Flask application factory architecture with dedicated blueprints for authentication, customer operations, reservation management and administrator operations.

The frontend communicates with the Flask backend, which processes user requests, validates business rules and manages persistent data through SQLite.

---

## 📂 Project Structure

```text
Vehicle_Rental_Management_System/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── rental.db
│
├── static/
│   ├── style.css
│   ├── app.js
│   └── journey.svg
│
└── templates/
    ├── base.html
    ├── home.html
    ├── account.html
    ├── dashboard.html
    ├── vehicles.html
    ├── cards.html
    ├── reserve.html
    ├── bookings.html
    ├── profile.html
    ├── fleet.html
    ├── users.html
    └── error.html
```

The SQLite database is automatically generated when the application starts for the first time.

---

## 🚘 Sample Vehicle Catalogue

| Vehicle | Category | Location | Daily Rental |
|---------|----------|----------|--------------|
| Maruti Suzuki Swift | Hatchback | Coimbatore | ₹1,499 |
| Mahindra Thar | SUV | Jaipur | ₹3,499 |
| Tata Nexon EV | Electric | Bengaluru | ₹2,499 |
| Toyota Innova Hycross | MPV | Chennai | ₹4,299 |
| Honda City | Sedan | Mumbai | ₹2,299 |
| Mahindra Scorpio N | SUV | Delhi | ₹3,799 |

The vehicle inventory and rental prices are demonstration records created for educational and portfolio purposes.

---

## 📊 Administrator Dashboard

The administrator dashboard provides a centralized overview of vehicle rental operations.

### Key Performance Indicators

| KPI | Description |
|-----|-------------|
| Total Vehicles | Number of vehicles registered in the system |
| Available Vehicles | Vehicles enabled for rental |
| Pending Bookings | Reservations awaiting approval |
| Total Customers | Number of registered customer accounts |
| Completed Revenue | Rental value of completed bookings |

The dashboard supports operational decision-making by presenting important fleet, customer and reservation information in a structured format.

---

## 🗄️ Database Management

The application uses SQLite to store and manage customer information, vehicle inventory and booking transactions.

### Users Table

| Column | Description |
|--------|-------------|
| id | Unique customer identifier |
| full_name | Customer name |
| email | Registered email address |
| phone | Contact number |
| license_number | Driving licence information |
| password_hash | Securely hashed password |
| role | Customer or administrator |

### Vehicles Table

| Column | Description |
|--------|-------------|
| id | Unique vehicle identifier |
| name | Vehicle model |
| brand | Vehicle manufacturer |
| model_year | Manufacturing year |
| category | Vehicle category |
| transmission | Manual or automatic |
| fuel_type | Fuel or powertrain type |
| seats | Seating capacity |
| daily_rate | Rental cost per day |
| location | Pickup location |
| license_plate | Vehicle registration number |
| is_available | Vehicle availability status |

### Bookings Table

| Column | Description |
|--------|-------------|
| id | Unique booking identifier |
| user_id | Associated customer |
| vehicle_id | Reserved vehicle |
| start_date | Pickup date |
| end_date | Return date |
| days | Rental duration |
| daily_rate | Daily rental rate |
| total_price | Total rental cost |
| pickup_location | Pickup terminal |
| notes | Additional booking information |
| status | Reservation status |

The database also includes an internal seeded table to prevent repeated initialization of demonstration vehicles.

---

## 🔗 Entity Relationship Diagram

```mermaid
erDiagram
    USERS ||--o{ BOOKINGS : makes
    VEHICLES ||--o{ BOOKINGS : receives
```

The database maintains relationships between customers, vehicles and reservations through foreign keys, ensuring structured and consistent data management.

---

## 💰 Rental Cost Calculation

The system automatically calculates rental duration and total booking cost based on the selected pickup and return dates.

```text
Rental Duration = Return Date - Pickup Date

Total Rental Cost = Rental Duration × Daily Rental Rate
```

### Example

| Parameter | Value |
|-----------|-------|
| Vehicle | Maruti Suzuki Swift |
| Daily Rental Rate | ₹1,499 |
| Rental Duration | 3 Days |
| Total Rental Cost | ₹4,497 |

The rental price is calculated on the server using the rate stored in the database.

The calculation does not include taxes, insurance charges or other additional fees.

---

## 🔄 Application Workflow

```mermaid
flowchart TD
    A[Visit Website] --> B[Register or Login]
    B --> C[Browse Vehicles]
    C --> D[Select Vehicle]
    D --> E[Choose Rental Dates]
    E --> F[Validate Availability]
    F --> G[Calculate Rental Price]
    G --> H[Create Pending Booking]
    H --> I[Administrator Review]
    I --> J[Confirmed Booking]
    I --> K[Cancelled Booking]
    J --> L[Completed Rental]
    J --> K
    L --> M[Revenue Summary]
```

The booking workflow connects customer reservations with administrator approval and rental completion. Customers can also cancel eligible reservations.

---

## 🔐 Security Features

- Password hashing using Werkzeug.
- Session-based user authentication.
- Role-based access control.
- Administrator route protection.
- Parameterized SQL queries.
- CSRF protection for POST requests.
- Booking ownership verification.
- Server-side input validation.
- Duplicate email prevention.
- Overlapping reservation validation.
- Secure server-side rental calculations.
- HTTP-only session cookies.
- Database foreign-key enforcement.

The application is intended as a local educational and portfolio project. Additional security review and production configuration are required before public deployment.

---

## 🚀 Installation and Setup

### Prerequisites

Ensure that the following software is installed:

- Python 3.10 or higher
- pip
- Visual Studio Code
- A modern web browser
- Git (optional)

### Step 1: Download the Project

Download and extract the project ZIP file or clone the GitHub repository.

Open the extracted project folder in Visual Studio Code.

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 3: Install Dependencies

For Windows:

```powershell
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

For macOS or Linux:

```bash
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Step 4: Run the Application

For Windows:

```powershell
.venv\Scripts\python.exe app.py
```

For macOS or Linux:

```bash
python app.py
```

### Step 5: Open the Website

Open the following URL in your web browser:

```text
http://127.0.0.1:5000/
```

The SQLite database and sample vehicle records will be initialized automatically.

---

## 👨‍💼 Administrator Account Setup

Stop the running application and execute the following command.

### Windows

```powershell
.venv\Scripts\python.exe -m flask --app app:create_app create-admin
```

### macOS or Linux

```bash
python -m flask --app app:create_app create-admin
```

Enter the administrator name, email address and password when prompted.

Use a password containing at least eight characters.

Restart the application and sign in using the administrator credentials.

There are no hardcoded default administrator passwords.

---

## 🌐 Application Routes

| Method | Endpoint | Function |
|--------|----------|----------|
| GET | / | Website landing page |
| GET, POST | /auth/login | User authentication |
| GET, POST | /auth/register | Customer registration |
| POST | /auth/logout | User logout |
| GET | /user/dashboard | Customer dashboard |
| GET | /user/vehicles | Vehicle catalogue |
| GET, POST | /user/profile | Customer profile |
| GET | /booking/my | Customer bookings |
| GET, POST | /booking/create | Create booking |
| POST | /booking/<id>/cancel | Cancel booking |
| GET | /admin/dashboard | Administrator dashboard |
| GET, POST | /admin/vehicles | Fleet management |
| POST | /admin/vehicles/<id>/toggle | Update availability |
| POST | /admin/vehicles/<id>/delete | Delete vehicle |
| GET | /admin/bookings | Reservation management |
| POST | /admin/bookings/<id>/status | Update booking status |
| GET | /admin/users | Customer management |

---

## ✅ Application Testing Checklist

The following checklist can be used to verify the application after installation.

- [ ] Customer registration and login.
- [ ] Duplicate email validation.
- [ ] Vehicle catalogue functionality.
- [ ] Vehicle search and filtering.
- [ ] Rental date validation.
- [ ] Automatic rental price calculation.
- [ ] Overlapping reservation prevention.
- [ ] Customer booking cancellation.
- [ ] Administrator authentication.
- [ ] Vehicle addition and editing.
- [ ] Vehicle availability management.
- [ ] Booking approval and completion.
- [ ] Revenue calculation.
- [ ] Unauthorized access prevention.
- [ ] Responsive website layout.
- [ ] User logout functionality.

This checklist represents recommended manual testing activities rather than completed test results.

---

## 📈 Business Applications

The Vehicle Rental Management System demonstrates how digital technology can improve rental service operations.

Potential applications include:

- Car rental agencies.
- Self-drive vehicle rental businesses.
- Travel and tourism companies.
- Corporate vehicle management.
- Fleet management companies.
- Local transportation service providers.
- Airport vehicle rental services.

The system provides a foundation for managing rental transactions, maintaining vehicle records and monitoring operational performance.

---

## 💡 Skills Demonstrated

- Full-Stack Web Development
- Python Programming
- Flask Application Development
- SQLite Database Management
- SQL Queries
- CRUD Operations
- Frontend Development
- Responsive Website Design
- Authentication and Authorization
- Database Schema Design
- Business Logic Implementation
- Data Validation
- Session Management
- Git and GitHub
- Technical Documentation
- Business Process Automation

---

## 🔮 Future Enhancements

- Online payment gateway integration.
- UPI and digital payment support.
- GST invoice generation.
- GPS-based vehicle tracking.
- Google Maps integration.
- Real-time vehicle inventory.
- Customer ratings and reviews.
- Email and SMS notifications.
- Advanced fleet performance analytics.
- Vehicle maintenance scheduling.
- Dynamic pricing models.
- Multilingual website support.
- Tamil and Hindi language options.
- Mobile application development.
- Automated application testing.
- PostgreSQL database migration.
- Cloud deployment.

These features represent potential future development opportunities and are not included in the current implementation.

---

## 📌 Project Outcome

The Vehicle Rental Management System demonstrates the integration of Python programming, web development, database management and business process automation in a practical application.

The project provides a structured platform for managing customer accounts, vehicle availability, rental reservations and administrative operations.

By combining Indian cultural design elements with modern web technologies, the application demonstrates both functional software development and regional user interface customization.

The project serves as a practical portfolio example of full-stack Python development and database-driven business application design.

---

## 🤝 Contributing

Contributions, suggestions and improvements are welcome.

Developers can fork this repository, create a feature branch, implement improvements, test the application locally and submit a pull request.

Do not include passwords, secret keys, real customer information or personal database records in the repository.

---

## 📢 Disclaimer

This project is developed for educational, learning and portfolio demonstration purposes.

All sample vehicle records, registration details, locations and rental prices are illustrative and do not represent verified commercial rental offers.

The project is not affiliated with any vehicle manufacturer or commercial rental company.

---

## ⭐ Acknowledgements

This project was inspired by practical vehicle rental business requirements, Indian cultural heritage and modern full-stack development principles.

Special appreciation to the open-source communities behind Python, Flask, SQLite and other web development technologies.

---

<div align="center">

### Vehicle Rental Management System (Flask)

**Python | Flask | SQLite | HTML | CSS | JavaScript**

*Connecting Indian Cultural Design with Modern Technology.*

⭐ If you find this project useful, consider starring the repository.

</div>
