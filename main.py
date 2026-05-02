import math
import turtle

class UniversalGravity:
    G = 0.1 #This is the float that works best with the simulation. Calamity happens with different values.

class Sun:
    def __init__(self, name, radius, mass, temp, x=0.0, y=0.0):
        self.name = name
        self.radius = radius
        self.mass = mass
        self.temp = temp
        self.x = x
        self.y = y
        self.turtle = turtle.Turtle()
        self.turtle.shape("circle")
        self.turtle.color("yellow")
        self.turtle.shapesize(stretch_wid=1, stretch_len=1) #large sun
        self.turtle.penup()
        self.turtle.goto(self.x, self.y)
        self.turtle.pendown()

    def get_mass(self):
        return self.mass

    def get_x_pos(self):
        return self.x

    def get_y_pos(self):
        return self.y

    def __str__(self):
        return f"Sun {self.name}: Position ({self.x}, {self.y})"

class Planet:
    def __init__(self, name, radius, mass, distance, vel_x, vel_y, color):
        self.name = name
        self.radius = radius
        self.mass = mass
        self.distance = distance
        self.x = distance
        self.y = 0.0
        self.vel_x = vel_x
        self.vel_y = vel_y
        self.color = color
        self.turtle = turtle.Turtle()
        self.turtle.shape("circle")
        self.turtle.color(self.color)
        self.turtle.shapesize(stretch_wid=0.5, stretch_len=0.5)
        self.turtle.penup()
        self.turtle.goto(self.x, self.y)
        self.turtle.pendown()

    def get_mass(self):
        return self.mass

    def get_distance(self):
        return self.distance

    def get_x_pos(self):
        return self.x

    def get_y_pos(self):
        return self.y

    def get_x_vel(self):
        return self.vel_x

    def get_y_vel(self):
        return self.vel_y

    def set_x_vel(self, new_x_vel):
        self.vel_x = new_x_vel

    def set_y_vel(self, new_y_vel):
        self.vel_y = new_y_vel

    def move_to(self, new_x, new_y):
        self.x = new_x
        self.y = new_y
        self.turtle.goto(self.x, self.y)

    def __str__(self):
        return f"{self.name}: Pos({self.x:.2f}, {self.y:.2f}) Vel({self.vel_x:.2f}, {self.vel_y:.2f})"

class SolarSystem:
    def __init__(self):
        self.the_sun = None
        self.planets = []

    def add_sun(self, sun):
        self.the_sun = sun

    def add_planet(self, planet):
        self.planets.append(planet)

    def show_planets(self):
        for planet in self.planets:
            print(planet)

    def move_planets(self):
        dt = 0.001

        for planet in self.planets:
            planet.move_to(
                planet.get_x_pos() + dt * planet.get_x_vel(),
                planet.get_y_pos() + dt * planet.get_y_vel()
            )

            #Distance from the sun
            dist_x = self.the_sun.get_x_pos() - planet.get_x_pos()
            dist_y = self.the_sun.get_y_pos() - planet.get_y_pos()
            new_distance = math.sqrt(dist_x**2 + dist_y**2)

            acc_x = UniversalGravity.G * self.the_sun.get_mass() * dist_x / new_distance**3
            acc_y = UniversalGravity.G * self.the_sun.get_mass() * dist_y / new_distance**3

            #Update velocity
            planet.set_x_vel(planet.get_x_vel() + dt * acc_x)
            planet.set_y_vel(planet.get_y_vel() + dt * acc_y)

class Simulation:
    def __init__(self, solar_system, width, height, num_periods):
        self.solar_system = solar_system
        self.width = width
        self.height = height
        self.num_periods = num_periods
        self.screen = turtle.Screen()
        self.screen.bgcolor("black")
        self.screen.setup(width, height)
        self.screen.tracer(0)

    def run(self):
        for i in range(self.num_periods):
            self.solar_system.move_planets()
            self.screen.update()

            if i % 100 == 0:
                print(f"--- Step {i} ---")
                for planet in self.solar_system.planets:
                    print(
                        f"{planet.name}: Pos({planet.get_x_pos():.2f}, {planet.get_y_pos():.2f}) Vel({planet.get_x_vel():.2f}, {planet.get_y_vel():.2f})")


if __name__ == '__main__':
    solar_system = SolarSystem()

    the_sun = Sun("SOL", 5000, 10000000, 5800)
    solar_system.add_sun(the_sun)

    earth = Planet("EARTH", 47.5, 1, 25, 5.0, 200.0, "green")
    solar_system.add_planet(earth)

    mars = Planet("MARS", 40.5, .1, 62, 10.0, 125.0, "red")
    solar_system.add_planet(mars)

    simulation = Simulation(solar_system, 500, 500, 3000)#Modified to get one full Mars orbit
    simulation.run()

    turtle.done()