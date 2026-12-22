import matplotlib.pyplot as plt
import pandas as pd

##1
# a=[10,22,20,23,50]
# b=[1,2,3,4,5]

# plt.plot(a,b)
# plt.xlabel('month')
# plt.ylabel('sales')
# plt.title('Month saling')
## plt.legend()
# plt.show()


##2
# a=[10,22,20,23,50]
# b=[1,2,3,4,5]

# plt.plot(a,b)
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.title('Month saling')
# # plt.legend()
# plt.show()

##3
# a=['03-10-2016','04-10-2016','05-10-2016','06-10-2016','07-10-2016']
# b=[200,150,304,500,442]
# plt.plot(a,b)
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.title('financial data of oct.')
# plt.show()

##4
# x=[1,3,8,5,9]
# y=[2,5,2,6,8]
# x2=[2,3,5,7,6]
# y2=[3,6,2,6,8]
# plt.plot(x,y,label='line 1')
# plt.plot(x2,y2,label='line 2')
# plt.title('Data science')
# plt.ylabel('Y axis')
# plt.xlabel('X axis')
# plt.legend()
# plt.show()

##5
# x=[1,3,8,5,9]
# y=[2,5,2,6,8]
# x2=[2,3,5,7,6]
# y2=[3,6,2,6,8]
# plt.plot(x,y,label='line 1',color='black',linewidth=3)
# plt.plot(x2,y2,label='line 2',color='blue',linewidth=1)
# plt.title('project')
# plt.ylabel('Y axis')
# plt.xlabel('X axis')
# plt.legend()
# plt.show()

##6
# x=[1,3,8,5,9]
# y=[2,5,2,6,8]
# x2=[2,3,5,7,6]
# y2=[3,6,2,6,8]
# plt.plot(x,y,label='line 1',color='black',linewidth=3,linestyle='-.')
# plt.plot(x2,y2,label='line 2',color='black',linewidth=3,linestyle='--')
# plt.title('demo')
# plt.ylabel('Y axis')
# plt.xlabel('X axis')
# plt.legend()
# plt.show()

##7
# x=[1,3,8,5,9]
# y=[2,5,2,6,8]
# x2=[2,3,5,7,6]
# y2=[3,6,2,6,8]
# plt.plot(x,y,label='line 1',color='black',marker='^')
# plt.plot(x2,y2,label='line 2',color='red',marker='*')
# plt.title('demo')
# plt.ylabel('Y axis')
# plt.xlabel('X axis')
# plt.legend()
# plt.show()

##8
# x=[1,2.3,3.9,4,9]
# y=[1,4,7,2,5]
# plt.plot(x,y)
# print(plt.axis())
# plt.axis([0,15,0,10])
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.title('change axises')
# plt.legend()
# plt.show()

##9
# x=[2,4,6,8,10]
# y=[1,3,7,5,9]
# plt.scatter(x,y)
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()

##10
lan=['python','java','c','c++','javascript']
dm=[90,5,65,60,15]
plt.bar(lan,dm,color=['blue','green','yellow','red','black'])
plt.xlabel('language')
plt.ylabel('Demands')
plt.legend()
plt.show()