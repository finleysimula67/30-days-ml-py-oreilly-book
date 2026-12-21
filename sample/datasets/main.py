import mglearn
import matplotlib.pyplot as plt

X , y = mglearn.datasets.make_forge()

mglearn.discrete_scatter(X[:,0], X[:,1],y)
plt.legend(["Class 0 ", "Class 1"], loc = 4)
plt.xlabel("First Feature")
plt.xlabel("Seecond Feature")
plt.show()
print("X Shape: {}".format(X.shape))

X , y = mglearn.datasets.make_wave(n_samples=40)
plt.plot(X,y,'o')
plt.ylim(-3,3)
plt.xlabel("Feature")
plt.ylabel("Target")
plt.show()