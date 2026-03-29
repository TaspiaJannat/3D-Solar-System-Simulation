from vpython import *
import math
import random

# Setup the scene
scene.title = "3D Solar System Simulation"
scene.background = color.black
scene.width = 1000
scene.height = 600
scene.forward = vector(-1, -1, -1)

# Background stars
for _ in range(1000):
    x = random.uniform(-100, 100)
    y = random.uniform(-100, 100)
    z = random.uniform(-100, 100)
    sphere(pos=vector(x, y, z), radius=0.1, color=color.white, emissive=True, opacity=0.8)

# Create the Sun
sun = sphere(pos=vector(0, 0, 0), radius=2, color=color.orange, emissive=True)

# Planet class
class Planet:
    def __init__(self, name, radius, a, b, color_value, speed, tilt=0.09, texture=None, has_moon=False, has_ring=False, has_satellite=False):
        self.name = name
        self.radius = radius
        self.a = a
        self.b = b
        self.tilt = tilt
        self.angle = random.uniform(0, 2 * math.pi)
        self.speed = speed

        self.body = sphere(
            pos=vector(self.a * cos(self.angle), self.tilt * self.a * sin(self.angle), self.b * sin(self.angle)),
            radius=radius,
            color=color_value,
            make_trail=True,
            retain=300,
            interval=1,
            texture=texture
        )

        self.label = label(
            pos=self.body.pos + vector(0, radius * 2.5, 0),
            text=self.name,
            height=10,
            color=color.white,
            box=False,
            opacity=0
        )

        self.has_moon = has_moon
        if self.has_moon:
            self.moon_angle = 0
            self.moon_orbit = radius * 1.5
            self.moon = sphere(
                pos=self.body.pos + vector(self.moon_orbit, 0.1, 0),
                radius=radius * 0.25,
                color=color.white,
                make_trail=False
            )
            self.moon_label = label(
                pos=self.moon.pos + vector(0, radius * 1.0, 0),
                text="Moon",
                height=8,
                color=color.white,
                box=False,
                opacity=0
            )

        self.has_satellite = has_satellite
        if self.has_satellite:
            self.sat_angle = 0
            self.sat_orbit = radius * 1.0

            # Create a realistic satellite using compound shapes
            body = cylinder(pos=vector(0, 0, 0), axis=vector(0.2, 0, 0), radius=radius * 0.1, color=color.gray(0.8))
            panel1 = box(pos=vector(-0.15, 0.05, 0), size=vector(0.02, 0.1, 0.3), color=color.blue)
            panel2 = box(pos=vector(0.35, 0.05, 0), size=vector(0.02, 0.1, 0.3), color=color.blue)
            self.satellite = compound([body, panel1, panel2])
            self.satellite.pos = self.body.pos + vector(self.sat_orbit, 0.15, 0)

            self.sat_label = label(
                pos=self.satellite.pos + vector(0, radius * 0.6, 0),
                text="Satellite",
                height=7,
                color=color.white,
                box=False,
                opacity=0
            )

        self.has_ring = has_ring
        if self.has_ring:
            self.ring = ring(
                pos=self.body.pos,
                axis=vector(0.2, 0.1, 0),
                radius=radius * 1.8,
                thickness=radius * 0.2,
                color=color.red
            )

    def move(self):
        self.angle += self.speed
        x = self.a * cos(self.angle)
        z = self.b * sin(self.angle)
        y = self.tilt * self.a * sin(self.angle)
        self.body.pos = vector(x, y, z)
        self.body.rotate(angle=0.05, axis=vector(0, 1, 0))
        self.label.pos = self.body.pos + vector(0, self.body.radius * 2.5, 0)

        if self.has_moon:
            self.moon_angle += 0.05
            mx = self.moon_orbit * cos(self.moon_angle)
            mz = self.moon_orbit * sin(self.moon_angle)
            my = 0.1 * sin(self.moon_angle)
            self.moon.pos = self.body.pos + vector(mx, my, mz)
            self.moon_label.pos = self.moon.pos + vector(0, self.moon.radius * 1.0, 0)

        if self.has_satellite:
            self.sat_angle += 0.1
            sx = self.sat_orbit * cos(self.sat_angle)
            sz = self.sat_orbit * sin(self.sat_angle)
            sy = 0.15 * cos(self.sat_angle)
            self.satellite.pos = self.body.pos + vector(sx, sy, sz)
            self.sat_label.pos = self.satellite.pos + vector(0, self.radius * 0.6, 0)

        if self.has_ring:
            self.ring.pos = self.body.pos

# Create the planets
planets = [
    Planet("Mercury", 0.2, 4, 3.9, color.gray(0.6), 0.035),
    Planet("Venus", 0.3, 6, 5.7, color.magenta, 0.035),
    Planet("Earth", 0.3, 8, 7.9, color.cyan, 0.03, texture=textures.earth, has_moon=True, has_satellite=True),
    Planet("Mars", 0.25, 10, 9.7, color.red, 0.024),
    Planet("Jupiter", 0.6, 13, 12.5, color.orange, 0.018),
    Planet("Saturn", 0.5, 16, 15.9, color.yellow, 0.014, has_ring=True),
    Planet("Uranus", 0.4, 19, 18.7, color.blue, 0.011),
    Planet("Neptune", 0.4, 22, 21.5, color.green, 0.009)
]

# Make camera follow Earth
scene.camera.follow(planets[2].body)

# Run the simulation
while True:
    rate(60)
    for planet in planets:
        planet.move()
