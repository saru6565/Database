from django.shortcuts import render
from .models import PesticideEntry
from django.db.models import Q

#existing views
def home(request):
    return render(request, 'pbapp/home.html')
def about(request):
    return render(request, 'about.html') #has to match file name exactly
def pesticides(request):
    return render(request, 'pesticide.html')

def microOrganisms(request):
    microorganisms = PesticideEntry.objects.all()
    return render(request, 'pbapp/microorganisms.html', {"microorganisms": microorganisms})

def submitWork(request):
    return render(request, 'pbapp/submit_work.html')

# SUBMIT PANNEL
def createProject(request):
    form = ProjectForm()

    if request.method == "POST":
        form = ProjectForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('projects')

    context = {"form":form}
    return render(request, "projects/project_form.html", context)

# NEW SEARCH VIEW
def search_results(request):
    query = request.GET.get('q')
    results = PesticideEntry.objects.filter(
        Q(pesticide__icontains=query) |
        Q(microorganism__icontains=query) |
        Q(gene__icontains=query) |
        Q(enzyme__icontains=query)
    )
    return render(request, 'search_results.html', {'query': query, 'results': results})
# Creating my views here.
