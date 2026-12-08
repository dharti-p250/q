3) student
from google.colab import files
uploaded = files.upload()
import pandas as pd
df = pd.read_csv("studentsdata.csv")
print(df)
print(df.to_string())
print("\nMissing Values:")
print(df.isnull().sum())
print("\nDataset Information:")
df.info()
print("\nFirst 5 Rows:")
print(df.head())
print("\nStatistical Description:")
print(df.describe())
print("\nGender Count:")
print(df["Gender"].value_counts())
print("Average Student ID:", df["Student_ID"].mean())
print("Average Marks:", df["Marks"].mean())
print("Maximum Marks:", df["Marks"].max())
print("Minimum Marks:", df["Marks"].min())
4)Exploratory data analysis using python
 import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
df = pd.read_csv(url)
df.shape
print("======= First Five Rows =======")
display(df.head())
print("\n======= Last Five Rows =======")
display(df.tail())
print("\n======= Random Five Rows =======")
display(df.sample(5, random_state=42))
print("====== df.info() ======")
df.info()
print("\n====== Column Names ======")
print(df.columns.tolist())
print("\n====== Data Types ======")
print(df.dtypes)
num_cols = df.select_dtypes(include=np.number).columns.tolist()
cat_cols = df.select_dtypes(include='object').columns.tolist()
print("Numerical Columns:", num_cols)
print("Categorical Columns:", cat_cols)
print(df.describe())
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])
print(df.columns)
print(df.columns.tolist())
print("\n====== Missing Values ======")
print(df.isnull().sum())
missing_percentage = (df.isnull().sum() / len(df)) * 100
print("\n====== Missing Percentage ======")
print(missing_percentage)
sns.set_style("whitegrid")
plt.figure(figsize=(7,5))
sns.countplot(data=df, x="Pclass")
plt.title("Number of Passengers in Passenger Class")
plt.xlabel("Passenger Class")
plt.ylabel("Number of Passengers")
plt.show()
plt.figure(figsize=(8,5))
plt.hist(df["Fare"].dropna(), bins=20)
plt.title("Fare Distribution")
plt.xlabel("Fare")
plt.ylabel("Number of Passengers")
plt.show()
plt.figure(figsize=(8,5))
plt.hist(df["Age"].dropna(), bins=20)
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Passengers")
plt.show()
plt.figure(figsize=(8,5))
sns.countplot(data=df, x="Sex", hue="Survived")
plt.title("Survival Count by Gender")
plt.xlabel("Gender")
plt.ylabel("Number of Passengers")
plt.show()
plt.figure(figsize=(10,7))
numeric_df = df.select_dtypes(include="number")
sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap")
plt.show()
5)parsing & processing 
import requests
import json
import pandas as pd
url = "https://jsonplaceholder.typicode.com/users"
print(url)
response = requests.get(url)
print(response.status_code)
data = response.json()
print(type(data))
print(data[0])
user = data[0]
print("ID:", user["id"])
print("Name:", user["name"])
print("Username:", user["username"])
print("Email:", user["email"])
address = user["address"]
print("Street:", address["street"])
print("Suite:", address["suite"])
print("City:", address["city"])
print("Zipcode:", address["zipcode"])
geo = user["address"]["geo"]
print("Latitude:", geo["lat"])
print("Longitude:", geo["lng"])
company = user["company"]
print("Company:", company["name"])
print("Catch Phrase:", company["catchPhrase"])
print("Business:", company["bs"])
records = []
for user_data in data:
    record = {
        "User_ID": user_data["id"],
        "Name": user_data["name"],
        "Username": user_data["username"],
        "Email": user_data["email"],
        "City": user_data["address"]["city"],
        "Zipcode": user_data["address"]["zipcode"],
        "Latitude": user_data["address"]["geo"]["lat"],
        "Longitude": user_data["address"]["geo"]["lng"],
        "Company": user_data["company"]["name"]
    }
    records.append(record)
df = pd.DataFrame(records)
df
print(df.shape)
print(df.columns)
print(df.dtypes)
df["Latitude"] = pd.to_numeric(df["Latitude"])
df["Longitude"] = pd.to_numeric(df["Longitude"])
print(df.dtypes)
city_count = df["City"].value_counts()
print(city_count)
print(df[["Name", "Company"]])
result = df[df["City"] == "Gwenborough"]
print(result)
sorted_df = df.sort_values("Name")
print(sorted_df[["User_ID", "Name", "City"]])
selected_data = df[["User_ID", "Name", "Email", "City", "Company"]]
print(selected_data)
city = user.get("address", {}).get("city", "Unknown")
print(city)
company_name = user.get("company", {}).get("name", "Unknown")
print(company_name)
records = []
for user in data:
    address = user.get("address", {})
    geo = address.get("geo", {})
    company = user.get("company", {})
    record = {
        "User_ID": user.get("id"),
        "Name": user.get("name"),
        "Username": user.get("username"),
        "Email": user.get("email"),
        "Street": address.get("street"),
        "City": address.get("city"),
        "Zipcode": address.get("zipcode"),
        "Latitude": geo.get("lat"),
        "Longitude": geo.get("lng"),
        "Company": company.get("name")
    }
    records.append(record)
df = pd.DataFrame(records)
df.head()
df.to_csv("users_transformed.csv", index=False)
new_df = pd.read_csv("users_transformed.csv")
print(new_df.head())
print(new_df.shape)
6)rest apis 
import requests
import pandas as pd
print("Libraries ready")
url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)
print("Status Code:", response.status_code)
data = response.json()
print("\nFirst Record from API:")
print(data[0])
df = pd.json_normalize(data)
df.head()
df.to_csv("users_data.csv", index=False)
print("File saved successfully")
print("Total Records:", len(df))
print("Total Columns:", len(df.columns))
from google.colab import files
files.download("users_data.csv")
posts_url = "https://jsonplaceholder.typicode.com/posts?userId=1"
posts_response = requests.get(posts_url)
print("Status Code:", posts_response.status_code)
posts_data = posts_response.json()
posts_df = pd.json_normalize(posts_data)
print("Total posts by user 1:", len(posts_df))
posts_df.head()
import time
start = time.time()
response = requests.get(url)
end = time.time()
print("Response Time:", end - start, "seconds")
7)assessment cleaning transformation using python
 import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import MinMaxScaler, StandardScaler
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 150)
print("Libraries imported successfully")
print("Pandas version:", pd.__version__)
import io
data = """id,name,email,phone,join_date,salary
1,John Doe,john.doe@email.com,123-456-7890,2021-01-15,$50000
2, Jane Smith ,jane.smith@email.com,987 654 3210,2022/03/10,60000
3,Bob Johnson,bob@email,555-555-5555,2020-11-22,"$45,000"
4,Alice Brown,alice.b@email.com,,2023-05-01,75000
4,Alice Brown,alice.b@email.com,,2023-05-01,75000
5,Charlie Green,charlie.g@email.com,111-222-3333,N/A,$80000
6,NULL,null.user@email.com,444-555-6666,2019-08-30,55000
"""
raw = pd.read_csv(io.StringIO(data), keep_default_na=False)
print("Raw dataset loaded successfully. Shape:", raw.shape)
display(raw)
print("Shape:", raw.shape)
print("Column Names:", list(raw.columns))
print("Data Types:\n", raw.dtypes)
print("\nFirst 5 Rows:")
display(raw.head())
print("\nLast 5 Rows:")
display(raw.tail())
print("\nDataset Description:")
display(raw.describe(include='all').T)
print("\nDataset Information:")
raw.info()
missing_report = pd.DataFrame({
    'Empty_String': (raw == '').sum(),
    'Literal_NA': (raw == 'N/A').sum(),
    'Total_Percent': (((raw == '') | (raw == 'N/A')).sum() / len(raw) * 100)
}).sort_values("Total_Percent", ascending=False)
display(missing_report[missing_report["Total_Percent"] > 0])
print("Fully duplicate rows:", raw.duplicated().sum())
print("Duplicate Names:", raw['name'].duplicated().sum())
display(raw[raw.duplicated(keep=False)].sort_values('name'))
10)file based vs relationnal
 import numpy as np
import pandas as pd
sample_data = {
    "Student_ID": [1001, 1002, 1003, 1004, 1005],
    "Name": ["Amaan", "Rahil", "Arif", "Sameer", "Danish"],
    "Department": ["MCA", "MSc IT", "MCA", "MSc IT", "MCA"],
    "Semester": [1, 1, 2, 1, 1],
    "Marks": [85, 78, 92, 88, 74],
}
df_sample = pd.DataFrame(sample_data)
df_sample.to_csv("students.csv", index=False)
print("Student records saved successfully.")
print(df_sample)
rng = np.random.default_rng(42)
n_large = 10000
departments = ["MCA", "MSc IT", "BCA", "BSc IT"]
df_10k = pd.DataFrame({
    "Student_ID": np.arange(1001, 1001 + n_large),
    "Name": [f"Student_{i}" for i in range(1, n_large + 1)],
    "Department": rng.choice(departments, size=n_large),
    "Semester": rng.integers(1, 5, size=n_large),
    "Marks": rng.integers(40, 100, size=n_large),
})
df_10k.to_csv("students_10k.csv", index=False)
print(f"\nGenerated {len(df_10k):,} records and saved to 'students_10k.csv'.")
df = pd.read_csv("students.csv")
student_id = 1003
result = df[df["Student_ID"] == student_id]
print(result)
import sqlite3
conn = sqlite3.connect("university.db")
df = pd.read_csv("students.csv")
df.to_sql("Students", conn, if_exists="replace", index=False)
print("Records inserted into database.")
conn.close()
conn = sqlite3.connect("university.db")
queries = {
    "Query 1: All student records": "SELECT * FROM Students;",
    "Query 2: Student_ID = 1003": "SELECT * FROM Students WHERE Student_ID = 1003;",
    "Query 3: Marks > 80": "SELECT * FROM Students WHERE Marks > 80;",
    "Query 4: Department = 'MCA'": "SELECT * FROM Students WHERE Department = 'MCA';",
}
for title, sql in queries.items():
    print(f"\n--- {title} ---")
    print(pd.read_sql_query(sql, conn))
conn.close()
import time
rng = np.random.default_rng(42)
n_records = 100000
departments = ["MCA", "MSc IT", "BCA", "BSc IT"]
df_large = pd.DataFrame({
    "Student_ID": np.arange(1, n_records + 1),
    "Name": [f"Student_{i}" for i in range(1, n_records + 1)],
    "Department": rng.choice(departments, size=n_records),
    "Semester": rng.integers(1, 5, size=n_records),
    "Marks": rng.integers(40, 100, size=n_records),
})
conn = sqlite3.connect("university.db")
cursor = conn.cursor()
df_large.to_sql("Students", conn, if_exists="replace", index=False)
cursor.execute("DROP INDEX IF EXISTS idx_student_id;")
conn.commit()
start = time.perf_counter()
cursor.execute("""
SELECT * FROM Students
WHERE Student_ID = 50000
""")
result_no_index = cursor.fetchall()
end = time.perf_counter()
time_no_index = end - start
print("Records:", result_no_index)
print(f"Execution Time (WITHOUT index): {time_no_index:.8f} seconds")
conn.close()
conn = sqlite3.connect("university.db")
cursor = conn.cursor()
cursor.execute("CREATE INDEX IF NOT EXISTS idx_student_id ON Students(Student_ID);")
conn.commit()
start = time.perf_counter()
cursor.execute("""
SELECT * FROM Students
WHERE Student_ID = 50000
""")
result_with_index = cursor.fetchall()
end = time.perf_counter()
time_with_index = end - start
print("Records:", result_with_index)
print(f"Execution Time (WITH index): {time_with_index:.8f} seconds")
if time_with_index > 0:
    print(f"Speedup factor: ~{time_no_index / time_with_index:.1f}x faster")
conn.close()
