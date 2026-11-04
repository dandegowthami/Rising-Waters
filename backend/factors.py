"""
Factor details shown in the UI and advice given for high-risk factors.
Every factor is scored 0 (low risk) to 10 (high risk).
"""

GROUPS = ["Rainfall and climate", "Land and environment", "Water infrastructure", "People and planning"]

FACTORS = {
    # Rainfall and climate
    "MonsoonIntensity": ("Monsoon rainfall intensity", GROUPS[0],
        "Track IMD rainfall warnings closely and pre-position pumps and relief teams before heavy-rain days."),
    "ClimateChange": ("Climate change impact", GROUPS[0],
        "Plan for heavier and more frequent extreme rainfall when designing drains, embankments and buildings."),
    "CoastalVulnerability": ("Coastal vulnerability", GROUPS[0],
        "Protect and restore mangroves and dunes, and keep cyclone and storm-surge evacuation routes ready."),

    # Land and environment
    "TopographyDrainage": ("Poor natural drainage (low-lying land)", GROUPS[1],
        "Map low-lying pockets, avoid building there and keep natural drainage paths open."),
    "Deforestation": ("Deforestation", GROUPS[1],
        "Plant trees on slopes and riverbanks so the soil absorbs more rain and slows runoff."),
    "Siltation": ("River siltation", GROUPS[1],
        "Desilt rivers, canals and reservoirs before the monsoon to restore their carrying capacity."),
    "Landslides": ("Landslide risk", GROUPS[1],
        "Stabilise slopes, avoid cutting hillsides and evacuate slope areas during continuous heavy rain."),
    "Watersheds": ("Watershed degradation", GROUPS[1],
        "Build check dams and contour trenches to hold rainwater in the catchment."),
    "WetlandLoss": ("Wetland loss", GROUPS[1],
        "Protect lakes and wetlands from filling and encroachment; they store floodwater naturally."),
    "AgriculturalPractices": ("Harmful farming practices", GROUPS[1],
        "Encourage contour farming and cover crops to reduce soil erosion and runoff."),

    # Water infrastructure
    "RiverManagement": ("Poor river management", GROUPS[2],
        "Strengthen embankments, clear river channels and coordinate dam releases with downstream areas."),
    "DamsQuality": ("Poor dam condition", GROUPS[2],
        "Inspect and repair dams before the monsoon and keep emergency release plans ready."),
    "DrainageSystems": ("Weak drainage system", GROUPS[2],
        "Clear blocked storm drains and add pumping capacity in waterlogging hotspots."),
    "DeterioratingInfrastructure": ("Deteriorating infrastructure", GROUPS[2],
        "Repair weak bridges, roads and culverts that can fail or block water during floods."),

    # People and planning
    "Urbanization": ("Rapid urbanisation", GROUPS[3],
        "Add permeable surfaces, rain gardens and rainwater harvesting to reduce concrete runoff."),
    "Encroachments": ("Encroachment on floodplains", GROUPS[3],
        "Stop construction on floodplains and riverbeds and clear encroachments on drains."),
    "PopulationScore": ("Population pressure", GROUPS[3],
        "Plan shelters, boats and relief supplies sized for the number of people at risk."),
    "IneffectiveDisasterPreparedness": ("Weak disaster preparedness", GROUPS[3],
        "Run evacuation drills, set up early-warning alerts and train local response volunteers."),
    "InadequatePlanning": ("Inadequate planning", GROUPS[3],
        "Use flood-risk maps in land-use planning and enforce flood-safe building rules."),
    "PoliticalFactors": ("Governance issues", GROUPS[3],
        "Assign clear responsibility for flood control and fund maintenance before the monsoon."),
}

FLOOD_MESSAGE = {
    "text": "High flood risk. Take action now:",
    "steps": [
        "Move to higher ground",
        "Keep an emergency kit ready",
        "Avoid walking or driving through floodwater",
        "Call 112 in an emergency",
    ],
}

NO_FLOOD_MESSAGE = {
    "text": "Low flood risk. Conditions are safe.",
    "steps": [
        "Keep checking weather updates",
        "Keep drains clear",
    ],
}
