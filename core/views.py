import os
from django.conf import settings
from django.contrib import messages
from django.http import FileResponse, Http404
from django.shortcuts import render, redirect
from .models import Profile, SkillCategory, Project, Education, Certification, ContactMessage


def home(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        message_text = request.POST.get('message', '').strip()

        if name and email and message_text:
            ContactMessage.objects.create(
                name=name,
                email=email,
                message=message_text
            )
            messages.success(request, 'Message sent successfully! I will get back to you soon.')
            return redirect('/#contact')
        else:
            messages.error(request, 'Please fill in all fields before sending.')

    profile_obj = Profile.objects.first()
    if profile_obj:
        profile = profile_obj
    else:
        profile = {
            'name': 'VISHWA M',
            'role': 'Python Full Stack Developer',
            'location': 'Coimbatore, Tamil Nadu',
            'phone': '+91 6379456078',
            'email': 'vishvam051@gmail.com',
            'github': 'https://github.com/vishwa0310',
            'summary': (
                'Motivated Python Full Stack Developer with strong knowledge of Python and backend development '
                'using Django, FastAPI, and REST APIs. Skilled in developing responsive and user-friendly web '
                'interfaces using HTML5, CSS3, Bootstrap, JavaScript, and React.js. Familiar with MySQL and '
                'MongoDB database management. Experienced in developing full-stack web applications independently, '
                'integrating frontend and backend components, and building RESTful APIs. Strong problem-solving, '
                'debugging, and analytical skills with a passion for learning new technologies.'
            ),
        }

    skills_qs = SkillCategory.objects.all()
    if skills_qs.exists():
        skills = [{'category': s.category, 'items': s.get_items_list()} for s in skills_qs]
    else:
        skills = [
            {'category': 'Programming', 'items': ['Python', 'JavaScript']},
            {'category': 'Backend', 'items': ['Django', 'FastAPI', 'REST API']},
            {'category': 'Frontend', 'items': ['HTML', 'CSS', 'Bootstrap', 'React.js']},
            {'category': 'Databases', 'items': ['MySQL', 'MongoDB']},
            {'category': 'Tools', 'items': ['Git', 'GitHub', 'Postman', 'VS Code']},
        ]

    projects_qs = Project.objects.all()
    if projects_qs.exists():
        projects = [
            {
                'title': p.title,
                'role': p.role,
                'tech': p.get_tech_list(),
                'highlights': p.get_highlights_list(),
                'github': p.github,
            }
            for p in projects_qs
        ]
    else:
        projects = [
            {
                'title': 'E-Commerce Web Application',
                'role': 'Python Full Stack Developer',
                'tech': [
                    'Python', 'Django', 'Django REST Framework',
                    'HTML', 'CSS', 'Bootstrap', 'JavaScript',
                    'React.js', 'MongoDB'
                ],
                'highlights': [
                    'Designed and developed a full-stack E-Commerce Web Application using Django REST Framework, React.js, and MongoDB.',
                    'Implemented secure user registration and login functionality using JWT authentication.',
                    'Developed REST APIs for product management, categories, shopping cart, wishlist, and order processing.',
                    'Created responsive frontend pages using React.js, HTML, CSS, Bootstrap 5, and JavaScript.',
                    'Integrated MongoDB using MongoEngine to store and manage users, products, carts, and order information.',
                    'Implemented product search, filtering, product details, and shopping cart functionality.',
                    'Integrated Cash on Delivery and Razorpay Test Mode for payment processing.',
                    'Developed Admin Dashboard for managing products, categories, customers, and orders.',
                    'Integrated frontend components with backend REST APIs using Axios.',
                    'Performed API testing using Postman and handled application errors during development.',
                ],
                'github': 'https://github.com/vishwa0310',
            },
            {
                'title': 'Online Job Portal',
                'role': 'Python Full Stack Developer',
                'tech': [
                    'Python', 'FastAPI', 'REST API', 'React.js',
                    'HTML', 'CSS', 'Bootstrap', 'JavaScript', 'MySQL'
                ],
                'highlights': [
                    'Developed a full-stack Online Job Portal to connect job seekers with recruiters.',
                    'Built backend services and REST APIs using Python and FastAPI.',
                    'Developed responsive user interfaces using React.js, HTML5, CSS3, and Bootstrap 5.',
                    'Implemented user registration, login, and authentication functionality.',
                    'Enabled recruiters to post, update, and manage job vacancies.',
                    'Enabled job seekers to search, filter, and apply for suitable job opportunities.',
                    'Integrated MySQL database to manage user profiles, job listings, and applications.',
                    'Implemented resume upload functionality for job seekers.',
                    'Developed job application tracking to monitor application statuses.',
                    'Tested REST APIs using Postman and debugged application issues.',
                ],
                'github': 'https://github.com/vishwa0310',
            },
        ]

    education = Education.objects.first() or {
        'degree': 'B.Com (Computer Applications)',
        'university': 'Madurai Kamaraj University',
        'period': '2023 - 2026',
        'cgpa': '6.88',
    }

    certification = Certification.objects.first() or {
        'title': 'Python Full Stack Certification',
        'issuer': 'Yuva Sakthi Academy, Coimbatore',
        'period': 'June 2026 - November 2026',
    }

    context = {
        'profile': profile,
        'skills': skills,
        'projects': projects,
        'education': education,
        'certification': certification,
    }
    return render(request, 'core/index.html', context)


def download_resume(request):
    profile = Profile.objects.first()
    if profile and profile.resume and os.path.exists(profile.resume.path):
        return FileResponse(
            open(profile.resume.path, 'rb'),
            as_attachment=True,
            filename='Vishwa_M_Python_Full_Stack_Resume.pdf'
        )

    file_path = os.path.join(settings.BASE_DIR, 'static', 'files', 'Vishwa_M_Resume.pdf')
    if os.path.exists(file_path):
        return FileResponse(
            open(file_path, 'rb'),
            as_attachment=True,
            filename='Vishwa_M_Python_Full_Stack_Resume.pdf'
        )
    raise Http404("Resume file not found. Upload it in Admin or place it in static/files/Vishwa_M_Resume.pdf")