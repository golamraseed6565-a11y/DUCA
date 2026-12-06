
import streamlit as st
import plotly.graph_objects as go

from campus import ROOMS
from robot import inspect_classrooms
from floorplan import create_floorplan
from monitor import get_monitor_data


# Page configuration
st.set_page_config(
    page_title="DUCA AI",
    page_icon="🤖",
    layout="wide"
)


# Custom styling
st.markdown("""
<style>
.stApp {
    background-color: #071629;
    color: #FFFFFF;
}

h1, h2, h3 {
    color: #EAF4FF;
}

p, label {
    color: #D5E5F5;
}

div[data-testid="stMetric"] {
    background-color: #102A43;
    border: 1px solid #28547A;
    padding: 15px;
    border-radius: 12px;
}

.stButton button {
    background-color: #168AAD;
    color: white;
    border-radius: 9px;
    border: none;
    font-weight: bold;
}

.stButton button:hover {
    background-color: #34A0A4;
    color: white;
}
</style>
""", unsafe_allow_html=True)


# Application heading
st.title("🤖 DUCA AI")
st.subheader("Dynamic University Classroom Allocation Agent")

st.caption(
    "Intelligent classroom inspection, campus navigation "
    "and automated allocation simulation."
)

st.divider()


# User requirements
st.header("Classroom Requirements")

col1, col2, col3 = st.columns(3)

with col1:
    students = st.number_input(
        "Number of Students",
        min_value=1,
        max_value=200,
        value=35
    )

with col2:
    need_projector = st.checkbox(
        "Projector Required",
        value=True
    )

with col3:
    required_type = st.selectbox(
        "Required Room Type",
        ["Classroom", "Computer Lab"]
    )


# Start simulation
start = st.button(
    "START ROBOT INSPECTION",
    use_container_width=True
)

st.divider()


# Campus and monitoring layout
left, right = st.columns([2.2, 1])


# Initial room status
room_status = {
    room: "Not Visited"
    for room in ROOMS
}


if start:

    # Run robot inspection
    result = inspect_classrooms(
        students,
        need_projector,
        required_type
    )

    # Prepare monitoring information
    data = get_monitor_data(
        result,
        active_algorithm="UCS"
    )

    # Update classroom statuses
    for item in result["inspection_log"]:
        room_status[item["room"]] = item["status"]

    st.session_state["result"] = result
    st.session_state["data"] = data
    st.session_state["room_status"] = room_status


# Load previous result
if "result" in st.session_state:

    result = st.session_state["result"]
    data = st.session_state["data"]
    room_status = st.session_state["room_status"]

else:

    result = None
    data = None


# Left panel: Campus floor plan
with left:

    st.subheader("University Campus")

    if result:

        fig = create_floorplan(
            robot_position=(2, 4.7),
            room_status=room_status
        )

    else:

        fig = create_floorplan(
            robot_position=(-0.5, 4),
            room_status=room_status
        )

    fig.update_layout(
        paper_bgcolor="#102A43",
        plot_bgcolor="#102A43",
        font_color="white"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# Right panel: AI monitoring
with right:

    st.subheader("Live AI Monitoring")

    if data:

        st.metric(
            "Active Algorithm",
            data["algorithm"]
        )

        st.metric(
            "Robot Status",
            data["robot_status"]
        )

        st.metric(
            "Selected Classroom",
            data["selected_room"] or "Not Found"
        )

        st.metric(
            "Travel Distance",
            data["total_distance"]
        )

        st.write("**Visited Classrooms**")

        for room in data["visited_rooms"]:
            st.write("📍", room)

        st.write("**Inspection Decisions**")

        for item in data["inspection_log"]:

            if item["status"] == "Approved":
                st.success(
                    f"{item['room']}: {item['reason']}"
                )

            else:
                st.error(
                    f"{item['room']}: {item['reason']}"
                )

    else:

        st.info(
            "Robot is waiting for inspection instructions."
        )

        st.write("**AI Systems**")
        st.write("✓ A* Search")
        st.write("✓ DFS with Backtracking")
        st.write("✓ Uniform Cost Search")
        st.write("✓ Constraint Satisfaction")
        st.write("✓ Utility-Based Agent")


# Final allocation
st.divider()
st.header("Final Classroom Allocation")

if result and result["selected_room"]:

    st.success(
        f"Recommended Classroom: {result['selected_room']}"
    )

    st.write(
        "The selected classroom satisfies the entered requirements."
    )

elif result:

    st.warning(
        "No suitable classroom was found for the given requirements."
    )

else:

    st.info(
        "Enter your requirements and start the robot inspection."
    )


st.caption(
    "DUCA AI | University Robotics and Intelligent Allocation Simulation"
)
