import streamlit as st

def calculate_bmi(weight, height):
    try:
        bmi = weight / (height ** 2)
        return bmi
    except ZeroDivisionError:
        return 0

def get_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 25:
        return "Normal weight"
    elif 25 <= bmi < 30:
        return "Overweight"
    else:
        return "Obese"

def main():
    st.title("BMI Calculator")
    st.write("Calculate your Body Mass Index (BMI) and find out your weight category.")

    # Unit Selection
    col1, col2 = st.columns(2)
    with col1:
        weight_unit = st.selectbox("Weight Unit", ["Kilograms", "Pounds"])
    with col2:
        height_unit = st.selectbox("Height Unit", ["Meters", "Centimeters", "Feet"])

    # Input Fields
    weight = st.number_input(f"Enter your weight in {weight_unit}", min_value=0.0, format="%.2f")
    height = st.number_input(f"Enter your height in {height_unit}", min_value=0.0, format="%.2f")

    if st.button("Calculate BMI"):
        if weight > 0 and height > 0:
            # Conversion logic
            weight_kg = weight
            if weight_unit == "Pounds":
                weight_kg = weight * 0.453592

            height_m = height
            if height_unit == "Centimeters":
                height_m = height / 100
            elif height_unit == "Feet":
                height_m = height * 0.3048

            result = calculate_bmi(weight_kg, height_m)
            category = get_category(result)
            
            st.success(f"Your BMI is: {result:.2f}")
            st.info(f"Category: {category}")
        else:
            st.error("Please enter valid weight and height.")

if __name__ == "__main__":
    main()
