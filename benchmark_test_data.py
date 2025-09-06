test_data = [
    # University of California, Los Angeles
    {"input": "University of California, Los Angeles", "expected": "University of California, Los Angeles"},
    {"input": "UC Los Angeles", "expected": "University of California, Los Angeles"},
    {"input": "UCLA", "expected": "University of California, Los Angeles"},
    {"input": "U.C.L.A.", "expected": "University of California, Los Angeles"},
    {"input": "Univ of California Los Angeles", "expected": "University of California, Los Angeles"},

    # University of California, Berkeley
    {"input": "UC Berkly", "expected": "University of California, Berkeley"},
    {"input": "University of California Berkeley", "expected": "University of California, Berkeley"},
    {"input": "UC Berkeley", "expected": "University of California, Berkeley"},
    {"input": "Berkeley Univ", "expected": "University of California, Berkeley"},
    {"input": "Berkeley CA", "expected": "University of California, Berkeley"},

    # Massachusetts Institute of Technology
    {"input": "Massachusetts Institute of Technology", "expected": "Massachusetts Institute of Technology"},
    {"input": "MIT", "expected": "Massachusetts Institute of Technology"},
    {"input": "Mass Inst Tech", "expected": "Massachusetts Institute of Technology"},
    {"input": "M.I.T.", "expected": "Massachusetts Institute of Technology"},

    # Stanford University
    {"input": "Stanford University", "expected": "Stanford University"},
    {"input": "Stanford", "expected": "Stanford University"},
    {"input": "Stamford Univ", "expected": "Stanford University"},
    {"input": "Stanford CA", "expected": "Stanford University"},

    # Harvard University
    {"input": "Harvard University", "expected": "Harvard University"},
    {"input": "Harvard", "expected": "Harvard University"},
    {"input": "Havard", "expected": "Harvard University"},
    {"input": "Harverd University", "expected": "Harvard University"},

    # Yale University
    {"input": "Yale University", "expected": "Yale University"},
    {"input": "Yale", "expected": "Yale University"},
    {"input": "Yael Univ", "expected": "Yale University"},

    # Princeton University
    {"input": "Princeton University", "expected": "Princeton University"},
    {"input": "Princeton", "expected": "Princeton University"},
    {"input": "Prinseton Univ", "expected": "Princeton University"},

    # California Institute of Technology
    {"input": "California Institute of Technology", "expected": "California Institute of Technology"},
    {"input": "Caltech", "expected": "California Institute of Technology"},
    {"input": "Cal Tech", "expected": "California Institute of Technology"},
    {"input": "CIT Pasadena", "expected": "California Institute of Technology"},

    # Carnegie Mellon University
    {"input": "Carnegie Mellon University", "expected": "Carnegie Mellon University"},
    {"input": "CMU", "expected": "Carnegie Mellon University"},
    {"input": "Carnage Mellon", "expected": "Carnegie Mellon University"},
    {"input": "CM Univ", "expected": "Carnegie Mellon University"},

    # University of Southern California
    {"input": "University of Southern California", "expected": "University of Southern California"},
    {"input": "USC", "expected": "University of Southern California"},
    {"input": "U.S.C.", "expected": "University of Southern California"},
    {"input": "Southern Cal Univ", "expected": "University of Southern California"},

    # University of Chicago
    {"input": "University of Chicago", "expected": "University of Chicago"},
    {"input": "UChicago", "expected": "University of Chicago"},
    {"input": "Univ Chicago", "expected": "University of Chicago"},
    {"input": "Chicago Uni", "expected": "University of Chicago"},

    # Columbia University
    {"input": "Columbia University", "expected": "Columbia University"},
    {"input": "Columbia", "expected": "Columbia University"},
    {"input": "Columbia NYC", "expected": "Columbia University"},

    # New York University
    {"input": "New York University", "expected": "New York University"},
    {"input": "NYU", "expected": "New York University"},
    {"input": "N.Y.U.", "expected": "New York University"},
    {"input": "New York Uni", "expected": "New York University"},

    # University of Pennsylvania
    {"input": "University of Pennsylvania", "expected": "University of Pennsylvania"},
    {"input": "UPenn", "expected": "University of Pennsylvania"},
    {"input": "U Penn", "expected": "University of Pennsylvania"},
    {"input": "Penn Uni", "expected": "University of Pennsylvania"},

    # University of Michigan
    {"input": "University of Michigan", "expected": "University of Michigan"},
    {"input": "UMich", "expected": "University of Michigan"},
    {"input": "U of M", "expected": "University of Michigan"},
    {"input": "Michigan Univ", "expected": "University of Michigan"},

    # University of Texas
    {"input": "University of Texas", "expected": "University of Texas"},
    {"input": "UT Austin", "expected": "University of Texas"},
    {"input": "U.T. Austin", "expected": "University of Texas"},
    {"input": "Austin Univ", "expected": "University of Texas"},

    # University of Washington
    {"input": "University of Washington", "expected": "University of Washington"},
    {"input": "UW", "expected": "University of Washington"},
    {"input": "U Dub", "expected": "University of Washington"},
    {"input": "Washington Univ", "expected": "University of Washington"},

    # Duke University
    {"input": "Duke University", "expected": "Duke University"},
    {"input": "Duke", "expected": "Duke University"},
    {"input": "Dook", "expected": "Duke University"},
    {"input": "Duke NC", "expected": "Duke University"},

    # Cornell University
    {"input": "Cornell University", "expected": "Cornell University"},
    {"input": "Cornell", "expected": "Cornell University"},
    {"input": "Cornel", "expected": "Cornell University"},

    # Brown University
    {"input": "Brown University", "expected": "Brown University"},
    {"input": "Brown", "expected": "Brown University"},
    {"input": "Brown Uni", "expected": "Brown University"},

    # Northwestern University
    {"input": "Northwestern University", "expected": "Northwestern University"},
    {"input": "Northwestern", "expected": "Northwestern University"},
    {"input": "NWestern Univ", "expected": "Northwestern University"},

    # University of Wisconsin
    {"input": "University of Wisconsin", "expected": "University of Wisconsin"},
    {"input": "UW Madison", "expected": "University of Wisconsin"},
    {"input": "Wisc Univ", "expected": "University of Wisconsin"},
    {"input": "Wisconsin Uni", "expected": "University of Wisconsin"},

    # Georgia Institute of Technology
    {"input": "Georgia Institute of Technology", "expected": "Georgia Institute of Technology"},
    {"input": "Georgia Tech", "expected": "Georgia Institute of Technology"},
    {"input": "GaTech", "expected": "Georgia Institute of Technology"},
    {"input": "GT Atlanta", "expected": "Georgia Institute of Technology"},

    # University of Illinois Urbana-Champaign
    {"input": "University of Illinois Urbana-Champaign", "expected": "University of Illinois Urbana-Champaign"},
    {"input": "UIUC", "expected": "University of Illinois Urbana-Champaign"},
    {"input": "Urbana Univ", "expected": "University of Illinois Urbana-Champaign"},
    {"input": "Illinois Uni", "expected": "University of Illinois Urbana-Champaign"},

    # University of Florida
    {"input": "University of Florida", "expected": "University of Florida"},
    {"input": "UF", "expected": "University of Florida"},
    {"input": "U.F.", "expected": "University of Florida"},
    {"input": "Florida Uni", "expected": "University of Florida"},
]
