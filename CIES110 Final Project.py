# Name: Zachary Suggs
# Date: October 19, 2025
# Purpose: Download and Analyze local weather data using NOAA API
# Coded and Debugged in PyCharm

# Import
from noaa_sdk import noaa
import matplotlib.pyplot as plt
import statistics

# Name
name = 'Zachary Suggs'
print('Program by:', name)

# Date Range (2 weeks before yesterday)
startDate = '2025-10-04'
endDate = '2025-10-18'

# NOAA object
n = noaa.NOAA()

# Weather observations
observations = n.get_observations('32502', 'US', start=startDate, end=endDate)

# Lists for temperature and humidity
temp = []
humidity = []

# Cloudy day counter
cloudy_days = 0

# Observations loop
print('Date\t\tTemp (°C)\tHumidity (%)\tConditions')
for obs in observations:
    date = obs.get('timestamp', 'N/A')[:10]
    condition = obs.get('textDescription', 'N/A')

    # Check and safely append temperature
    if 'temperature' in obs and obs['temperature'] and obs['temperature']['value'] is not None:
        temp.append(obs['temperature']['value'])

    # Check and safely append humidity
    if 'relativeHumidity' in obs and obs['relativeHumidity'] and obs['relativeHumidity']['value'] is not None:
        humidity.append(obs['relativeHumidity']['value'])

    print(
        f"{date}\t{obs.get('temperature', {}).get('value', 'N/A')}\t\t{obs.get('relativeHumidity', {}).get('value', 'N/A')}\t\t{condition}")

    # Count cloudy days
    if 'Cloudy' in condition:
        cloudy_days += 1

# Data check
if not temp or not humidity:
    print('\nNo data found for this range or ZIP. Try adjusting your dates.')
else:
    # Convert Celsius to Fahrenheit
    temp_f = [(t * 9 / 5) + 32 for t in temp]

    # Plot: Temperature vs Humidity
    plt.figure(figsize=(10, 6))
    plt.plot(temp, label='Temperature (°C)', marker='o', color='red')
    plt.plot(humidity, label='Humidity (%)', marker='x', color='blue')
    plt.title('Temperature vs Humidity (Pensacola, FL - 32502)')
    plt.xlabel('Observation Points')
    plt.ylabel('Values')
    plt.legend()
    plt.grid(True)
    plt.savefig('weather.png')
    plt.close()

    # Data for Box Plot
    box_data = [temp, humidity]

    # Box Plot
    plt.figure(figsize=(8, 6))
    plt.boxplot([temp, humidity], labels=['Temp (°C)', 'Humidity (%)'])
    plt.title('Box Plot: Temperature vs Humidity (Pensacola, FL)')
    plt.savefig('boxplot.png')
    plt.close()

    # Bar Plot
    plt.figure(figsize=(10, 6))
    plt.bar(range(len(temp_f)), temp_f, color='orange')
    plt.title('Temperature (°F) Distribution - Pensacola, FL')
    plt.xlabel('Observation Number')
    plt.ylabel('Temperature (°F)')
    plt.savefig('barplot.png')
    plt.close()

    # statistics

    avg_temp = sum(temp) / len(temp)
    low_temp = min(temp)
    high_temp = max(temp)

    avg_temp_f = round(sum(temp_f) / len(temp_f), 2)
    low_temp_f = min(temp_f)
    high_temp_f = max(temp_f)

    avg_humidity = round(sum(humidity) / len(humidity), 2)
    min_humidity = min(humidity)
    max_humidity = max(humidity)

    # print
    print('\nWeather Statistics (°C)')
    print('The average temperature was:', round(avg_temp, 2))
    print('The lowest temperature was:', low_temp)
    print('The highest temperature was:', high_temp)

    print('\nTemperature Stats (°F)')
    print('Average:', avg_temp_f)
    print('Lowest:', low_temp_f)
    print('Highest', high_temp_f)

    print('\nHumidity Stats (%)')
    print('Average:', avg_humidity)
    print('Lowest:', min_humidity)
    print('Highest', max_humidity)

    print(f'\nNUmber of cloudy days: {cloudy_days}')
    print(f'Total Data Rows COllected: {len(temp)}')

    print('\nPlots created: weather.png, boxplot.png, barplot.png')





