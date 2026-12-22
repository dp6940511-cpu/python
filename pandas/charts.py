import matplotlib.pyplot as plt
# x=[20,40,30,50,10]
# y=[20,58,25,67,80]

# plt.bar(x,y)

# plt.title('bar chart')
# plt.ylabel('Y axis')
# plt.xlabel('X axis')
# plt.legend()


# student=['rajvi','devika','chetan','diya','neha','raj']
# marks=[50,39,69,40,36,44]

# plt.bar(student,marks,label='student detail')
# plt.xlabel('student')
# plt.ylabel('marks')


# month=['april','may','june','july']
# sales=[200,250,130,300]

# plt.bar(month,sales,label='salling of ice cream')
# plt.xlabel('month')
# plt.ylabel('sales')
# plt.legend()


python = [21, 32, 69, 56, 85, 45, 50, 30, 10, 15, 16, 42, 66, 77, 11, 32, 91,85, 81, 92, 27]
sql = [10,20,30,40,50,60,70,80,90,100]

plt.hist(python,sql,histtype="bar",rwidth=0.5)

plt.title('demo')
plt.xlabel('python')
plt.ylabel('sql')
plt.legend()



plt.show()