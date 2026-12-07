from typing import Dict, List

def get_dict_values(age_dict: Dict[str, int]) -> List[int]:
    new_dict=[]
    for i,j in age_dict.items():
        new_dict.append(j)
    return new_dict

# do not modify below this line
print(get_dict_values({"Alice": 25, "Bob": 30, "Charlie": 35}))
print(get_dict_values({"Alice": 25, "Bob": 30, "Charlie": 35, "David": 40}))
