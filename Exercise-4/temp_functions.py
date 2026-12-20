"""
Functions for converting and classifying temperatures.

Author: Adede Kevin 19.12.2026

Functions
---------
fahr_to_celsius(temp fahrenheit)
    Converts a temperature value from Fahrenheit to Celsius.
temp_classifier(temp_celsius)
    Classifies a Celsius tmeperature into an integer class from 0 to 3.

"""


def fahr_to_celsius(temp_fahrenheit):
    """ 
    Converts temperature in fahrenheit to degrees Celsius.

    Parameters
    ----------
    temp_fahrenheit: <numerical>
        Temperature in fahreinheit

    Returns
    -------
    <float>
        Converted temperature.
    """
    converted_temp = (temp_fahrenheit - 32) / 1.8   
    return converted_temp


def temp_classifier(temp_celsius):
    """ 
    Classifies temperature into 4 classes of integer from 0-3 

    Parameters
    ----------
    temp_celsius: <numerial>
        Temperature in celsius

    Returns
    -------
    <float>
        temperature class from 0-3 depending on several criterias.
        
    """
# conditional statements (if/elif) makes the classification possible
    
    if temp_celsius < -2:
        return 0
    elif temp_celsius >= -2 and temp_celsius < 2:
        return 1
    elif temp_celsius >= 2 and temp_celsius < 15:
        return 2
    elif temp_celsius >= 15:
        return 3
    
       