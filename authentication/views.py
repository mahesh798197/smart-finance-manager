from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from nandipeta_finance import settings
from django.core.mail import EmailMessage, send_mail
from django.contrib.sites.shortcuts import get_current_site
from django.template.loader import render_to_string
from django.utils.http import urlsafe_base64_decode, urlsafe_base64_encode
from django.utils.encoding import force_bytes
from django.contrib.auth.tokens import PasswordResetTokenGenerator

generate_token = PasswordResetTokenGenerator()

def home(request):
    return render(request, 'authentication/index.html')

def signup(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        first_name = request.POST.get('fname', '').strip()
        last_name = request.POST.get('lname', '').strip()
        email = request.POST.get('email', '').strip()
        password1 = request.POST.get('password1', '')
        password2 = request.POST.get('password2', '')

        # basic validation
        if password1 != password2:
            messages.error(request, "Passwords do not match. Please try again.")
            return redirect('signup')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken. Choose a different one.")
            return redirect('signup')

        if email and User.objects.filter(email=email).exists():
            messages.error(request, "Email address is already registered.")
            return redirect('signup')
        if len(username)>10:
            messages.error(request, "Username must be under 10 characters.")
            return redirect('signup')
        if not username.isalnum():
            messages.error(request, "Username should only contain letters and numbers.")
            return redirect('signup')

        # create the user
        myuser = User.objects.create_user(username=username, email=email, password=password1)
        myuser.first_name=first_name
        myuser.last_name=last_name
        myuser.is_active = False
        myuser.save()
        messages.success(request, "Your account has been successfully created. we have sent you a confirmation email, please confirm your email address to complete the registration process.")

        #welcome email
        subject="Welcome to Smart Finance Manager"
        message="Hello " + myuser.first_name + ",\n\nThank you for signing up for Smart Finance Manager! We are excited to have you on board. We have sent you a confirmation email, please confirm your email address to complete the registration process.\n\nBest regards,\nSmart Finance Manager Team"
        from_email=settings.EMAIL_HOST_USER
        to_list=[myuser.email]
        send_mail(subject, message, from_email, to_list, fail_silently=True)

        #email adress confirmation email
        current_site = get_current_site(request)
        email_subject = "Confirm your email address for Smart Finance Manager"
        email_message = render_to_string('authentication/email_confirmation.html', {
            'name': myuser.first_name,
            'domain': current_site.domain,
            'uid': urlsafe_base64_encode(force_bytes(myuser.pk)),
            'token': generate_token.make_token(myuser),
        })
        email = EmailMessage(
            email_subject,
            email_message,
            settings.EMAIL_HOST_USER,
            [myuser.email],
        )
        email.send()
        return redirect('signin')

    return render(request, 'authentication/signup.html')

def signin(request):
    if request.method == 'POST':
        username = request.POST.get('username', '')
        password1 = request.POST.get('password1', '')
        user = authenticate(username=username, password=password1)

        if user is not None:
            login(request, user)
            fname = user.first_name
            return render(request, 'authentication/dashboard.html', {'fname': fname})
        else:
            messages.error(request, "You entered wrong username or password.")
            return redirect('home')
    return render(request, 'authentication/signin.html')

def signout(request):
    logout(request)
    return render(request, 'authentication/logout.html')

def dashboard(request):
    if not request.user.is_authenticated:
        return redirect('home')
    fname = request.user.first_name
    return render(request, 'authentication/dashboard.html', {'fname': fname})

def activate(request, uidb64, token):
    try:
        uid = force_bytes(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None

    if user is not None and generate_token.check_token(user, token):
        user.is_active = True
        user.save()
        messages.success(request, "Your email has been confirmed. You can now log in.")
        return redirect('signin')
    else:
        messages.error(request, "The confirmation link is invalid or has expired.")
        return redirect('home')