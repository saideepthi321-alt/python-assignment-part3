#Task1-File Read & Write Basics

#Part A-Write:
#opening file in write mode (this will create file or overwrite if already exists)
file = open("python_notes.txt", "w", encoding="utf-8")

#writing given 5 lines into file
file.write("Topic 1: Variables store data. Python is dynamically typed.\n")
file.write("Topic 2: Lists are ordered and mutable.\n")
file.write("Topic 3: Dictionaries store key-value pairs.\n")
file.write("Topic 4: Loops automate repetitive tasks.\n")
file.write("Topic 5: Exception handling prevents crashes.\n")

#closing file after writing to save the data
file.close()

print("File written successfully.")  

#Append lines
#opening file in append mode (this will NOT overwrite, just adds at end)
file = open("python_notes.txt", "a", encoding="utf-8")

#adding 2 more lines (own content)
file.write("Topic 6: Functions help reuse code.\n")
file.write("Topic 7: Modules allow code organisation.\n")

#closing file after writing to save the data
file.close()

print("Lines appended.")



#Part B-Read:
#opening file in read mode
file = open("python_notes.txt", "r", encoding="utf-8")

#read all lines into list
lines = file.readlines()

file.close()

#Print each line
for i in range(len(lines)):
    #strip() removes newline (\n) from end
    print(f"{i+1}. {lines[i].strip()}")

#counting total number of lines
total_lines = len(lines)
print("\nTotal number of lines:", total_lines)



#Searching
#asking user for keyword
keyword = input("\nEnter a keyword to search: ")

found = False  #flag to check if anything matched

print("\nMatching lines:")

for line in lines:
    #converting both to lowercase for case-insensitive search
    if keyword.lower() in line.lower():
        print(line.strip())
        found = True

#if no match found
if not found:
    print("No matching lines found for given keyword.")




#Task2-API integration

#first we need requests library to call API
import requests  #importing requests module
#Step 1-Fetch and Display Products:

#API URL to get 20 products
url = "https://dummyjson.com/products?limit=20"

#making GET request to API
response = requests.get(url)

#converting response to JSON (dictionary format)
data = response.json()

#extracting products list from JSON
products = data["products"]

#printing table header
print("ID  | Title                          | Category      | Price    | Rating")
print("----|--------------------------------|---------------|----------|-------")

#looping through each product and printing details
for p in products:
    print(f"{p['id']:<4}| {p['title'][:30]:<30}| {p['category']:<13}| ${p['price']:<8}| {p['rating']}")

#Step 2-Filter and Sort:
print("\n----- FILTERED (rating >= 4.5) & SORTED BY PRICE DESC -----\n")

#filtering products with rating >= 4.5
filtered = []

for p in products:
    if p["rating"] >= 4.5:
        filtered.append(p)  #adding to new list

#sorting filtered list based on price in descending order
#key tells sorting based on price
sorted_products = sorted(filtered, key=lambda x: x["price"], reverse=True)

#printing result
for p in sorted_products:
    print(f"{p['title']} | Price: ${p['price']} | Rating: {p['rating']}")



#Step 3-Search by Category:
print("\n----- LAPTOP PRODUCTS -----\n")
#API for laptops category
laptop_url = "https://dummyjson.com/products/category/laptops"

#making GET request
laptop_response = requests.get(laptop_url)

#converting to JSON
laptop_data = laptop_response.json()

#getting laptop products list
laptops = laptop_data["products"]

#printing laptop name and price
for p in laptops:
    print(f"{p['title']} - ${p['price']}")



#Step 4-POST Request (Simulated):
print("\n----- POST REQUEST RESPONSE -----\n")

#API endpoint for adding product
post_url = "https://dummyjson.com/products/add"

#creating JSON body (data to send)
new_product = {
    "title": "My Custom Product",
    "price": 999,
    "category": "electronics",
    "description": "A product I created via API"
}

#sending POST request with json body
post_response = requests.post(post_url, json=new_product)

#converting response to JSON
result = post_response.json()

#printing full response
print(result)


#Task 3-Exception Handling

import requests  #needed for API part


#Part A-Guarded Calculator:

def safe_divide(a, b):
    try:
        #trying normal division
        result = a / b
        return result
    
    except ZeroDivisionError:
        #if b = 0, division not possible
        return "Error: Cannot divide by zero"
    
    except TypeError:
        #if input is not number (like string etc)
        return "Error: Invalid input types"


#testing function with given values
print(safe_divide(10, 2))
print(safe_divide(10, 0))
print(safe_divide("ten", 2))


#Part B-Guarded File Reader:
def read_file_safe(filename):
    try:
        #trying to open file in read mode
        file = open(filename, "r", encoding="utf-8")
        
        content = file.read()  #reading full content
        file.close()  #closing file
        
        return content
    
    except FileNotFoundError:
        #if file not present
        print(f"Error: File '{filename}' not found.")
    
    finally:
        #this block will always run (very important concept)
        print("File operation attempt complete.")


#test read files
print(read_file_safe("python_notes.txt"))
print(read_file_safe("ghost_file.txt"))




#Part C-Robust API Calls:

url = "https://dummyjson.com/products?limit=5"

try:
    #adding timeout
    response = requests.get(url, timeout=5)
    
    data = response.json()
    
    for p in data["products"]:
        print(p["title"])

except requests.exceptions.ConnectionError:
    print("Connection failed. Please check your internet.")

except requests.exceptions.Timeout:
    print("Request timed out. Try again later.")

except Exception as e:
    #catching any other unknown error
    print("Error:", e)


#POST example
post_url = "https://dummyjson.com/products/add"

new_product = {
    "title": "My Custom Product",
    "price": 999,
    "category": "electronics",
    "description": "A product I created via API"
}

try:
    post_response = requests.post(post_url, json=new_product, timeout=5)
    print(post_response.json())

except requests.exceptions.ConnectionError:
    print("Connection failed. Please check your internet.")

except requests.exceptions.Timeout:
    print("Request timed out. Try again later.")

except Exception as e:
    print("Error:", e)


#Part D-Input Validation Loop:

while True:
    user_input = input("\nEnter a product ID to look up (1-100), or 'quit' to exit: ")

    #checking exit condition
    if user_input.lower() == "quit":
        print("Exiting program...")
        break

    #validating input (must be integer)
    if not user_input.isdigit():
        print("Invalid input. Please enter a number between 1 and 100.")
        continue

    product_id = int(user_input)

    #checking range
    if product_id < 1 or product_id > 100:
        print("Please enter ID in range 1 to 100.")
        continue

    #making API call only if valid input
    url = f"https://dummyjson.com/products/{product_id}"

    try:
        response = requests.get(url, timeout=5)

        #checking HTTP status code (not exception)
        if response.status_code == 404:
            print("Product not found.")
        
        elif response.status_code == 200:
            product = response.json()
            print(f"Title: {product['title']}, Price: ${product['price']}")

    except requests.exceptions.ConnectionError:
        print("Connection failed. Please check your internet.")

    except requests.exceptions.Timeout:
        print("Request timed out. Try again later.")

    except Exception as e:
        print("Error:", e)



#Task4-Logging to File

import requests
from datetime import datetime  #for timestamp

#Function to write Log entry
def log_error(function_name, error_type, message):
    #opening file in append mode (so old logs will not be deleted)
    file = open("error_log.txt", "a", encoding="utf-8")
    
    #getting current date and time
    timestamp = datetime.now()
    
    #formatting log line properly
    log_line = f"[{timestamp}] ERROR in {function_name}: {error_type} - {message}\n"
    
    #writing log into file
    file.write(log_line)
    
    file.close()  #closing file



#Triggering a connection error
print("\n--- TRIGGERING CONNECTION ERROR ---")

given_url = "https://this-host-does-not-exist-xyz.com/api"

try:
    response = requests.get(given_url, timeout=5)

except requests.exceptions.ConnectionError as e:
    print("Connection error occurred.")
    
    #logging the error
    log_error("fetch_products", "ConnectionError", str(e))



#Triggering a HTTP error
print("\n--- TRIGGERING HTTP ERROR ---")

url = "https://dummyjson.com/products/999" 

try:
    response = requests.get(url, timeout=5)
    
    #checking status code manually (not exception)
    if response.status_code != 200:
        print("Product not found (404).")
        
        #logging the error
        log_error("lookup_product", "HTTPError", f"{response.status_code} Not Found for product ID 999")

except requests.exceptions.ConnectionError:
    print("Connection failed.")

except requests.exceptions.Timeout:
    print("Timeout error.")

except Exception as e:
    print("Other error:", e)



#Read & Prit Log file
print("\n--- ERROR LOG CONTENT ---")

try:
    file = open("error_log.txt", "r", encoding="utf-8")
    
    content = file.read()  #reading file
    
    print(content)
    
    file.close()

except FileNotFoundError:
    print("Log file not found.")