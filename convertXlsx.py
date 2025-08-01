import pandas as pd

# Corrected and simplified data (example)
data = {
    "Phone Number": [
        9876543220, 9876543221, 9876543222, 9876543223, 9876543224,
        9876543225, 9876543226, 9876543227, 9876543228, 9876543229
    ],
    "Irrigation Practice": [
        "Borewell", "Well", "River", "Drip Irrigation", "Borewell",
        "Well", "River", "Drip Irrigation", "Borewell"
        # Missing one element to simulate an error
    ],
    "Fertilizers Used": [
        "Chemical", "Organic", "Bioinputs", "Chemical", "Organic",
        "Bioinputs", "Chemical", "Organic", "Bioinputs", "Chemical"
    ],
    "Transplanting": [
        "Manual", "Machine", "Manual", "Machine", "Manual",
        "Machine", "Manual", "Machine", "Manual", "Machine"
    ],
    "Crops Grown": [
        "Wheat", "Rice", "Maize", "Soybeans", "Sugarcane",
        "Cotton", "Barley", "Potatoes", "Tomatoes", "Carrots"
    ],
    "Yield (tons)": [
        6, 5, 7, 4, 9, 3, 8, 10, 6, 7
    ],
    "Sustainable Development Suggestion": [
        "Consider switching to drip irrigation and using a combination of organic and bioinput fertilizers.",
        "Implement bioinput fertilizers and explore precision farming techniques.",
        "Use drip irrigation to conserve water and maintain soil health with organic fertilizers.",
        "Gradually replace chemical fertilizers with organic or bioinputs for better soil health.",
        "Introduce bioinput fertilizers and explore rainwater harvesting to supplement borewell irrigation.",
        "Integrate crop rotation with legumes and use drip irrigation for water efficiency.",
        "Transition to organic fertilizers and implement rainwater harvesting to reduce river dependency.",
        "Maintain current practices, with continuous monitoring for any potential improvements.",
        "Use a combination of drip irrigation and rainwater harvesting to optimize water usage.",
        "Gradually incorporate organic fertilizers and switch to drip irrigation for better efficiency."
    ]
}

# Print lengths of each column to identify the issue
for key, value in data.items():
    print(f"{key}: {len(value)}")

# Convert the data dictionary into a pandas DataFrame
df = pd.DataFrame(data)

# Define the output file path
output_file = "agricultural_data.xlsx"

# Write the DataFrame to an Excel file
df.to_excel(output_file, index=False)

print(f"Excel file '{output_file}' has been created successfully.")
