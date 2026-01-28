from django.shortcuts import render, redirect
from django.db.models import Max, Min
from django.db.models import Q
from .models import Route, Airport
from .forms import RouteForm, SearchNthForm

def home(request):
    #Home page with all functionality
    context = {}
    
    # Add route form
    if request.method == 'POST':
        form = RouteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = RouteForm()
    
    context['form'] = form
    context['routes'] = Route.objects.all()[:10]  # Show latest 10
    context['airports'] = Airport.objects.all()
    
    return render(request, 'home.html', context)

def find_nth_node(request):
    #Find the Nth left or right node in routes
    nth_node = None
    total_nodes = 0
    
    if request.method == 'GET' and 'N' in request.GET:
        form = SearchNthForm(request.GET)
        if form.is_valid():
            N = form.cleaned_data['N']
            position = form.cleaned_data['position']
            source_airport = form.cleaned_data['source_airport']
            
            # Build query
            routes = Route.objects.all()
            if position:
                routes = routes.filter(position=position)
            if source_airport:
                routes = routes.filter(source__code=source_airport.upper())
            
            # Order by source and position
            routes = routes.order_by('source__code', 'position', 'duration')
            total_nodes = routes.count()
            
            if 0 < N <= total_nodes:
                nth_node = routes[N-1]  # Get Nth node (0-indexed)
    else:
        form = SearchNthForm()
    
    return render(request, 'nth_node.html', {
        'form': form,
        'nth_node': nth_node,
        'total_nodes': total_nodes,
    })

def longest_node(request):
    #Find the longest node based on duration
    # Find maximum duration
    max_duration = Route.objects.aggregate(Max('duration'))['duration__max']
    
    if max_duration:
        longest_routes = Route.objects.filter(duration=max_duration)
    else:
        longest_routes = []
    
    return render(request, 'longest.html', {
        'longest_routes': longest_routes,
        'max_duration': max_duration,
    })

def shortest_between(request):
    #Find the shortest node between two airports
    shortest_route = None
    all_routes_between = []
    
    if request.method == 'GET' and 'airport1' in request.GET and 'airport2' in request.GET:
        airport1 = request.GET.get('airport1', '').upper()
        airport2 = request.GET.get('airport2', '').upper()
        
        # Find all routes between the two airports (both directions)
        routes = Route.objects.filter(
            Q(source__code=airport1, destination__code=airport2) |
            Q(source__code=airport2, destination__code=airport1)
        ).order_by('duration')
        
        if routes.exists():
            shortest_route = routes.first()
            all_routes_between = routes
    
    return render(request, 'shortest_between.html', {
        'shortest_route': shortest_route,
        'all_routes_between': all_routes_between,
        'airports': Airport.objects.all(),
    })