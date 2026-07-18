#working with JSON data in python
"""
import json

people_string = '''
{
    "people": [
        {
            "name": "John",
            "phone": "8529637410",
            "emails": ["johnbeing@gmail.com", "johnsmith@gmail.com"],
            "has_license": false
        },
        {
            "name": "Jin",
            "phone": "3697531594",
            "emails": null,
            "has_license": true   
        }
    ]
}
'''

data = json.loads(people_string)
print(data)

print()

print(type(data))       #prints dict 

print()

print(type(data['people']))     #prints list 

print()

for p in data['people']:        #prints onle item of list at a time basicly it has 2 and it will print 2 lines 
    print(p)

print()

for p in data['people']:        #this will print only the names of the json data in the list  
    print(p['name'])

print()

# using the dump methon in the example

for p in data['people']:
    del p['phone']

#new_str = json.dumps(data)     
#new_str = json.dumps(data, indent = 2)  # using the indent operator 
new_str = json.dumps(data, indent = 2, sort_keys = True)        #this is used to sort the data 
print(new_str)

"""
'''
#file opening example and work on it 
import json

with open('states.json') as f:
    data = json.load(f)

for s in data['states']:        #this prints all in dict type
    print(s)

print()

for s in data['states']:        #this prints all the name and abbreviation 
    print(s['name'], s['abbreviation'])

print()

for s in data['states']:
    del s['area_code']

with open('new_states', 'w') as f:
    #json.dump(data, f)  #this will dump the data in a compressed manner 
    json.dump(data, f, indent = 2)  #this will indent and keep it in proper organised manner 
'''

# real world example using the yahoo Finance API from the web 

import json
from urllib.request import urlopen

# Get sample posts (like blog posts)
with urlopen("https://jsonplaceholder.typicode.com/posts") as response:
    data = json.loads(response.read())
    print(f"Got {len(data)} posts")
    print(json.dumps(data[0], indent=2))  # Print first post nicely

# Get users
with urlopen("https://jsonplaceholder.typicode.com/users") as response:
    users = json.loads(response.read())
    print(json.dumps(users[0], indent=2))  # First user with address, company, etc.