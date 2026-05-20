"""
Space Exploration Knowledge Base
A Python CLI application that uses nested dictionaries to store and query
information about monumental spacecraft, missions, and telescopes.
"""

# 1. Data Structure: Initialize the dictionary with exactly 20 unique facts.
# Each key is the Subject, and each value is a nested dictionary with 3 attributes.
knowledge_base = {
    "Apollo 11": {
        "category": "Manned Mission",
        "year": 1969,
        "fact": "The spaceflight that first landed humans on the Moon."
    },
    "Sputnik 1": {
        "category": "Satellite",
        "year": 1957,
        "fact": "The first artificial Earth satellite, launched by the Soviet Union."
    },
    "Voyager 1": {
        "category": "Space Probe",
        "year": 1977,
        "fact": "The farthest human-made object from Earth, currently in interstellar space."
    },
    "Hubble Space Telescope": {
        "category": "Telescope",
        "year": 1990,
        "fact": "A space telescope that has provided some of the most detailed images of deep space."
    },
    "James Webb Space Telescope": {
        "category": "Telescope",
        "year": 2021,
        "fact": "The largest optical telescope in space, designed to conduct infrared astronomy."
    },
    "Curiosity Rover": {
        "category": "Rover",
        "year": 2011,
        "fact": "A car-sized rover designed to explore the Gale crater on Mars."
    },
    "Perseverance Rover": {
        "category": "Rover",
        "year": 2020,
        "fact": "A Martian rover designed to search for signs of ancient microbial life."
    },
    "International Space Station": {
        "category": "Space Station",
        "year": 1998,
        "fact": "A multinational collaborative project representing the largest artificial object in space."
    },
    "Pioneer 10": {
        "category": "Space Probe",
        "year": 1972,
        "fact": "The first spacecraft to travel through the asteroid belt and make direct observations of Jupiter."
    },
    "Cassini": {
        "category": "Space Probe",
        "year": 1997,
        "fact": "A spacecraft that extensively studied the planet Saturn and its complex ring system."
    },
    "Voyager 2": {
        "category": "Space Probe",
        "year": 1977,
        "fact": "The only spacecraft to have visited either of the ice giants, Uranus and Neptune."
    },
    "Vostok 1": {
        "category": "Manned Mission",
        "year": 1961,
        "fact": "The first spaceflight to carry a human, Yuri Gagarin, into space."
    },
    "Apollo 13": {
        "category": "Manned Mission",
        "year": 1970,
        "fact": "Often called a 'successful failure' due to the safe return of the crew after an oxygen tank explosion."
    },
    "Skylab": {
        "category": "Space Station",
        "year": 1973,
        "fact": "The first United States space station, occupied for 24 weeks by three different crews."
    },
    "Mir": {
        "category": "Space Station",
        "year": 1986,
        "fact": "A Soviet (and later Russian) space station that held the record for the largest artificial satellite."
    },
    "Kepler Space Telescope": {
        "category": "Telescope",
        "year": 2009,
        "fact": "Discovered thousands of exoplanets by observing dips in the brightness of stars."
    },
    "New Horizons": {
        "category": "Space Probe",
        "year": 2006,
        "fact": "The first mission to perform a flyby study of the Pluto system and the Kuiper belt."
    },
    "Galileo Probe": {
        "category": "Space Probe",
        "year": 1989,
        "fact": "The first spacecraft to orbit Jupiter and deploy a descent probe into its atmosphere."
    },
    "Rosetta": {
        "category": "Space Probe",
        "year": 2004,
        "fact": "The first mission to successfully orbit and land a module (Philae) on a comet."
    },
    "Chandra X-ray Observatory": {
        "category": "Telescope",
        "year": 1999,
        "fact": "A flagship-class space telescope sensitive to X-ray sources 100 times fainter than any previous X-ray telescope."
    }
}


# 2. Logic & Functions
def query_kb(search_term: str) -> str:
    """
    Searches the knowledge base for a specific subject.
    
    Args:
        search_term (str): The subject name the user is looking for.
        
    Returns:
        str: A formatted string containing the subject's details or an error message.
    """
    # Convert search term to lowercase to ensure case-insensitive matching
    search_term_lower = search_term.strip().lower()
    
    # Iterate over the outer dictionary's keys and values
    for subject, details in knowledge_base.items():
        # Compare the lowercase version of the key with the lowercase search term
        if subject.lower() == search_term_lower:
            
            # --- NESTED DICTIONARY LOOKUP EXPLANATION ---
            # 'details' is the inner dictionary returned by matching the outer key ('subject').
            # We use square bracket notation e.g., details['category'] to extract the 
            # specific values from this inner nested dictionary.
            category = details['category']
            year = details['year']
            fact = details['fact']
            
            # Return formatted string with extracted nested data
            return (f"\n--- {subject.upper()} ---\n"
                    f"Category : {category}\n"
                    f"Year     : {year}\n"
                    f"Fact     : {fact}\n"
                    f"----------------------------")
            
    # If the loop finishes without returning, the key does not exist
    return f"\nOops! Fact not found. We don't have '{search_term}' in our current database."


def show_all_subjects() -> None:
    """Prints a clean, bulleted list of all subjects currently in the Knowledge Base."""
    print("\n--- Available Subjects ---")
    # Extract keys from the dictionary, sort them alphabetically, and print as a bulleted list
    for subject in sorted(knowledge_base.keys()):
        print(f" • {subject}")
    print("--------------------------")


# 3. Interface: CLI loop
def main():
    """Main function to run the Command Line Interface loop."""
    print("========================================")
    print(" Welcome to the Space Exploration KB!")
    print("========================================")
    
    while True:
        print("\nMain Menu:")
        print("1. Search for a specific space fact")
        print("2. See a list of all available subjects")
        print("3. Exit the program")
        
        choice = input("\nPlease select an option (1-3): ").strip()
        
        if choice == '1':
            search_term = input("Enter the name of a spacecraft, mission, or telescope: ")
            result = query_kb(search_term)
            print(result)
            
        elif choice == '2':
            show_all_subjects()
            
        elif choice == '3':
            print("\nExiting the Knowledge Base. Keep exploring the stars! Goodbye.")
            break
            
        else:
            print("\nInvalid input. Please enter 1, 2, or 3.")

# Execute the main function if this script is run directly
if __name__ == "__main__":
    main()