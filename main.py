from drafter import *
from dataclasses import dataclass
import random


@dataclass
class Resistor:
    resistance: float


@dataclass
class Capacitor:
    capacitance: float


@dataclass
class State:
    resistors: list[Resistor]
    capacitors: list[Capacitor]
    resistor_mode: str
    capacitor_mode: str
    total_resistance: float
    total_capacitance: float
    new_resistors: list[Resistor]
    new_capacitors: list[Capacitor]
    message: str


def sum_series_resistors(nums: list[int]) -> int:
    """
    Find the total resistance of resistors wired in series.

    Args:
        nums: The resistance values, in ohms.

    Returns:
        The sum of all the resistance values.
    """
    total = 0
    for num in nums:
        total = total + num
    return total


def sum_parallel_resistors(nums: list[int]) -> float:
    """
    Find the total resistance of resistors wired in parallel.

    Takes the reciprocal of each value, adds them up, then takes the
    reciprocal of that sum.

    Args:
        nums: The resistance values, in ohms (each must be nonzero).

    Returns:
        The equivalent parallel resistance.
    """
    new_list = []
    for num in nums:
        new_list.append(1 / num)
    total = 0
    for value in new_list:
        total = total + value
    total = total ** -1
    return total


def series_resistors(resistors: list[Resistor], input_mode: str) -> list[Resistor]:
    """
    Build a new series set of resistors with the same total resistance.

    The total of the original resistors is found using input_mode, then
    split randomly across the same number of new resistors so that they
    add up (in series) to that total.

    Args:
        resistors: The original resistors.
        input_mode: How the original resistors are wired, "series" or "parallel".

    Returns:
        A list of new Resistors, or an empty list if there were no resistors.
    """
    if len(resistors) == 0:
        return []

    values = []
    for r in resistors:
        values.append(r.resistance)

    if input_mode == "series":
        total = sum_series_resistors(values)
    else:
        total = sum_parallel_resistors(values)

    remaining = round(total)
    new_resistors = []

    for i in range(len(resistors) - 1):
        value = random.randint(0, remaining)
        new_resistors.append(Resistor(value))
        remaining = remaining - value

    new_resistors.append(Resistor(remaining))
    return new_resistors


def parallel_resistors(resistors: list[Resistor], input_mode: str) -> list[Resistor]:
    """
    Build a new parallel set of resistors with the same total resistance.

    The total of the original resistors is found using input_mode. Each new
    resistor gets the same value (total * number of resistors), so that
    wired in parallel they equal that total.

    Args:
        resistors: The original resistors.
        input_mode: How the original resistors are wired, "series" or "parallel".

    Returns:
        A list of new Resistors, or an empty list if there were no resistors.
    """
    if len(resistors) == 0:
        return []

    values = []
    for r in resistors:
        values.append(r.resistance)

    if input_mode == "series":
        total = sum_series_resistors(values)
    else:
        total = sum_parallel_resistors(values)

    n = len(resistors)
    each = round(total * n)

    new_resistors = []
    for i in range(n):
        new_resistors.append(Resistor(each))
    return new_resistors


def sum_parallel_capacitors(nums: list[int]) -> int:
    """
    Find the total capacitance of capacitors wired in parallel.

    Args:
        nums: The capacitance values, in micro farads.

    Returns:
        The sum of all the capacitance values.
    """
    total = 0
    for num in nums:
        total = total + num
    return total


def sum_series_capacitors(nums: list[int]) -> float:
    """
    Find the total capacitance of capacitors wired in series.

    Takes the reciprocal of each value, adds them up, then takes the
    reciprocal of that sum.

    Args:
        nums: The capacitance values, in micro farads (each must be nonzero).

    Returns:
        The equivalent series capacitance.
    """
    new_list = []
    for num in nums:
        new_list.append(1 / num)
    total = 0
    for value in new_list:
        total = total + value
    total = total ** -1
    return total


def series_capacitors(capacitors: list[Capacitor], input_mode: str) -> list[Capacitor]:
    """
    Build a new series set of capacitors with the same total capacitance.

    The total of the original capacitors is found using input_mode. Each new
    capacitor gets the same value (total * number of capacitors), so that
    wired in series they equal that total.

    Args:
        capacitors: The original capacitors.
        input_mode: How the original capacitors are wired, "series" or "parallel".

    Returns:
        A list of new Capacitors, or an empty list if there were no capacitors.
    """
    if len(capacitors) == 0:
        return []

    values = []
    for c in capacitors:
        values.append(c.capacitance)

    if input_mode == "series":
        total = sum_series_capacitors(values)
    else:
        total = sum_parallel_capacitors(values)

    n = len(capacitors)
    each = round(total * n)

    new_capacitors = []
    for i in range(n):
        new_capacitors.append(Capacitor(each))
    return new_capacitors


def parallel_capacitors(capacitors: list[Capacitor], input_mode: str) -> list[Capacitor]:
    """
    Build a new parallel set of capacitors with the same total capacitance.

    The total of the original capacitors is found using input_mode, then
    split randomly across the same number of new capacitors so that they
    add up (in parallel) to that total.

    Args:
        capacitors: The original capacitors.
        input_mode: How the original capacitors are wired, "series" or "parallel".

    Returns:
        A list of new Capacitors, or an empty list if there were no capacitors.
    """
    if len(capacitors) == 0:
        return []

    values = []
    for c in capacitors:
        values.append(c.capacitance)

    if input_mode == "series":
        total = sum_series_capacitors(values)
    else:
        total = sum_parallel_capacitors(values)

    remaining = round(total)
    new_capacitors = []

    for i in range(len(capacitors) - 1):
        value = random.randint(0, remaining)
        new_capacitors.append(Capacitor(value))
        remaining = remaining - value

    new_capacitors.append(Capacitor(remaining))
    return new_capacitors


@route
def index(state: State) -> Page:
    """
    Show the home page with links to the resistor, capacitor, and results pages
    and a button to clear everything.

    Args:
        state: The current state of the site.

    Returns:
        The home page.
    """
    return Page(state, [
        "Circuit Calculator:",
        "Add resistors and capacitors, see the total resistance and capacitence, then build a new circuit!",
        Button("Resistors", resistor_page),
        Button("Capacitors", capacitor_page),
        Button("Results", results_page),
        Button("Clear All", clear_circuit),
    ])


@route
def resistor_page(state: State) -> Page:
    """
    Show the resistor page, where the user can add resistors, choose series or
    parallel, and remove resistors that were already added.

    Args:
        state: The current state of the site.

    Returns:
        The resistor page.
    """
    content = [
        "Resistors",
        state.message,
        "Resistance (ohms):",
        TextBox("value"),
        SelectBox("mode", ["series", "parallel"], state.resistor_mode),
        Button("Add", add_resistor),
    ]
    i = 0
    for r in state.resistors:
        content.append(str(r.resistance) + " ohms")
        content.append(Button("Remove", remove_resistor, [Argument("position", i)]))
        i = i + 1
    content.append(Button("Home", index))
    return Page(state, content)


@route
def add_resistor(state: State, value: str, mode: str) -> Page:
    """
    Add a resistor to the state if the input is a whole number greater than 0.
    Otherwise, set an error message. The chosen mode is saved either way.

    Args:
        state: The current state of the site.
        value: The text the user typed for the resistance.
        mode: The selected wiring mode, "series" or "parallel".

    Returns:
        The resistor page.
    """
    state.resistor_mode = mode
    if value.isdigit() and int(value) > 0:
        state.resistors.append(Resistor(int(value)))
        state.message = ""
    else:
        state.message = "Enter a whole number greater than 0"
    return resistor_page(state)


@route
def remove_resistor(state: State, position: int) -> Page:
    """
    Remove the resistor at the given position from the state.

    Args:
        state: The current state of the site.
        position: The index of the resistor to remove.

    Returns:
        The resistor page.
    """
    state.resistors.pop(position)
    return resistor_page(state)


@route
def capacitor_page(state: State) -> Page:
    """
    Show the capacitor page, where the user can add capacitors, choose series
    or parallel, and remove capacitors that were already added.

    Args:
        state: The current state of the site.

    Returns:
        The capacitor page.
    """
    content = [
        "Capacitors",
        state.message,
        "Capacitance (micro farad):",
        TextBox("value"),
        SelectBox("mode", ["series", "parallel"], state.capacitor_mode),
        Button("Add", add_capacitor),
    ]
    i = 0
    for c in state.capacitors:
        content.append(str(c.capacitance) + " farads")
        content.append(Button("Remove", remove_capacitor, [Argument("position", i)]))
        i = i + 1
    content.append(Button("Home", index))
    return Page(state, content)


@route
def add_capacitor(state: State, value: str, mode: str) -> Page:
    """
    Add a capacitor to the state if the input is a whole number greater than 0.
    Otherwise, set an error message. The chosen mode is saved either way.

    Args:
        state: The current state of the site.
        value: The text the user typed for the capacitance.
        mode: The selected wiring mode, "series" or "parallel".

    Returns:
        The capacitor page.
    """
    state.capacitor_mode = mode
    if value.isdigit() and int(value) > 0:
        state.capacitors.append(Capacitor(int(value)))
        state.message = ""
    else:
        state.message = "Enter a whole number greater than 0"
    return capacitor_page(state)


@route
def remove_capacitor(state: State, position: int) -> Page:
    """
    Remove the capacitor at the given position from the state.

    Args:
        state: The current state of the site.
        position: The index of the capacitor to remove.

    Returns:
        The capacitor page.
    """
    state.capacitors.pop(position)
    return capacitor_page(state)


@route
def results_page(state: State) -> Page:
    """
    Calculate the total resistance and total capacitance using each one's
    chosen wiring mode, save them in the state, and show them. A total is 0
    if there are no parts of that type.

    Args:
        state: The current state of the site.

    Returns:
        The results page.
    """
    r_values = []
    for r in state.resistors:
        r_values.append(r.resistance)

    c_values = []
    for c in state.capacitors:
        c_values.append(c.capacitance)

    if len(r_values) == 0:
        state.total_resistance = 0
    elif state.resistor_mode == "series":
        state.total_resistance = sum_series_resistors(r_values)
    else:
        state.total_resistance = sum_parallel_resistors(r_values)

    if len(c_values) == 0:
        state.total_capacitance = 0
    elif state.capacitor_mode == "series":
        state.total_capacitance = sum_series_capacitors(c_values)
    else:
        state.total_capacitance = sum_parallel_capacitors(c_values)

    return Page(state, [
        "Results",
        "Total resistance: " + str(round(state.total_resistance, 2)) + " ohms",
        "Total capacitance: " + str(round(state.total_capacitance, 2)) + " micro farads",
        Button("Convert", convert_page),
        Button("Home", index),
    ])


@route
def convert_page(state: State) -> Page:
    """
    Show the page for building an equivalent circuit, with a series/parallel
    choice and the newly built resistors and capacitors (if any).

    Args:
        state: The current state of the site.

    Returns:
        The convert page.
    """
    content = [
        "Build an equivalent circuit",
        "Same number of parts and same total, wired the way you choose.",
        SelectBox("output_mode", ["series", "parallel"]),
        Button("Build", convert_circuit),
    ]
    for r in state.new_resistors:
        content.append("Resistor: " + str(r.resistance) + " ohms")
    for c in state.new_capacitors:
        content.append("Capacitor: " + str(c.capacitance) + "micro farad")
    content.append(Button("Home", index))
    return Page(state, content)


@route
def convert_circuit(state: State, output_mode: str) -> Page:
    """
    Build new resistors and capacitors wired in the chosen mode that have
    the same totals as the current circuit, and save them in the state.

    Args:
        state: The current state of the site.
        output_mode: The wiring mode for the new circuit, "series" or "parallel".

    Returns:
        The convert page.
    """
    if output_mode == "series":
        state.new_resistors = series_resistors(state.resistors, state.resistor_mode)
        state.new_capacitors = series_capacitors(state.capacitors, state.capacitor_mode)
    else:
        state.new_resistors = parallel_resistors(state.resistors, state.resistor_mode)
        state.new_capacitors = parallel_capacitors(state.capacitors, state.capacitor_mode)
    return convert_page(state)


@route
def clear_circuit(state: State) -> Page:
    """
    Reset all resistors, capacitors, new circuit parts, totals, and the
    message in the state.

    Args:
        state: The current state of the site.

    Returns:
        The home page.
    """
    state.resistors = [] 
    state.capacitors = []
    state.new_resistors = []
    state.new_capacitors = []
    state.total_resistance = 0
    state.total_capacitance = 0
    state.message = ""
    return index(state)

set_website_title("Circuit Calculator")
set_site_information(
    author="Kareem Eljazzar",
    description="Add your circuit values, find the results, and create a new one!",
    sources="Thanks to my highschool physics teacher that inspired me ",
    planning=["project_planning_doc1.pdf", "project_planning_doc2.pdf" , "LLM_conversation.pdf"],
    links=["https://coolkareem.github.io/circuit-calculator/"]
)
hide_debug_information()
set_website_framed(False)

start_server(State([], [], "series", "series", 0.0, 0.0, [], [], ""))
