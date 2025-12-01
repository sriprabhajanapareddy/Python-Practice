# write a program to convert a dictionary into JSON object and vice versa.

import json
person_dict = {"name":"prabha","age":27}

person_json = json.dumps(person_dict)
print("json:",person_json)

person_dict_again = json.loads(person_json)
print("dictionary:",person_dict_again) 

