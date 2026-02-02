from faker import Faker
import pandas as pd

def create_employee_dataset(records = 200):
    fk = Faker()
    department_list = ["HR","QA","Sales","Marketing"]
    data = []
    min_salary = 10000
    max_salary = 50000


    for i in range(records):
        employee = {
            "emp_id": i + 1,
            "name": fk.name(),
            "city": fk.city(),
            "department":fk.random_element(department_list),
            "salary" : fk.random_int(min_salary,max_salary)
        }

        data.append(employee)

    df = pd.DataFrame(data)

    return df



if __name__ == "__main__":
    sample_data = create_employee_dataset()
    print(sample_data)





