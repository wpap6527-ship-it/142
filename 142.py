import seaborn as sns
import matplotlib.pyplot as plt

data = sns.load_dataset("tips")

sns.set_style("darkgrid")

print(data.head())
print(data.info())

plt.figure()
sns.scatterplot(x="total_bill",y="tip",data=data)

plt.title("scatter plot")
plt.show()








plt.figure()
sns.lineplot(x="size",y="tip",data=data)

plt.title("line plot")
plt.show()





plt.figure()
sns.barplot(x="day",y="total_bill",data=data)

plt.title("bar plot")
plt.show()



plt.figure()
sns.countplot(x="day",data=data)

plt.title("count plot")
plt.show()


plt.figure()
sns.boxplot(x="day",y="total_bill",data=data)

plt.title("box plot")
plt.show()

plt.figure()
sns.histplot(data["total_bill"],bins=10)

plt.title("histogram")
plt.show()


