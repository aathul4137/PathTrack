**Overview:**
This is a Django web application for managing airport routes, allowing users to:
Add routes between airports (with position: left/right/straight),
Find the Nth left/right node in routes,
Find the longest route based on duration,
Find the shortest route between two airports.

Users can add routes from one airport to another with a direction and travel time.
Each airport is identified using a short unique code like A, B, or C.
Routes can have directions such as left, right, or straight.
The app can find the Nth route in a specific direction from an airport.
It can also find the longest route based on travel time.
The shortest route between two airports can be easily searched.
Airports are stored only once and reused for multiple routes.
If an airport does not exist, it is created automatically.
Users enter details through simple forms on the website.
The home page allows adding new routes and viewing recent ones.
Separate pages are available for each search feature.
The app prevents invalid entries like same source and destination.
Results are shown in a clear and readable format.
Routes are sorted to make searching faster and easier.
This is a complete, functional Django application that solves all the requirements with clean, maintainable code. 
The system is simple to use but powerful enough for real airport route management scenarios.

