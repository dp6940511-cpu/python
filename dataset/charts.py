import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

hospital = pd.read_csv("Hospital_data.csv")
# sns.barplot(data=hospital, x="Age", y="Bill")
# plt.title("Hospital Bill by Age")
# plt.xlabel("Age")
# plt.ylabel("Total Bill ($)")
# plt.show()


# sns.histplot(data=hospital, x="Gender", y="Age")
# plt.title("Hospital Bill by Age")
# plt.ylabel("Age")
# plt.xlabel("Gender")
# plt.show()


# sns.lineplot(data=hospital, x="Age", y="Bill")
# plt.title("Hospital Bill by Age")
# plt.xlabel("Age")
# plt.ylabel("Total Bill ($)")
# plt.show()

# corr=hospital.corr(numeric_only=True)
# sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm', center=0, square=True)
# plt.title("Hospital Data Correlation Heatmap")
# plt.show()



# plt.figure(figsize=(8,5))
# plt.scatter(hospital["Age"], hospital["Bill"])
# plt.title("Age vs Bill")
# plt.xlabel("Age")
# plt.ylabel("Bill Amount")
# plt.show()


# disease = hospital["Disease"].value_counts()

# plt.figure(figsize=(7,7))
# disease.plot(kind="pie", autopct="%1.1f%%")
# plt.title("Disease Distribution")
# plt.ylabel("")
# plt.show()

# doctor = hospital["Doctor"].value_counts()
# plt.figure(figsize=(7,7))
# doctor.plot(kind="pie", autopct="%1.1f%%")
# plt.title("Doctor Distribution")
# plt.ylabel("")
# plt.show()


# city = hospital["City"].value_counts()
# plt.figure(figsize=(8,5))
# city.plot(kind="bar")
# plt.title("Patients by City")
# plt.xlabel("City")
# plt.ylabel("Patients")
# plt.show()


# bill = hospital.groupby("Department")["Bill"].sum()
# plt.figure(figsize=(8,5))
# bill.plot(kind="bar", color="red")
# plt.title("Total Bill by Department")
# plt.xlabel("Department")
# plt.ylabel("Total Bill")
# plt.show()

# blood = hospital["Status"].value_counts()
# plt.figure(figsize=(7,5))
# blood.plot(kind="bar")
# plt.title("Patients by Blood Group")
# plt.xlabel("Blood Group")
# plt.ylabel("Patients")
# plt.show()

# admission = hospital["Admission_Date"].value_counts()
# plt.figure(figsize=(6,6))
# admission.plot(kind="pie", autopct="%1.1f%%")
# plt.title("Admission Type")
# plt.ylabel("")
# plt.show()


plt.figure(figsize=(6,5))
plt.boxplot(hospital["Bill"])
plt.title("Hospital Bill Distribution")
plt.ylabel("Bill Amount")
plt.show()