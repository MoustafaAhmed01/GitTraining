a = "     Moustafa Mekawy    "
print(a.strip())  # Output: "Moustafa Mekawy"
print(a.lstrip())  # Output: "Moustafa Mekawy    "
print(a.rstrip())  # Output: "     Moustafa Mekawy"
print(a.replace(" ", ""))  # Output: "MoustafaMekawy"
print(a.replace(" ", "_"))  # Output: "_____Moustafa_Mekawy_____"
print(a.split()) # >> Converts the string into a list of words, splitting at whitespace. Output: ['Moustafa', 'Mekawy']


e = 'moustafa'
print(e.upper())  # Output: "MOUSTAFA"
print(e.lower())  # Output: "moustafa"
print(e.capitalize())  # Output: "Moustafa"
print(e.center(20, '*'))  # Output: "*******moustafa*******"
