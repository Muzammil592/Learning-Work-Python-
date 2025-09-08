import pandas as pd
 #Task1
student_data={
    'std_id':[1,2,3,4],
    'std_name':['Muzammil','Mehdi','Murtaza','Nadir'],
    'std_percentage':[89,84,72,88],
    'std_ishostelide':['No','Yes','Yes','Yes'],
    'std_age':[20,21,19,22],
    'std_phone':[301909,320120,314211,351234]
}
std_frame=pd.DataFrame(student_data)
std_frame.to_csv('STDRECORD.csv',index=False)
student_grades={
    'std_id':[1,2,3,4],
    'maths':[83,78,74,82],
    'maths_credit':[3,3,3,3],
    'physics':[92,82,80,89],
    'physics_credit':[2,2,2,2],
    'chemistry':[88,80,79,86],
    'chemistry_credit':[4,4,4,4],
    'computer':[89,85,80,87],
    'computer_credit':[1,1,1,1],
    'percentage':[89,84,72,88]
}
grad_frame=pd.DataFrame(student_grades)
grad_frame.to_csv('STDGRADES.csv',index=False)

#Task2 

#Now I would enter some other records in students record file in sheet1 and sheet 2 in .xlsx file to done this task as it requires multiple sheets

student_data1={
    'std_id':[1,2,3,4],
    'std_name':['Muzammil','Mehdi','Murtaza','Nadir'],
    'std_percentage':[89,84,72,88],
    'std_ishostelide':['No','Yes','Yes','Yes'],
    'std_age':[20,21,19,22],
    'std_phone':[301909,320120,314211,351234]

 }
student_data2={
    'std_id':[5,6,7,8],
    'std_name':['Ali','Bilal','Shahwaiz','Umair'],
    'std_percentage':[75,83,93,86],
    'std_ishostelide':['Yes','NO','Yes','NO'],
    'std_age':[20,21,19,22],
    'std_phone':[301359,340920,313251,378234]

}
std_frame1=pd.DataFrame(student_data1)
std_frame2=pd.DataFrame(student_data2)
with pd.ExcelWriter('StudentsRecords.xlsx') as writer:
    std_frame1.to_excel(writer, sheet_name='Sheet1', index=False)
    std_frame2.to_excel(writer, sheet_name='Sheet2', index=False)

#Now Reading the file
sheets = pd.read_excel('StudentsRecords.xlsx', sheet_name=None)
df1=sheets['Sheet1']
df2=sheets['Sheet2']
print(df1.head())
print(df2.head())

#Making TimeTable file for the students
TimeTable={
    'courses':['Maths','Physics','Chemistry','Computer'],
    'coursecode':['M101','P101','C101','C102'],
    'day':['Monday','Wednesday','Wednesday','Friday'],
    'Timing':['9:00AM-11:00AM','9:00AM-11:00AM','2:00PM-4:00PM','10:30AM-12:30AM'],
}
TTdata=pd.DataFrame(TimeTable)
print("Weekly Time Table\n")
print(TTdata)

#Read and filter data of student who got marks greater than 85 percent
STD_record=pd.read_csv('STDRECORD.csv')
Filterdata=STD_record[STD_record['std_percentage']>85]
print(Filterdata)

#Calculating the gpa of a student
df = pd.read_csv('STDGRADES.csv')
def calculate_gpa(row):
        total_weight = (
            row['maths'] * row['maths_credit'] +
            row['physics'] * row['physics_credit'] +
            row['chemistry'] * row['chemistry_credit'] +
            row['computer'] * row['computer_credit']
        )
        
        total_credits = (
            row['maths_credit'] +
            row['physics_credit'] +
            row['chemistry_credit'] +
            row['computer_credit']
        )
        
        if total_credits == 0:
            return 0
        
        gpa = total_weight / total_credits
        gpa=gpa/25
        return round(gpa, 2)

df['gpa'] = df.apply(calculate_gpa, axis=1)
df.to_csv('STDGRADES.csv', index=False)
print(df)
