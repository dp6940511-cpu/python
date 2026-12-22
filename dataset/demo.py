import pandas as pd

data = {
    "Patient_ID": [101,102,103,104,105,106,107,108,109,110],
    "Name": ["Amit","Neha","Raj","Priya","Karan","Sneha","Riya","Vijay","Ankit","Pooja"],
    "Age": [25,34,45,29,60,38,50,41,27,33],
    "Gender": ["M","F","M","F","M","F","F","M","M","F"],
    "Disease": ["Fever","Diabetes","Cancer","Fever","Heart","Asthma","Cancer","Diabetes","Heart","Asthma"],
    "Doctor": ["Dr A","Dr B","Dr C","Dr A","Dr D","Dr E","Dr C","Dr B","Dr D","Dr E"],
    "City": ["Surat","Mumbai","Delhi","Surat","Pune","Delhi","Mumbai","Surat","Pune","Delhi"],
    "Bill": [2000,5000,20000,2500,15000,4000,22000,6000,18000,3500],
    "Days": [2,5,10,3,8,4,12,6,9,3]
}

df = pd.DataFrame(data)
print(df)