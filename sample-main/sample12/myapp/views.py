from django.shortcuts import render

# Create your views here.
def counter_view(request):
    count = request.session.get('count', 0)  # get old value
    count += 1                               # increment
    request.session['count'] = count         # save in session

    return render(request, 'myapp/counter.html', {'count': count})