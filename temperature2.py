class TemperatureConverter:
    def __init__(self):
        pass
    
    def __celsius_to_fahrenheit(self, celsius):
        return (celsius * 9/5) + 32
    
    def __fahrenheit_to_celsius(self, fahrenheit):
        return (fahrenheit - 32) * 5/9
    
    def __kelvin_to_celsius(self, kelvin):
        return kelvin - 273.15
    
    def __celsius_to_kelvin(self, celsius):
        return celsius + 273.15
    
    def convert (self, input_value, input_type, output_type):
        if input_type == "Celsius":
            celsius = input_value
        elif input_type == "Fahrenheit":
            celsius = self.__fahrenheit_to_celsius(input_value)
        elif input_type == "Kelvin":
            celsius = self.__kelvin_to_celsius(input_value)
        else:
            print("Invalid input type")
            return 0

        if output_type == "Celsius":
            output_value = celsius
        elif output_type == "Fahrenheit":
            output_value = self.__celsius_to_fahrenheit(celsius)
        elif output_type == "Kelvin":
            output_value = self.__celsius_to_kelvin(celsius)
        else:
            print("Invalid output type")
            return 0
            
        return output_value

converter = TemperatureConverter()
print(converter.convert(100, 'Celsius', 'Fahrenheit'))
print(converter.convert(77, 'Fahrenheit', 'Celsius'))
print(converter.convert(77, 'Kelvin', 'Celsius'))