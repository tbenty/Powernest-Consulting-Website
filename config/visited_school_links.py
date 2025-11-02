"""
Mapping of human-friendly school names to their official website URLs.

How it works:
- Keys should match the cleaned name derived from the logo filename as shown in the image alt text
  on the Colleges Visited page (e.g., "Harvard University", "MIT").
- Values are full URLs (include https://).

Edit this mapping to add or correct links. Any logo without a matching key will render without a link.
"""

SCHOOL_LINKS = {
    # University of Texas at Austin
    "University of Texas at Austin": "https://www.utexas.edu/",
    "Angelo State University": "https://www.angelo.edu/",
    "University of North Texas": "https://www.unt.edu/",

    # Examples (remove or replace these as needed):
    # "Harvard University": "https://www.harvard.edu/",
    # "MIT": "https://www.mit.edu/",
    # "Stanford University": "https://www.stanford.edu/",
}
