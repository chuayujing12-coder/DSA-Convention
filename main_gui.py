
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from pathlib import Path
import math
import time

from data_loader import load_locations, load_trails
from graph import build_graph, update_trail_status
from pathfinding import dfs, bfs_shortest_path, dijkstra
from sorting import sort_records
from searching import linear_search, binary_search
from dataset_generator import generate_dataset



# -----------------------------
# Load project data
# -----------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

locations = load_locations(DATA_DIR / "convention_locations.csv")
trails = load_trails(DATA_DIR / "convention_trails.csv")
graph = build_graph(locations, trails)


# -----------------------------
# Main application
# -----------------------------

root = tk.Tk()
root.title("Fandom Convention Quest")
root.geometry("1100x700")
root.minsize(900, 600)
root.configure(bg="#F1F5F9")


# -----------------------------
# Colors
# -----------------------------

BG = "#F1F5F9"
NAVY = "#182B3A"
TEAL = "#197F73"
WHITE = "#FFFFFF"
TEXT = "#243746"


# -----------------------------
# Header
# -----------------------------

header = tk.Frame(root, bg=NAVY, height=85)
header.pack(fill="x")

tk.Label(
    header,
    text="FANDOM CONVENTION QUEST",
    font=("Arial", 22, "bold"),
    fg=WHITE,
    bg=NAVY
).pack(pady=(15, 2))

tk.Label(
    header,
    text="SIX DEGREES OF ANYTHING | EXPEDITION DASHBOARD",
    font=("Arial", 10),
    fg="#B8C9D5",
    bg=NAVY
).pack()


# -----------------------------
# Dashboard statistics
# -----------------------------

stats = tk.Frame(root, bg=BG)
stats.pack(fill="x", padx=20, pady=15)


def create_stat(parent, title, value):
    card = tk.Frame(parent, bg=WHITE, padx=20, pady=12)
    card.pack(side="left", fill="x", expand=True, padx=5)

    tk.Label(
        card, text=title,
        font=("Arial", 10),
        bg=WHITE, fg="#64748B"
    ).pack(anchor="w")

    label = tk.Label(
        card, text=str(value),
        font=("Arial", 22, "bold"),
        bg=WHITE, fg=TEAL
    )
    label.pack(anchor="w")

    return label


location_stat = create_stat(stats, "LOCATIONS", len(locations))
trail_stat = create_stat(stats, "TRAILS", len(trails))
open_stat = create_stat(
    stats, "OPEN TRAILS",
    sum(t["status"] == "open" for t in trails)
)

def refresh_stats():
    open_count = sum(
        t["status"] == "open" for t in trails
    )

    location_stat.config(text=str(len(locations)))
    trail_stat.config(text=str(len(trails)))
    open_stat.config(text=str(open_count))

# -----------------------------
# Main content
# -----------------------------


# Main application content
content = tk.Frame(root, bg=BG)
content.pack(fill="both", expand=True, padx=20, pady=10)

# Left navigation sidebar
sidebar = tk.Frame(content, bg=NAVY, width=190)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

# Right scrollable content area
main_container = tk.Frame(content, bg=WHITE)
main_container.pack(
    side="right",
    fill="both",
    expand=True,
    padx=(12, 0)
)

main_canvas = tk.Canvas(
    main_container,
    bg=WHITE,
    highlightthickness=0
)

main_scrollbar = ttk.Scrollbar(
    main_container,
    orient="vertical",
    command=main_canvas.yview
)

main_area = tk.Frame(main_canvas, bg=WHITE)

main_window = main_canvas.create_window(
    (0, 0),
    window=main_area,
    anchor="nw"
)

main_canvas.configure(
    yscrollcommand=main_scrollbar.set
)

main_canvas.pack(side="left", fill="both", expand=True)
main_scrollbar.pack(side="right", fill="y")


def update_scroll_region(event):
    main_canvas.configure(
        scrollregion=main_canvas.bbox("all")
    )


def update_content_width(event):
    main_canvas.itemconfigure(
        main_window,
        width=event.width
    )


def on_mousewheel(event):
    main_canvas.yview_scroll(
        int(-1 * (event.delta / 120)),
        "units"
    )

main_canvas.bind_all("<MouseWheel>", on_mousewheel)

main_area.bind("<Configure>", update_scroll_region)
main_canvas.bind("<Configure>", update_content_width)


# -----------------------------
# Page management
# -----------------------------

def clear_page():
    for widget in main_area.winfo_children():
        widget.destroy()


def page_title(title, description):
    tk.Label(
        main_area,
        text=title,
        font=("Arial", 19, "bold"),
        bg=WHITE,
        fg=TEXT
    ).pack(anchor="w", padx=20, pady=(20, 5))

    tk.Label(
        main_area,
        text=description,
        font=("Arial", 10),
        bg=WHITE,
        fg="#64748B"
    ).pack(anchor="w", padx=20, pady=(0, 15))


# -----------------------------
# Graph visualization function
# -----------------------------
def draw_network_graph(
    canvas,
    on_node_click=None,
    highlighted_path=None
):
    """Draw the convention network using a force-directed layout."""

    canvas.delete("all")

    width = canvas.winfo_width()
    height = canvas.winfo_height()

    if width < 100 or height < 100:
        return

    if not locations:
        canvas.create_text(
            width / 2,
            height / 2,
            text="No locations available.",
            font=("Arial", 14),
            fill=TEXT,
        )
        return

    location_ids = [loc["location_id"] for loc in locations]
    total = len(location_ids)

    margin = 45
    usable_width = max(1, width - margin * 2)
    usable_height = max(1, height - margin * 2)

    center_x = width / 2
    center_y = height / 2

    positions = {}

    # For large datasets, use a grid to avoid expensive calculations.
    if total > 250:

        columns = math.ceil(math.sqrt(total))
        spacing_x = usable_width / max(1, columns - 1)
        rows = math.ceil(total / columns)
        spacing_y = usable_height / max(1, rows - 1)

        for index, location_id in enumerate(location_ids):
            row = index // columns
            column = index % columns

            positions[location_id] = (
                margin + column * spacing_x,
                margin + row * spacing_y
            )

    else:
        # Step 1: Give every location an initial circular position.
        radius = min(usable_width, usable_height) * 0.35

        for index, location_id in enumerate(location_ids):

            angle = (
                2 * math.pi * index / total
                - math.pi / 2
            )

            positions[location_id] = (
                center_x + radius * math.cos(angle),
                center_y + radius * math.sin(angle)
            )

        # Step 2: Calculate force-directed positions.
        area = usable_width * usable_height
        ideal_distance = math.sqrt(area / total)

        iterations = 80

        for iteration in range(iterations):

            forces = {
                location_id: [0.0, 0.0]
                for location_id in location_ids
            }

            # Repulsion: push every pair of nodes apart.
            for i in range(total):

                first = location_ids[i]
                x1, y1 = positions[first]

                for j in range(i + 1, total):

                    second = location_ids[j]
                    x2, y2 = positions[second]

                    dx = x1 - x2
                    dy = y1 - y2

                    distance = math.sqrt(dx * dx + dy * dy)

                    if distance < 0.01:
                        distance = 0.01
                        dx = 0.01

                    force = (
                        ideal_distance * ideal_distance
                        / (distance * distance)
                    )

                    fx = dx / distance * force
                    fy = dy / distance * force

                    forces[first][0] += fx
                    forces[first][1] += fy

                    forces[second][0] -= fx
                    forces[second][1] -= fy

            # Attraction: pull connected locations together.
            for source in graph:

                for destination in graph[source]:

                    if source >= destination:
                        continue

                    x1, y1 = positions[source]
                    x2, y2 = positions[destination]

                    dx = x2 - x1
                    dy = y2 - y1

                    distance = math.sqrt(dx * dx + dy * dy)

                    if distance < 0.01:
                        continue

                    force = distance / ideal_distance

                    fx = dx / distance * force
                    fy = dy / distance * force

                    forces[source][0] += fx
                    forces[source][1] += fy

                    forces[destination][0] -= fx
                    forces[destination][1] -= fy

        # Step 3: Move nodes and gently pull them towards the centre.
        temperature = 8 * (1 - iteration / iterations)
        for location_id in location_ids:

                x, y = positions[location_id]

                fx, fy = forces[location_id]

                # Centre gravity
                fx += (center_x - x) * 0.01
                fy += (center_y - y) * 0.01

                force_length = math.sqrt(fx * fx + fy * fy)

                if force_length > 0:
                    movement = min(force_length, temperature)

                    x += fx / force_length * movement
                    y += fy / force_length * movement

                # Keep nodes inside the canvas.
                x = max(margin, min(width - margin, x))
                y = max(margin, min(height - margin, y))

                positions[location_id] = (x, y)

    # Step 4: Identify trails in the selected route.
    route_edges = set()

    if highlighted_path:
        for i in range(len(highlighted_path) - 1):
            route_edges.add(
                frozenset((
                highlighted_path[i],
                highlighted_path[i + 1]
        ))
            )

    # Draw open trails behind the nodes.
    drawn_trails = set()
    
    for source in graph:
        for destination in graph[source]:
            trail_key = frozenset((source, destination))
            if trail_key in drawn_trails:
                continue

            drawn_trails.add(trail_key)
            x1, y1 = positions[source]
            x2, y2 = positions[destination]

            if trail_key in route_edges:
                line_color = "#F59E0B"
                line_width = 5
            else:
                line_color = "#CBD5E1" if total <= 250 else "#64748B"
                line_width = 2 if total <= 250 else 1
                   
            canvas.create_line(
                x1, y1, x2, y2,
                fill=line_color,
                width=line_width
                )

    # Step 5: Draw all locations, including isolated locations.
    for location in locations:

        location_id = location["location_id"]
        name = location["name"]

        x, y = positions[location_id]

        if graph[location_id]:
           node_color = TEAL
        else:
           node_color = "#94A3B8"

        node_radius = 18 if total <= 250 else 4

        canvas.create_oval(
            x - node_radius, y - node_radius,
    x + node_radius, y + node_radius,
                fill=node_color,
                outline=(
            "#F59E0B"
            if highlighted_path and location_id in highlighted_path
            else NAVY
        ),
            width=4 if highlighted_path and location_id in highlighted_path else 2,
            tags=("location_node", f"node_{location_id}")
        )


        if total <= 250:
            canvas.create_text(
                x,
                y + 30,
                text=f"{location_id} - {name}",
                font=("Arial", 8),
                fill=TEXT,
                width=120,
                tags=("location_node", f"node_{location_id}")
            )
    # Make the location clickable
        if on_node_click:
            canvas.tag_bind(
            f"node_{location_id}",
            "<Button-1>",
            lambda event, selected_id=location_id:
                on_node_click(selected_id)
        )

# -----------------------------
# Dataset management page
# -----------------------------

def show_dataset_management():
    clear_page()

    page_title(
        "Dataset Management",
        "Load a new dataset using CSV files."
    )

    locations_file = tk.StringVar(
        value="Current: convention_locations.csv"
    )
    trails_file = tk.StringVar(
        value="Current: convention_trails.csv"
    )

    controls = tk.Frame(main_area, bg=WHITE)
    controls.pack(fill="x", padx=25, pady=15)

    # Locations CSV
    tk.Label(
        controls,
        text="Locations CSV:",
        bg=WHITE
    ).grid(row=0, column=0, sticky="w", pady=10)

    tk.Label(
        controls,
        textvariable=locations_file,
        bg=WHITE,
        fg=TEXT
    ).grid(row=0, column=1, padx=10)

    selected_locations = {"path": None}
    selected_trails = {"path": None}

    def browse_locations():
        path = filedialog.askopenfilename(
            title="Select Locations CSV",
            filetypes=[("CSV files", "*.csv")]
        )

        if path:
            selected_locations["path"] = path
            locations_file.set(Path(path).name)

    tk.Button(
        controls,
        text="Browse",
        command=browse_locations
    ).grid(row=0, column=2, padx=10)

    # Trails CSV
    tk.Label(
        controls,
        text="Trails CSV:",
        bg=WHITE
    ).grid(row=1, column=0, sticky="w", pady=10)

    tk.Label(
        controls,
        textvariable=trails_file,
        bg=WHITE,
        fg=TEXT
    ).grid(row=1, column=1, padx=10)

    def browse_trails():
        path = filedialog.askopenfilename(
            title="Select Trails CSV",
            filetypes=[("CSV files", "*.csv")]
        )

        if path:
            selected_trails["path"] = path
            trails_file.set(Path(path).name)

    tk.Button(
        controls,
        text="Browse",
        command=browse_trails
    ).grid(row=1, column=2, padx=10)

    # Load dataset
    def load_new_dataset():
        global locations, trails, graph

        location_path = selected_locations["path"]
        trail_path = selected_trails["path"]

        if not location_path or not trail_path:
            messagebox.showwarning(
                "Input required",
                "Please select both CSV files."
            )
            return

        try:
            # Load and validate temporary data first
            new_locations = load_locations(location_path)
            new_trails = load_trails(trail_path)

            # Build graph before replacing current data
            new_graph = build_graph(
                new_locations,
                new_trails
            )

            # Replace active dataset only after success
            locations = new_locations
            trails = new_trails
            graph = new_graph

            # Refresh dashboard statistics
            refresh_stats()

            messagebox.showinfo(
                "Success",
                "New dataset loaded successfully!\n\n"
                f"Locations: {len(locations)}\n"
                f"Trails: {len(trails)}\n"
                f"Open trails: "
                f"{sum(t['status'] == 'open' for t in trails)}"
            )

            show_dataset_management()

        except Exception as error:
            messagebox.showerror(
                "Dataset Error",
                f"Unable to load dataset:\n{error}\n\n"
                "The previous dataset remains active."
            )

    tk.Button(
        controls,
        text="Load Dataset",
        bg=TEAL,
        fg=WHITE,
        font=("Arial", 11, "bold"),
        command=load_new_dataset,
        padx=20,
        pady=10
    ).grid(row=2, column=1, pady=25)

    # Generate a matched location + trail dataset for benchmarking.
    tk.Label(
        controls, text="Generate dataset size:", bg=WHITE
    ).grid(row=3, column=0, sticky="w", pady=10)

    size_var = tk.StringVar(value="100")
    ttk.Combobox(
        controls, textvariable=size_var, values=["100", "1000", "10000"],
        state="readonly", width=12
    ).grid(row=3, column=1, padx=10, sticky="w")

    def create_and_load_dataset():
        global locations, trails, graph
        try:
            size = int(size_var.get())
            location_path, trail_path = generate_dataset(
                size, output_folder=DATA_DIR / "generated", seed=42
            )

            # Validate both files and build the graph before replacing data.
            new_locations = load_locations(location_path)
            new_trails = load_trails(trail_path)
            new_graph = build_graph(new_locations, new_trails)

            locations = new_locations
            trails = new_trails
            graph = new_graph
            refresh_stats()

            messagebox.showinfo(
                "Dataset Generated",
                f"Generated and loaded successfully!\n\n"
                f"Locations: {len(locations):,}\n"
                f"Trails: {len(trails):,}\n"
                f"Open trails: {sum(t['status'] == 'open' for t in trails):,}\n\n"
                f"Files saved in: {DATA_DIR / 'generated'}"
            )
            show_dataset_management()
        except Exception as error:
            messagebox.showerror("Generation Error", str(error))

    tk.Button(
        controls, text="Generate & Load", bg=TEAL, fg=WHITE,
        command=create_and_load_dataset, padx=12, pady=8
    ).grid(row=3, column=2, padx=10)


# -----------------------------
# Locations page
# -----------------------------

def show_locations():
    clear_page()
    page_title("Explore Locations", "View all available expedition locations.")

    columns = (
        "location_id", "name", "type",
        "elevation", "risk_level"
    )

    table = ttk.Treeview(
        main_area,
        columns=columns,
        show="headings"
    )

    for col in columns:
        table.heading(col, text=col.replace("_", " ").title())
        table.column(col, width=120)

    for location in locations:
        table.insert(
            "",
            "end",
            values=tuple(location[col] for col in columns)
        )

    table.pack(fill="both", expand=True, padx=20, pady=10)
    

# -----------------------------
# Graph Visualization Page
# -----------------------------

def show_graph_visualization():
    clear_page()

    page_title(
        "Graph Visualization",
        "View all convention locations and their open trail connections."
    )

    # Display network information
    open_trails = sum(
        1 for trail in trails
        if trail["status"] == "open"
    )

    info_label = tk.Label(
        main_area,
        text=f"Total Locations: {len(locations)}"
             f"     |     Open Trails: {open_trails}",
        font=("Arial", 11, "bold"),
        bg=BG,
        fg=TEXT
    )
    info_label.pack(anchor="w", padx=20, pady=10)
    
    # Location details panel
    details_label = tk.Label(
        main_area,
        text="Click a location on the graph to view its details.",
        font=("Arial", 10),
        bg=WHITE,
        fg=TEXT,
        justify="left",
        anchor="w",
        wraplength=900,
        padx=12,
        pady=10
    )
    details_label.pack(fill="x", padx=20, pady=5)


    def show_location_details(location_id):

    # Find the selected location
        selected_location = None

        for location in locations:
            if location["location_id"] == location_id:
                selected_location = location
                break

        if selected_location is None:
            return

        # Get its direct connections
        connections = graph[location_id]

        details = (
            f"Location: {selected_location['name']}\n"
            f"Location ID: {location_id}\n"
            f"Open Connections: {len(connections)}\n"
        )

        if connections:
            details += "\nConnected Locations:\n"

            for neighbour, edge in connections.items():

                neighbour_name = neighbour

                for location in locations:
                    if location["location_id"] == neighbour:
                        neighbour_name = location["name"]
                        break

                details += (
                    f"\n• {neighbour_name} ({neighbour})\n"
                    f"  Distance: {edge['distance']}\n"
                    f"  Travel Time: {edge['travel_time']}\n"
                    f"  Danger Score: {edge['danger_score']}\n"
                )

        else:
            details += "\nThis location has no open connections."

        details_label.config(text=details)

    # Create a separate canvas for the graph
    graph_canvas = tk.Canvas(
        main_area,
        width=850,
        height=550,
        bg="#F8FAFC",
        highlightthickness=1,
        highlightbackground="#D5DDE5"
    )
    graph_canvas.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=10
    )
    
        # Zoom in and out using Ctrl + Mouse Wheel
    def zoom_graph(event):
        if event.delta > 0:
            factor = 1.1
        else:
            factor = 0.9

        graph_canvas.scale(
            "all",
            event.x,
            event.y,
            factor,
            factor
        )

        graph_canvas.configure(
            scrollregion=graph_canvas.bbox("all")
        )


    graph_canvas.bind("<Control-MouseWheel>", zoom_graph)


    # Pan the graph by holding the right mouse button and dragging
    graph_canvas.bind(
        "<ButtonPress-3>",
        lambda event: graph_canvas.scan_mark(event.x, event.y)
    )

    graph_canvas.bind(
        "<B3-Motion>",
        lambda event: graph_canvas.scan_dragto(event.x, event.y, gain=1)
    )

    # Redraw the graph when the canvas size changes
    graph_canvas.bind(
        "<Configure>",
        lambda event: draw_network_graph(
            graph_canvas,
            show_location_details
        )
    )

    # Legend
    legend = tk.Label(
        main_area,
        text="● Connected Location     "
             "● Isolated Location     "
             "— Open Trail",
        font=("Arial", 10),
        bg=BG,
        fg=TEXT
    )
    legend.pack(pady=10)


# -----------------------------
# Sorting and searching page
# -----------------------------

def show_search_sort():
    clear_page()
    page_title("Search & Sort", "Find locations and organize records.")

    controls = tk.Frame(main_area, bg=WHITE)
    controls.pack(fill="x", padx=20)

    key_var = tk.StringVar(value="name")
    algorithm_var = tk.StringVar(value="merge")
    order_var = tk.StringVar(value="ascending")
    search_algorithm_var = tk.StringVar(value="linear")
    target_var = tk.StringVar()

    # Field selection
    tk.Label(controls, text="Field:", bg=WHITE).grid(
        row=0, column=0, sticky="w"
    )

    ttk.Combobox(
        controls,
        textvariable=key_var,
        values=["name", "elevation", "risk_level"],
        state="readonly",
        width=15
    ).grid(row=0, column=1, padx=5)

    # Sorting algorithm
    tk.Label(controls, text="Sort Algorithm:", bg=WHITE).grid(
        row=1, column=0, sticky="w"
    )

    ttk.Combobox(
        controls,
        textvariable=algorithm_var,
        values=["insertion", "merge"],
        state="readonly",
        width=15
    ).grid(row=1, column=1, padx=5)

    # Sorting order
    tk.Label(controls, text="Order:", bg=WHITE).grid(
        row=2, column=0, sticky="w"
    )

    ttk.Combobox(
        controls,
        textvariable=order_var,
        values=["ascending", "descending"],
        state="readonly",
        width=15
    ).grid(row=2, column=1, padx=5)

    # Search algorithm
    tk.Label(controls, text="Search Algorithm:", bg=WHITE).grid(
        row=3, column=0, sticky="w"
    )

    ttk.Combobox(
        controls,
        textvariable=search_algorithm_var,
        values=["linear", "binary"],
        state="readonly",
        width=15
    ).grid(row=3, column=1, padx=5)

    # Search value
    tk.Label(controls, text="Search value:", bg=WHITE).grid(
        row=4, column=0, sticky="w"
    )

    tk.Entry(
        controls,
        textvariable=target_var,
        width=18
    ).grid(row=4, column=1, padx=5)

    # Output area
    output = tk.Text(
        main_area,
        height=15,
        font=("Consolas", 10)
    )
    output.pack(fill="both", expand=True, padx=20, pady=15)
    


    # Sorting function
    def run_sort():
        start_time = time.perf_counter()
        result = sort_records(
            locations,
            key_var.get(),
            algorithm_var.get(),
            order_var.get() == "descending"
        )
        elapsed = time.perf_counter() - start_time

        output.delete("1.0", "end")
        output.insert(
            "end",
            f"Algorithm: {algorithm_var.get().title()} Sort\n"
            f"Dataset size: {len(locations):,} locations\n"
            f"Execution time: {elapsed:.8f} seconds "
            f"({elapsed * 1000:.5f} ms)\n\n"
        )
        # Display sorted records.
        for record in result:
            output.insert(
                "end",
                f"{record}\n"
            )
        # Highlight BFS and Dijkstra routes.


    tk.Button(
        controls,
        text="Sort",
        bg=TEAL,
        fg=WHITE,
        command=run_sort
    ).grid(row=0, column=2, rowspan=3, padx=15)

    # Searching function
    def run_search():
        key = key_var.get()
        target = target_var.get().strip()

        if not target:
            messagebox.showwarning(
                "Input required",
                "Enter a search value."
            )
            return

        # Convert numeric search values
        if key == "elevation":
            try:
                target = float(target)
            except ValueError:
                messagebox.showerror(
                    "Invalid input",
                    "Enter a valid number."
                )
                return

        elif key == "risk_level":
            try:
                target = int(target)
            except ValueError:
                messagebox.showerror(
                    "Invalid input",
                    "Enter a whole number."
                )
                return

        # Binary search requires sorted data. Prepare it before timing so
        # the measured time represents searching, not the sorting step.
        algorithm = search_algorithm_var.get()
        if algorithm == "binary":
            sorted_data = sort_records(locations, key, "merge")
            search_data = sorted_data
        else:
            search_data = locations

        start_time = time.perf_counter()
        if algorithm == "linear":
            results = linear_search(search_data, key, target)
        else:
            results = binary_search(search_data, key, target)
        elapsed = time.perf_counter() - start_time

        output.delete("1.0", "end")
        output.insert(
            "end",
            f"Algorithm: {algorithm.title()} Search\n"
            f"Dataset size: {len(locations):,} locations\n"
            f"Search value: {target}\n"
            f"Matches found: {len(results)}\n"
            f"Execution time: {elapsed:.8f} seconds "
            f"({elapsed * 1000:.5f} ms)\n\n"
        )

        if results:
            for record in results:
                output.insert("end", f"{record}\n")
        else:
            output.insert(
                "end",
                "No matching records found."
            )

    tk.Button(
        controls,
        text="Search",
        bg=TEAL,
        fg=WHITE,
        command=run_search
    ).grid(row=4, column=2, padx=15)
# -----------------------------
# Route finder page
# -----------------------------


def show_routes():
    clear_page()
    page_title("Route Finder", "Explore routes between locations.")

    start_var = tk.StringVar()
    end_var = tk.StringVar()
    method_var = tk.StringVar(value="Dijkstra")
    weight_var = tk.StringVar(value="distance")

    # Map location IDs to their names
    location_names = {
        location["location_id"]: location["name"]
        for location in locations
    }

    # Display both ID and name in the dropdown
    location_options = {
        f'{location_id} - {name}': location_id
        for location_id, name in location_names.items()
    }

    controls = tk.Frame(main_area, bg=WHITE)
    controls.pack(fill="x", padx=20)

    tk.Label(controls, text="Start:", bg=WHITE).grid(row=0, column=0)

    ttk.Combobox(
        controls,
        textvariable=start_var,
        values=list(location_options.keys()),
        state="readonly",
        width=30
    ).grid(row=0, column=1, padx=5)

    tk.Label(controls, text="Destination:", bg=WHITE).grid(row=1, column=0)

    ttk.Combobox(
        controls,
        textvariable=end_var,
        values=list(location_options.keys()),
        state="readonly",
        width=30
    ).grid(row=1, column=1, padx=5)

    tk.Label(controls, text="Algorithm:", bg=WHITE).grid(row=2, column=0)

    ttk.Combobox(
        controls,
        textvariable=method_var,
        values=["DFS", "BFS", "Dijkstra"],
        state="readonly"
    ).grid(row=2, column=1, padx=5)

    weight_combo = ttk.Combobox(
        controls,
        textvariable=weight_var,
        values=["distance", "travel_time", "danger_score"],
        state="readonly"
    )
    weight_combo.grid(row=3, column=1, padx=5)

    def update_weight_option(event=None):
        if method_var.get() == "Dijkstra":
            weight_combo.config(state="readonly")
        else:
            weight_combo.config(state="disabled")

    method_var.trace_add("write", lambda *_: update_weight_option())
    update_weight_option()

    output = tk.Text(main_area, height=8, font=("Consolas", 10))
    output.pack(fill="x", padx=20, pady=10)
    
        # Graph showing the selected route
    route_canvas = tk.Canvas(
        main_area,
        height=400,
        bg="#F8FAFC",
        highlightthickness=1,
        highlightbackground="#D5DDE5"
    )
    route_canvas.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=10
    )

    # Store the current route for canvas resizing.
    current_path = []

    route_canvas.bind(
        "<Configure>",
        lambda event: draw_network_graph(
            route_canvas,
            highlighted_path=current_path
        )
    )

    def display_path(path):
        return " -> ".join(
            f"{location_id} - {location_names[location_id]}"
            for location_id in path
        )

    def find_route():
        start_display = start_var.get()
        end_display = end_var.get()

        if not start_display or not end_display:
            messagebox.showwarning(
                "Input required",
                "Select both locations."
            )
            return

        # Convert displayed values back to location IDs
        start = location_options[start_display]
        end = location_options[end_display]

        try:
            method = method_var.get()

            if method == "DFS":
                path = dfs(graph, start)
                result = (
                    f"Reachable locations:\n{display_path(path)}"
                )

            elif method == "BFS":
                path = bfs_shortest_path(graph, start, end)
                result = (
                    f"Route:\n{display_path(path)}"
                    if path else "No route available."
                )

            else:
                path, cost = dijkstra(
                    graph, start, end, weight_var.get()
                )

                result = (
                    f"Route:\n{display_path(path)}\n"
                    f"Total {weight_var.get()}: {cost}"
                    if path else "No route available."
                )

            output.delete("1.0", "end")
            output.insert("end", result)
            
            
            # Highlight BFS and Dijkstra routes.
            if method in ("BFS", "Dijkstra") and path:
                current_path[:] = path
            else:
                current_path.clear()

            draw_network_graph(
                route_canvas,
                highlighted_path=current_path
            )
        except (ValueError, KeyError) as error:
            messagebox.showerror("Route error", str(error))

    tk.Button(
        controls,
        text="Find Route",
        bg=TEAL,
        fg=WHITE,
        command=find_route
    ).grid(row=0, column=2, rowspan=4, padx=15)

# -----------------------------
# Trail management page
# -----------------------------

def show_trail_management():
    clear_page()
    page_title("Trail Management", "Close or reopen a trail.")

    status_var = tk.StringVar(value="closed")
    trail_var = tk.StringVar()

    # Map location IDs to names
    location_names = {
        location["location_id"]: location["name"]
        for location in locations
    }

    # Display trail IDs together with location names
    trail_options = {
        (
            f'{trail["source"]} - {location_names[trail["source"]]}'
            f' -> {trail["destination"]} - '
            f'{location_names[trail["destination"]]}'
        ): (trail["source"], trail["destination"])
        for trail in trails
    }

    controls = tk.Frame(main_area, bg=WHITE)
    controls.pack(padx=20, anchor="w")

    tk.Label(controls, text="Trail:", bg=WHITE).grid(row=0, column=0)

    ttk.Combobox(
        controls,
        textvariable=trail_var,
        values=list(trail_options.keys()),
        state="readonly",
        width=55
    ).grid(row=0, column=1, padx=10)

    ttk.Combobox(
        controls,
        textvariable=status_var,
        values=["open", "closed"],
        state="readonly"
    ).grid(row=1, column=1, padx=10, pady=10)

    output = tk.Text(main_area, height=12)
    output.pack(fill="both", expand=True, padx=20, pady=15)

    def update_status():
        global graph

        if not trail_var.get():
            messagebox.showwarning(
                "Input required",
                "Select a trail."
            )
            return

        # Get the original IDs from the selected display value
        source, destination = trail_options[trail_var.get()]

        success = update_trail_status(
            trails, source, destination, status_var.get()
        )

        if success:
            graph = build_graph(locations, trails)

            # Refresh application statistics
            refresh_stats()

            source_name = location_names[source]
            destination_name = location_names[destination]

            output.insert(
                "end",
                f"{source_name} -> {destination_name}: "
                f"{status_var.get()}\n"
            )

            messagebox.showinfo("Success", "Trail status updated.")

        else:
            messagebox.showerror("Error", "Trail not found.")

    tk.Button(
        controls,
        text="Update Trail",
        bg=TEAL,
        fg=WHITE,
        command=update_status
    ).grid(row=0, column=2, rowspan=2, padx=15)


# -----------------------------
# Sidebar navigation
# -----------------------------

def navigation_button(label, command):
    tk.Button(
        sidebar,
        text=label,
        font=("Arial", 10),
        bg=NAVY,
        fg=WHITE,
        activebackground=TEAL,
        activeforeground=WHITE,
        relief="flat",
        anchor="w",
        padx=20,
        pady=15,
        command=command
    ).pack(fill="x")


tk.Label(
    sidebar,
    text="NAVIGATION",
    bg=NAVY,
    fg="#8BD5CA",
    font=("Arial", 10, "bold")
).pack(pady=20)

navigation_button("Explore Locations", show_locations)
navigation_button("Search & Sort", show_search_sort)
navigation_button("Route Finder", show_routes)
navigation_button("Trail Management", show_trail_management)


def show_home():
    clear_page()

    page_title(
        "Fandom Convention Quest",
        "Your overview of the convention network and expedition tools."
    )

    # Statistics
    open_count = sum(
        1 for trail in trails
        if trail["status"] == "open"
    )
    closed_count = len(trails) - open_count

    stats_frame = tk.Frame(main_area, bg=WHITE)
    stats_frame.pack(fill="x", padx=20, pady=20)

    statistics = [
        ("TOTAL LOCATIONS", len(locations)),
        ("TOTAL TRAILS", len(trails)),
        ("OPEN TRAILS", open_count),
        ("CLOSED TRAILS", closed_count)
    ]

    for i, (label, value) in enumerate(statistics):
        card = tk.Frame(
            stats_frame,
            bg="#EAF2F8",
            padx=15,
            pady=20
        )
        card.grid(row=0, column=i, padx=7, sticky="nsew")
        stats_frame.grid_columnconfigure(i, weight=1)

        tk.Label(
            card,
            text=label,
            font=("Arial", 9, "bold"),
            bg="#EAF2F8",
            fg="#526477"
        ).pack()

        tk.Label(
            card,
            text=str(value),
            font=("Arial", 25, "bold"),
            bg="#EAF2F8",
            fg=TEAL
        ).pack(pady=8)

    # Algorithm information
    tk.Label(
        main_area,
        text="About This Application",
        font=("Arial", 17, "bold"),
        bg=WHITE,
        fg=TEAL
    ).pack(anchor="w", padx=25, pady=(20, 10))

    description = (
        "Explore the connections between convention locations "
        "using graph algorithms.\n\n"
        "DFS - Explores reachable locations using depth-first traversal.\n\n"
        "BFS - Finds a route with the fewest number of edges.\n\n"
        "Dijkstra - Finds the minimum-cost route based on distance, "
        "travel time or danger score.\n\n"
        "Sorting & Searching - Organizes and retrieves location records.\n\n"
        "Trail Management - Allows you to open or close trails dynamically."
    )

    tk.Label(
        main_area,
        text=description,
        font=("Arial", 11),
        bg="#F3F6F9",
        fg="#263746",
        justify="left",
        anchor="w",
        padx=20,
        pady=20
    ).pack(fill="x", padx=25, pady=10)


def show_performance():
    clear_page()

    page_title(
        "Performance Analysis",
        "Compare the efficiency of sorting and searching algorithms."
    )

    # Performance charts
    chart_section = tk.Frame(main_area, bg=WHITE)
    chart_section.pack(fill="x", padx=15, pady=10)

    draw_comparison_chart(
        chart_section,
        "Sorting Algorithm Comparison",
        "Insertion",
        "Merge",
        [0.000833, 0.050221, 5.202157],
        [0.000281, 0.003403, 0.040788]
    )

    draw_comparison_chart(
        chart_section,
        "Searching Algorithm Comparison",
        "Linear",
        "Binary",
        [0.000027, 0.000159, 0.001287],
        [0.000010, 0.000036, 0.000240]
    )

    # Performance results
    results = [
        ("Insertion Sort", "100", "0.000833", "4,076"),
        ("Merge Sort", "100", "0.000281", "1,058"),
        ("Insertion Sort", "1,000", "0.050221", "393,486"),
        ("Merge Sort", "1,000", "0.003403", "16,304"),
        ("Insertion Sort", "10,000", "5.202157", "40,740,688"),
        ("Merge Sort", "10,000", "0.040788", "223,054"),
        ("Linear Search", "100", "0.000027", "100"),
        ("Binary Search", "100", "0.000010", "24"),
        ("Linear Search", "1,000", "0.000159", "1,000"),
        ("Binary Search", "1,000", "0.000036", "194"),
        ("Linear Search", "10,000", "0.001287", "10,000"),
        ("Binary Search", "10,000", "0.000240", "1,970")
    ]

    columns = ("Algorithm", "Dataset Size", "Time (s)", "Key Accesses")

    table = ttk.Treeview(
        main_area,
        columns=columns,
        show="headings",
        height=12
    )

    for column in columns:
        table.heading(column, text=column)
        table.column(column, anchor="center", width=150)

    for result in results:
        table.insert("", "end", values=result)

    table.pack(fill="x", padx=25, pady=20)

    # Analysis
    tk.Label(
        main_area,
        text="Performance Insights",
        font=("Arial", 16, "bold"),
        bg=WHITE,
        fg=TEAL
    ).pack(anchor="w", padx=25, pady=(10, 5))

    insights = (
        "1. Merge Sort performs significantly better than Insertion Sort "
        "for larger datasets.\n\n"
        "2. Binary Search requires fewer key accesses than Linear Search "
        "when searching sorted data.\n\n"
        "3. Insertion Sort has quadratic time complexity O(n²), while "
        "Merge Sort has O(n log n) complexity.\n\n"
        "4. Linear Search has O(n) time complexity, while Binary Search "
        "has O(log n) time complexity."
    )

    tk.Label(
        main_area,
        text=insights,
        font=("Arial", 10),
        bg="#F3F6F9",
        fg="#263746",
        justify="left",
        anchor="w",
        padx=20,
        pady=15
    ).pack(fill="x", padx=25, pady=5)



def draw_comparison_chart(parent, title, first_name, second_name,
                          first_values, second_values):

    chart_frame = tk.Frame(parent, bg=WHITE)
    chart_frame.pack(side="left", fill="both", expand=True, padx=10)

    tk.Label(
        chart_frame,
        text=title,
        font=("Arial", 13, "bold"),
        bg=WHITE,
        fg=TEAL
    ).pack(pady=5)

    canvas = tk.Canvas(
        chart_frame,
        width=450,
        height=260,
        bg="white",
        highlightthickness=1,
        highlightbackground="#D5DDE5"
    )
    canvas.pack(fill="x")

    labels = ["100", "1,000", "10,000"]

    # Chart layout
    chart_top = 35
    chart_bottom = 195
    chart_height = chart_bottom - chart_top

    canvas.create_line(
        40, chart_bottom, 430, chart_bottom,
        fill="#777777"
    )

    for i, label in enumerate(labels):
        center = 100 + i * 125

        # Scale each pair against its own maximum.
        maximum = max(first_values[i], second_values[i])

        first_height = first_values[i] / maximum * chart_height
        second_height = second_values[i] / maximum * chart_height

        # First algorithm bar
        canvas.create_rectangle(
            center - 30,
            chart_bottom - first_height,
            center - 5,
            chart_bottom,
            fill="#2878A5",
            outline=""
        )

        # Second algorithm bar
        canvas.create_rectangle(
            center + 5,
            chart_bottom - second_height,
            center + 30,
            chart_bottom,
            fill="#20A486",
            outline=""
        )

        canvas.create_text(
            center,
            215,
            text=label,
            font=("Arial", 9)
        )

    # Legend
    canvas.create_rectangle(45, 238, 58, 251, fill="#2878A5")
    canvas.create_text(
        65, 245, text=first_name,
        anchor="w", font=("Arial", 8)
    )

    canvas.create_rectangle(230, 238, 243, 251, fill="#20A486")
    canvas.create_text(
        250, 245, text=second_name,
        anchor="w", font=("Arial", 8)
    )
    

navigation_button("Dashboard", show_home)
navigation_button("Graph Visualization", show_graph_visualization)
navigation_button("Performance Analysis", show_performance)
navigation_button("Dataset Management", show_dataset_management)

# -----------------------------
# Start application
# -----------------------------

show_home()
root.mainloop()


