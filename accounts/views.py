from django.shortcuts import render , redirect , get_object_or_404
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login , logout
from django.contrib.auth.decorators import login_required
from .forms import CustomRegistrationForm , DocumentUploadForm
from .models import UserDocument,CustomUser
from django.contrib import messages


def register_user(request):
    if request.method == 'POST':
        form = CustomRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully. Welcome!')
            return redirect('upload_document')
        else:
            messages.error(request, 'Registration failed. Please fix the errors below.')
            print("Form errors:", form.errors.as_json())
    else:
        form = CustomRegistrationForm()
    return render(request, 'users/register.html', {'form': form})


def login_user(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.email}!')
            return redirect('upload_document')
        else:
            messages.error(request, 'Invalid email or password. Please try again.')
            print("Form errors:", form.errors.as_json())
    else:
        form = AuthenticationForm()
    return render(request, 'users/login.html', {'form': form})

@login_required(login_url='login')
def upload_document(request):
    if request.method == 'POST':
        form = DocumentUploadForm(request.POST, request.FILES)
        if form.is_valid():
            doc = form.save(commit=False)
            doc.user = request.user
            doc.save()
            messages.success(request, 'Document uploaded successfully.')
            return redirect('upload_document') 
        else:
            messages.error(request, 'Upload failed. Please try again.')
    else:
        form = DocumentUploadForm()

    documents = UserDocument.objects.filter(user=request.user).order_by('-uploaded_at')
    return render(request, 'users/upload_document.html', {
        'form': form,
        'documents': documents,  # ← always pass documents
    })

@login_required(login_url='login')
def delete_document(request, doc_id):
    doc = get_object_or_404(UserDocument, id=doc_id, user=request.user)
    if request.method == 'POST':
        doc.document.delete()   # deletes file from disk
        doc.delete()            # deletes record from db
        messages.success(request, 'Document deleted successfully.')
    return redirect('upload_document')

def logout_user(request):
    logout(request)
    messages.success(request,"Logged out successfully")
    return redirect('login')

        
    
