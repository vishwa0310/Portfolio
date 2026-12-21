import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio_project.settings')
django.setup()

from core.models import Profile, Education, Certification, Project, SkillCategory

# 1. Profile (Exact from your screenshot)
Profile.objects.all().delete()
Profile.objects.create(
    name="VISHWA M",
    role="Python Full Stack Developer",
    location="Coimbatore, Tamil Nadu",
    phone="+91 6379456078",
    email="vishvam051@gmail.com",
    focus="Django, FastAPI, React.js, REST APIs",
    summary=(
        "Motivated Python Full Stack Developer with strong knowledge of Python and "
        "backend development using Django, FastAPI, and REST APIs. Skilled in developing "
        "responsive and user-friendly web interfaces using HTML5, CSS3, Bootstrap, "
        "JavaScript, and React.js. Familiar with MySQL and MongoDB database "
        "management. Experienced in developing full-stack web applications "
        "independently, integrating frontend and backend components, and building "
        "RESTful APIs. Strong problem-solving, debugging, and analytical skills with a "
        "passion for learning new technologies."
    ),
)

# 2. Education (Exact from your screenshot)
Education.objects.all().delete()
Education.objects.create(
    degree="B.Com (Computer Applications)",
    university="Madurai Kamaraj University",
    period="2023 - 2026",
    cgpa="6.88",
)

# 3. Certification (Exact from your screenshot)
Certification.objects.all().delete()
Certification.objects.create(
    title="Python Full Stack Certification",
    issuer="Yuva Sakthi Academy, Coimbatore",
    period="June 2026 - November 2026",
)

# 4. Projects (Exact 2 Projects, bullet points & tech tags from your screenshots)
Project.objects.all().delete()

projects_data = [
    {
        "title": "E-Commerce Web Application",
        "role": "Python Full Stack Developer",
        "tech": "Python, Django, Django REST Framework, HTML, CSS, Bootstrap, JavaScript, React.js, MongoDB",
        "highlights": "\n".join([
            "Designed and developed a full-stack E-Commerce Web Application using Django REST Framework, React.js, and MongoDB.",
            "Implemented secure user registration and login functionality using JWT authentication.",
            "Developed REST APIs for product management, categories, shopping cart, wishlist, and order processing.",
            "Created responsive frontend pages using React.js, HTML, CSS, Bootstrap 5, and JavaScript.",
            "Integrated MongoDB using MongoEngine to store and manage users, products, carts, and order information.",
            "Implemented product search, filtering, product details, and shopping cart functionality.",
            "Integrated Cash on Delivery and Razorpay Test Mode for payment processing.",
            "Developed Admin Dashboard for managing products, categories, customers, and orders.",
            "Integrated frontend components with backend REST APIs using Axios.",
        ]),
        "github": "https://github.com/vishwa0310",
    },
    {
        "title": "Online Job Portal",
        "role": "Python Full Stack Developer",
        "tech": "Python, FastAPI, REST API, React.js, HTML, CSS, Bootstrap, JavaScript, MySQL",
        "highlights": "\n".join([
            "Developed a full-stack Online Job Portal to connect job seekers with recruiters.",
            "Built backend services and REST APIs using Python and FastAPI.",
            "Developed responsive user interfaces using React.js, HTML5, CSS3, and Bootstrap 5.",
            "Implemented user registration, login, and authentication functionality.",
            "Enabled recruiters to post, update, and manage job vacancies.",
            "Enabled job seekers to search, filter, and apply for suitable job opportunities.",
            "Integrated MySQL database to manage user profiles, job listings, and applications.",
            "Implemented resume upload functionality for job seekers.",
            "Developed job application tracking to monitor application statuses.",
            "Tested REST APIs using Postman and debugged application issues.",
        ]),
        "github": "https://github.com/vishwa0310",
    },
]

for p in projects_data:
    Project.objects.create(
        title=p["title"],
        role=p["role"],
        tech=p["tech"],
        highlights=p["highlights"],
        github=p["github"],
    )

# 5. Skill Categories (Exact from your screenshot & matching your model fields)
SkillCategory.objects.all().delete()

skills_data = [
    {"category": "Programming", "items": "Python, JavaScript", "order": 1},
    {"category": "Backend", "items": "Django, FastAPI, REST API", "order": 2},
    {"category": "Frontend", "items": "HTML, CSS, Bootstrap, React.js", "order": 3},
    {"category": "Databases", "items": "MySQL, MongoDB", "order": 4},
    {"category": "Tools", "items": "Git, GitHub, Postman, VS Code", "order": 5},
]

for s in skills_data:
    SkillCategory.objects.create(
        category=s["category"],
        items=s["items"],
        order=s["order"],
    )

print("All portfolio data seeded successfully!")