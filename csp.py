
# Check whether a classroom satisfies all requirements
def check_classroom(room_name, room, students, need_projector, required_type):

    reasons = []

    # Check classroom availability
    if not room["available"]:
        reasons.append("Classroom is unavailable")

    # Check student capacity
    if room["capacity"] < students:
        reasons.append("Insufficient student capacity")

    # Check projector requirement
    if need_projector and not room["projector"]:
        reasons.append("Projector is not available")

    # Check required room type
    if room["type"] != required_type:
        reasons.append("Required room type does not match")

    if reasons:
        return False, reasons

    return True, ["All constraints satisfied"]


# Find all suitable classrooms
def solve_csp(rooms, students, need_projector, required_type):

    suitable_rooms = []
    rejected_rooms = {}

    for room_name, room in rooms.items():

        valid, reasons = check_classroom(
            room_name,
            room,
            students,
            need_projector,
            required_type
        )

        if valid:
            suitable_rooms.append(room_name)
        else:
            rejected_rooms[room_name] = reasons

    return suitable_rooms, rejected_rooms
