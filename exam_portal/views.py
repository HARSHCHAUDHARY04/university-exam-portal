from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import ExamForm

@login_required
def dashboard(request):
    return render(request, 'exam_portal/dashboard.html')

@login_required
def fill_form(request):
    if request.method == 'POST':
        form = ExamForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success')
    else:
        form = ExamForm()
    return render(request, 'exam_portal/fill_form.html', {'form': form})

@login_required
def success(request):
    return render(request, 'exam_portal/success.html')
