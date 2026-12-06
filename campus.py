
import math

# Define classroom information
ROOMS = {
    "R101": {
        "capacity": 40,
        "type": "Classroom",
        "projector": True,
        "available": True
    },
    "R102": {
        "capacity": 30,
        "type": "Classroom",
        "projector": True,
        "available": True
    },
    "R103": {
        "capacity": 50,
        "type": "Classroom",
        "projector": False,
        "available": True
    },
    "R201": {
        "capacity": 60,
        "type": "Classroom",
        "projector": True,
        "available": False
    },
    "R202": {
        "capacity": 45,
        "type": "Classroom",
        "projector": True,
        "available": True
    },
    "LAB1": {
        "capacity": 35,
        "type": "Computer Lab",
        "projector": True,
        "available": True
    }
}

# Define campus positions
NODES = {
    "Entrance": (0, 3),
    "J1": (4, 3),
    "J2": (7, 3),
    "J3": (10, 3),
    "R101": (2, 5),
    "R102": (7, 5),
    "R103": (12, 5),
    "R201": (2, 1),
    "R202": (7, 1),
    "LAB1": (12, 1)
}

# Connect classrooms through corridors
EDGES = [
    ("Entrance", "J1"),
    ("J1", "J2"),
    ("J2", "J3"),
    ("J1", "R101"),
    ("J2", "R102"),
    ("J3", "R103"),
    ("J1", "R201"),
    ("J2", "R202"),
    ("J3", "LAB1"),
    ("R101", "J2"),
    ("R202", "J3")
]

# Calculate distance between two locations
def get_distance(first, second):
    x1, y1 = NODES[first]
    x2, y2 = NODES[second]

    return round(
        math.sqrt((x2 - x1)**2 + (y2 - y1)**2),
        2
    )

print("Campus information loaded successfully!")
print("Total classrooms:", len(ROOMS))
print("Total campus connections:", len(EDGES))
